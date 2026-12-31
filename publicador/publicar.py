#!/usr/bin/env python3
"""Publica en YouTube e Instagram lo que haya en publicaciones.json, para varios canales.

  python3 publicador/publicar.py              hace lo que toque ahora
  python3 publicador/publicar.py --comprobar  solo comprueba claves y cuentas, no publica

- YouTube: sube el video en cuanto esta en la cola y deja que YouTube lo publique a su hora.
- Instagram: su API no programa, asi que se espera a la hora exacta y se publica entonces.
- TikTok no pasa por aqui: su API solo publica en privado sin auditoria.

Las claves llegan por variables de entorno (secrets de GitHub). Nunca van al repositorio.
"""
import json, os, shutil, subprocess, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
import requests

RAIZ = Path(__file__).resolve().parent.parent
COLA = RAIZ / "publicaciones.json"
HECHO = RAIZ / "publicado.json"
CANALES = json.loads((Path(__file__).resolve().parent / "canales.json").read_text("utf-8"))
REPO = "https://raw.githubusercontent.com/" + os.environ.get("GITHUB_REPOSITORY", "santikarate/trastodrama")
IG = "https://graph.instagram.com"
YT = "https://www.googleapis.com/youtube/v3"
ZONA = ZoneInfo("Europe/Madrid")
MARGEN = timedelta(hours=20)     # pasado este retraso no se publica solo
ANTELACION = timedelta(minutes=15)  # menos que esto: YouTube se publica directamente
ESPERA = timedelta(hours=5)      # GitHub se salta vueltas o las retrasa horas: la que salga antes de la hora se queda esperando
PREPARAR = timedelta(minutes=12) # cuanto antes se manda el video a Instagram para que lo procese
YT_AL_DIA = 5                    # subidas por canal cada 24 h, para no chocar con el limite de YouTube


class Fallo(Exception):
    pass


class LimiteDiario(Fallo):
    pass


def ahora():
    return datetime.now(ZONA)


def pedir(metodo, url, **kw):
    """Peticion HTTP cuyos errores nunca muestran la URL ni las claves."""
    kw.setdefault("timeout", 60)
    try:
        r = requests.request(metodo, url, **kw)
    except requests.RequestException as e:
        raise Fallo("red: " + type(e).__name__) from None
    if r.status_code >= 400:
        msg, motivo = "", ""
        try:
            err = r.json().get("error", {})
            if isinstance(err, dict):
                msg = err.get("message") or ""
                motivo = ((err.get("errors") or [{}])[0] or {}).get("reason", "")
            else:
                msg = str(err)
        except ValueError:
            pass
        tipo = LimiteDiario if motivo in ("uploadLimitExceeded", "quotaExceeded", "rateLimitExceeded") else Fallo
        raise tipo(f"HTTP {r.status_code}: {str(msg)[:300]}")
    return r


def clave(nombre):
    v = os.environ.get(nombre, "").strip()
    if not v:
        raise Fallo("falta el secret " + nombre)
    return v


def archivo(p, red):
    """Cada red puede llevar su propia version del video."""
    return p[red].get("archivo") or p["archivo"]


def entero(ruta):
    """Un video de mas de 100 MB no cabe en GitHub de una pieza: va en trozos (video.mp4.p00, .p01...) y aqui se juntan."""
    f = RAIZ / ruta
    trozos = sorted(f.parent.glob(f.name + ".p[0-9][0-9]"))
    if not f.exists() and trozos:
        if [t.name[-2:] for t in trozos] != [f"{i:02d}" for i in range(len(trozos))]:
            raise Fallo("falta algun trozo de " + ruta)
        with open(f, "wb") as sal:
            for t in trozos:
                with open(t, "rb") as e:
                    shutil.copyfileobj(e, sal)
    if not f.exists():
        raise Fallo("no encuentro el video " + ruta)
    return f


def vigente(p):
    """Una vuelta puede esperar horas: antes de publicar mira que nadie haya cambiado o quitado el video de la cola."""
    try:
        subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", "main"], cwd=RAIZ, check=True,
                       capture_output=True, timeout=120)
        txt = subprocess.run(["git", "show", "FETCH_HEAD:publicaciones.json"], cwd=RAIZ, check=True,
                             capture_output=True, timeout=60).stdout.decode("utf-8")
        cola = json.loads(txt)
    except (subprocess.SubprocessError, OSError, ValueError) as e:
        raise Fallo("no se ha podido releer la cola: " + type(e).__name__) from None
    if {k: v for k, v in p.items() if not k.startswith("_")} not in cola:
        raise Fallo("la cola ha cambiado mientras esperaba; lo decide la siguiente vuelta")


def url_publica(ruta):
    """Los de cola/ estan en la rama cola-videos (sin historial); el resto, en main."""
    if ruta.startswith("cola/"):
        return f"{REPO}/cola-videos/{ruta[5:]}"
    return f"{REPO}/main/{ruta}"


# ---------- YouTube ----------
def yt_entrar(canal):
    c = CANALES[canal]["youtube"]
    r = pedir("POST", "https://oauth2.googleapis.com/token", data={
        "client_id": clave("YT_CLIENT_ID"), "client_secret": clave("YT_CLIENT_SECRET"),
        "refresh_token": clave(c["clave"]), "grant_type": "refresh_token"})
    cab = {"Authorization": "Bearer " + r.json()["access_token"]}
    items = pedir("GET", YT + "/channels", headers=cab,
                  params={"part": "id,contentDetails", "mine": "true"}).json().get("items", [])
    if not items:
        raise Fallo("la cuenta autorizada no tiene canal de YouTube; no se publica")
    if items[0]["id"] != c["canal"]:
        cual = next((k for k, v in CANALES.items() if v["youtube"]["canal"] == items[0]["id"]), "otro canal")
        raise Fallo(f"la clave de YouTube es de {cual}, no de {canal}; no se publica")
    return cab, items[0]["contentDetails"]["relatedPlaylists"]["uploads"]


def yt_buscar(cab, lista, titulo):
    try:
        d = pedir("GET", YT + "/playlistItems", headers=cab,
                  params={"part": "snippet", "playlistId": lista, "maxResults": 50}).json()
    except Fallo as e:
        if "HTTP 404" in str(e):   # canal sin videos todavia
            return None
        raise
    for i in d.get("items", []):
        if i["snippet"]["title"].strip() == titulo.strip():
            return i["snippet"]["resourceId"]["videoId"]
    return None


def yt_publicar(p, canal, cuando):
    cab, lista = yt_entrar(canal)
    y = p["youtube"]
    ya = yt_buscar(cab, lista, y["titulo"])
    if ya:
        return ya
    f = entero(archivo(p, "youtube"))
    if y.get("bytes") and f.stat().st_size != y["bytes"]:
        raise Fallo("el video no ha llegado entero")
    estado = {"privacyStatus": "public", "selfDeclaredMadeForKids": False,
              "containsSyntheticMedia": bool(y.get("realista_ia", False))}
    programado = cuando - ahora() > ANTELACION
    if programado:
        estado["privacyStatus"] = "private"
        estado["publishAt"] = cuando.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    cuerpo = {"snippet": {"title": y["titulo"], "description": y["descripcion"],
                          "tags": y.get("etiquetas", []),
                          "categoryId": y.get("categoria") or CANALES[canal]["youtube"]["categoria"],
                          "defaultLanguage": "es", "defaultAudioLanguage": "es"},
              "status": estado}
    r = pedir("POST", "https://www.googleapis.com/upload/youtube/v3/videos",
              params={"uploadType": "resumable", "part": "snippet,status"},
              headers={**cab, "X-Upload-Content-Type": "video/mp4",
                       "X-Upload-Content-Length": str(f.stat().st_size)}, json=cuerpo)
    with open(f, "rb") as fh:
        r = pedir("PUT", r.headers["Location"], data=fh, timeout=2400,
                  headers={**cab, "Content-Type": "video/mp4"})
    d = r.json()
    s = d.get("status", {})
    if programado and not s.get("publishAt"):
        print("  aviso: YouTube no ha aceptado la fecha; se queda en privado")
    if not programado and s.get("privacyStatus") != "public":
        print("  aviso: YouTube no lo ha dejado en publico")
    return d["id"]


def yt_mover(p, canal, cuando, video):
    """Cambia la hora de un video ya subido y todavia privado. Entrada de la cola con "mover": true y la fecha nueva."""
    cab, _ = yt_entrar(canal)
    items = pedir("GET", YT + "/videos", headers=cab, params={"part": "status", "id": video}).json().get("items", [])
    if not items:
        raise Fallo("no encuentro el video en YouTube")
    st = items[0]["status"]
    if st.get("privacyStatus") != "private":
        return "ya publicado"
    nuevo = {k: st[k] for k in ("embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids",
                                "containsSyntheticMedia") if k in st}
    if cuando - ahora() > timedelta(minutes=2):
        nuevo["privacyStatus"] = "private"
        nuevo["publishAt"] = cuando.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    else:
        nuevo["privacyStatus"] = "public"
    d = pedir("PUT", YT + "/videos", headers=cab, params={"part": "status"}, json={"id": video, "status": nuevo}).json()
    return d["status"].get("publishAt") or d["status"]["privacyStatus"]


def yt_miniatura(p, canal, video):
    """YouTube solo la acepta si el canal esta verificado por telefono (youtube.com/verify). Si no, se reintenta en cada vuelta."""
    cab, _ = yt_entrar(canal)
    with open(RAIZ / p["youtube"]["miniatura"], "rb") as fh:
        pedir("POST", "https://www.googleapis.com/upload/youtube/v3/thumbnails/set", params={"videoId": video},
              headers={**cab, "Content-Type": "image/jpeg"}, data=fh, timeout=120)


# ---------- Instagram ----------
def ig_entrar(canal):
    c = CANALES[canal]["instagram"]
    cab = {"Authorization": "Bearer " + clave(c["clave"])}
    d = pedir("GET", IG + "/me", headers=cab, params={"fields": "user_id,username"}).json()
    if d.get("username") != c["usuario"]:
        raise Fallo(f"la clave de Instagram no es de la cuenta {c['usuario']}; no se publica")
    return cab, d.get("user_id") or d["id"]


def ig_buscar(cab, uid, texto):
    d = pedir("GET", f"{IG}/{uid}/media", headers=cab,
              params={"fields": "id,caption", "limit": 25}).json()
    for m in d.get("data", []):
        if (m.get("caption") or "").strip() == texto.strip():
            return m["id"]
    return None


def ig_publicar(p, canal, cuando):
    cab, uid = ig_entrar(canal)
    i = p["instagram"]
    ya = ig_buscar(cab, uid, i["texto"])
    if ya:
        return ya
    falta = (cuando - PREPARAR - ahora()).total_seconds()
    if falta > 0:
        time.sleep(falta)
        vigente(p)
    datos = {"media_type": "REELS", "video_url": url_publica(archivo(p, "instagram")),
             "caption": i["texto"], "share_to_feed": "true"}
    if i.get("etiqueta_ia", CANALES[canal]["instagram"]["etiqueta_ia"]):
        datos["is_ai_generated"] = "true"
    cid = pedir("POST", f"{IG}/{uid}/media", headers=cab, data=datos).json()["id"]
    for _ in range(40):
        time.sleep(15)
        est = pedir("GET", f"{IG}/{cid}", headers=cab,
                    params={"fields": "status_code"}).json().get("status_code")
        if est == "FINISHED":
            break
        if est in ("ERROR", "EXPIRED"):
            raise Fallo("Instagram no ha podido procesar el video: " + est)
    else:
        raise Fallo("Instagram sigue procesando el video; se reintenta en la siguiente vuelta")
    falta = (cuando - ahora()).total_seconds()
    if falta > 0:
        time.sleep(falta)
        vigente(p)
    return pedir("POST", f"{IG}/{uid}/media_publish", headers=cab,
                 data={"creation_id": cid}).json()["id"]


def ig_renovar(hecho, canal):
    """Alarga la clave de Instagram (60 dias). Si la nueva es distinta, hay que cambiar el secret."""
    reg = hecho.setdefault("instagram", {}).setdefault(canal, {})
    t = ahora()
    if reg.get("renovado") and t - datetime.fromisoformat(reg["renovado"]) < timedelta(days=7):
        return
    tok = clave(CANALES[canal]["instagram"]["clave"])
    d = pedir("GET", IG + "/refresh_access_token",
              params={"grant_type": "ig_refresh_token", "access_token": tok}).json()
    reg["renovado"] = t.isoformat(timespec="seconds")
    if d.get("access_token") == tok:
        reg["caduca"] = (t + timedelta(seconds=int(d["expires_in"]))).date().isoformat()
    else:
        print(f"  aviso: Instagram ha dado una clave distinta para {canal}; la guardada sigue con su caducidad original")


def leer(ruta, defecto):
    return json.loads(ruta.read_text("utf-8")) if ruta.exists() else defecto


def guardar(hecho):
    HECHO.write_text(json.dumps(hecho, ensure_ascii=False, indent=1) + "\n", "utf-8")


def yt_app():
    """Pide un token con una clave falsa: Google contesta invalid_grant si la app y su secreto son buenos."""
    try:
        pedir("POST", "https://oauth2.googleapis.com/token", data={
            "client_id": clave("YT_CLIENT_ID"), "client_secret": clave("YT_CLIENT_SECRET"),
            "refresh_token": "prueba", "grant_type": "refresh_token"})
    except Fallo as e:
        if "invalid_grant" not in str(e):
            raise


def comprobar():
    ok = True
    try:
        yt_app()
        print("app de Google: ID y secreto correctos")
    except Fallo as e:
        ok = False
        print(f"app de Google: {e}")
    for canal in CANALES:
        for nombre, f in (("YouTube", yt_entrar), ("Instagram", ig_entrar)):
            if not os.environ.get(CANALES[canal][nombre.lower()]["clave"], "").strip():
                print(f"{canal} / {nombre}: sin conectar todavia")
                continue
            try:
                f(canal)
                print(f"{canal} / {nombre}: correcto")
            except Fallo as e:
                ok = False
                print(f"{canal} / {nombre}: {e}")
    return ok


def subidas_hoy(hecho, canal):
    hace = ahora() - timedelta(hours=24)
    return sum(1 for v in hecho["videos"].values()
               if v.get("canal") == canal and v.get("youtube_subido")
               and datetime.fromisoformat(v["youtube_subido"]) > hace)


def main():
    inicio = ahora()
    hecho = leer(HECHO, {})
    hecho.setdefault("videos", {})
    ok, llenos = True, set()
    cola = sorted(leer(COLA, []), key=lambda p: p["fecha"])
    for p in cola:
        p["_canal"] = p.get("canal", "trastodrama")
        p["_cuando"] = datetime.fromisoformat(p["fecha"]).replace(tzinfo=ZONA)
        if p["_canal"] not in CANALES:
            print(f"{p['id']}: canal desconocido {p['_canal']}")
            return False

    def hacer(p, red, f):
        reg = hecho["videos"].setdefault(p["id"], {"canal": p["_canal"]})
        if ahora() - p["_cuando"] > MARGEN:
            print(f"{p['id']}: ha pasado demasiado tiempo, no se publica en {red}")
            return True
        reg[red] = f(p, p["_canal"], p["_cuando"])
        if red == "youtube":
            reg["youtube_subido"] = ahora().isoformat(timespec="seconds")
        guardar(hecho)
        print(f"{p['id']}: hecho en {red} ({reg[red]}), sale {p['fecha']}")
        return True

    def pendiente(p, red):
        return red in p and red not in hecho["videos"].get(p["id"], {})

    # 1) YouTube: se sube ya y YouTube lo publica a su hora
    for p in cola:
        c = p["_canal"]
        if not pendiente(p, "youtube") or c in llenos:
            continue
        if subidas_hoy(hecho, c) >= YT_AL_DIA and not p.get("sin_limite"):  # excepcion pedida por el dueno para un video
            llenos.add(c)
            print(f"{c}: ya van {YT_AL_DIA} subidas a YouTube en 24 h; el resto, en la siguiente vuelta")
            continue
        try:
            hacer(p, "youtube", yt_publicar)
        except LimiteDiario as e:
            llenos.add(c)
            print(f"{c}: YouTube no deja subir mas por hoy ({e}); se reintenta solo")
        except Fallo as e:
            ok = False
            print(f"{p['id']}: fallo en youtube: {e}")

    # Videos ya subidos a los que se les cambia la hora
    for p in cola:
        reg = hecho["videos"].get(p["id"], {})
        if p.get("mover") and reg.get("youtube") and reg.get("movido") != p["fecha"]:
            try:
                r = yt_mover(p, p["_canal"], p["_cuando"], reg["youtube"])
                reg["movido"] = p["fecha"]
                guardar(hecho)
                print(f"{p['id']}: hora cambiada en YouTube, {r}")
            except Fallo as e:
                ok = False
                print(f"{p['id']}: no se ha podido cambiar la hora en YouTube: {e}")

    # Miniaturas propias: aparte, para que un fallo aqui no estropee una subida
    for p in cola:
        reg = hecho["videos"].get(p["id"], {})
        if p.get("youtube", {}).get("miniatura") and reg.get("youtube") and not reg.get("miniatura") \
                and ahora() - p["_cuando"] < timedelta(days=7):
            try:
                yt_miniatura(p, p["_canal"], reg["youtube"])
                reg["miniatura"] = True
                guardar(hecho)
                print(f"{p['id']}: miniatura puesta")
            except (Fallo, OSError) as e:
                print(f"{p['id']}: miniatura pendiente ({e})")

    # 2) Instagram: lo que toca ahora o en las proximas horas (contadas desde que empezo esta vuelta)
    for p in cola:
        if pendiente(p, "instagram") and p["_cuando"] - inicio <= ESPERA:
            try:
                hacer(p, "instagram", ig_publicar)
            except Fallo as e:
                ok = False
                print(f"{p['id']}: fallo en instagram: {e}")

    for canal, c in CANALES.items():
        if os.environ.get(c["instagram"]["clave"]):
            try:
                ig_renovar(hecho, canal)
                guardar(hecho)
            except Fallo as e:
                print(f"{canal}: renovar clave de Instagram: {e}")
    return ok


if __name__ == "__main__":
    sys.exit(0 if (comprobar() if "--comprobar" in sys.argv else main()) else 1)
