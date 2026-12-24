#!/usr/bin/env python3
"""Publica en YouTube e Instagram lo que toque de publicaciones.json.

  python3 publicador/publicar.py             publica lo pendiente cuya hora ha llegado
  python3 publicador/publicar.py --comprobar solo comprueba claves y cuentas, no publica

Las claves llegan por variables de entorno (secrets de GitHub). Nunca van al repositorio.
TikTok no pasa por aqui: va por Metricool.
"""
import json, os, sys, time
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
import requests

RAIZ = Path(__file__).resolve().parent.parent
COLA = RAIZ / "publicaciones.json"
HECHO = RAIZ / "publicado.json"
RAW = "https://raw.githubusercontent.com/santikarate/trastodrama/main/"
CANAL_YT = "UC9WD5-JDG0eyWk5tXEd9lqg"
USUARIO_IG = "trastodrama"
IG = "https://graph.instagram.com"
YT = "https://www.googleapis.com/youtube/v3"
ZONA = ZoneInfo("Europe/Madrid")
MARGEN = timedelta(hours=20)   # pasado este retraso no se publica solo


class Fallo(Exception):
    pass


def pedir(metodo, url, **kw):
    """Peticion HTTP cuyos errores nunca muestran la URL ni las claves."""
    kw.setdefault("timeout", 60)
    try:
        r = requests.request(metodo, url, **kw)
    except requests.RequestException as e:
        raise Fallo("red: " + type(e).__name__) from None
    if r.status_code >= 400:
        try:
            err = r.json().get("error", {})
            msg = err.get("message") if isinstance(err, dict) else str(err)
        except ValueError:
            msg = ""
        raise Fallo(f"HTTP {r.status_code}: {str(msg)[:300]}")
    return r


def clave(nombre):
    v = os.environ.get(nombre, "").strip()
    if not v:
        raise Fallo("falta el secret " + nombre)
    return v


# ---------- YouTube ----------
def yt_entrar():
    r = pedir("POST", "https://oauth2.googleapis.com/token", data={
        "client_id": clave("YT_CLIENT_ID"), "client_secret": clave("YT_CLIENT_SECRET"),
        "refresh_token": clave("YT_REFRESH_TOKEN"), "grant_type": "refresh_token"})
    cab = {"Authorization": "Bearer " + r.json()["access_token"]}
    items = pedir("GET", YT + "/channels", headers=cab,
                  params={"part": "id,contentDetails", "mine": "true"}).json().get("items", [])
    if not items or items[0]["id"] != CANAL_YT:
        raise Fallo("la clave de YouTube no es del canal trastodrama; no se publica")
    return cab, items[0]["contentDetails"]["relatedPlaylists"]["uploads"]


def yt_buscar(cab, lista, titulo):
    try:
        d = pedir("GET", YT + "/playlistItems", headers=cab,
                  params={"part": "snippet", "playlistId": lista, "maxResults": 25}).json()
    except Fallo as e:
        if "HTTP 404" in str(e):   # canal sin videos todavia
            return None
        raise
    for i in d.get("items", []):
        if i["snippet"]["title"].strip() == titulo.strip():
            return i["snippet"]["resourceId"]["videoId"]
    return None


def yt_publicar(p):
    cab, lista = yt_entrar()
    y = p["youtube"]
    ya = yt_buscar(cab, lista, y["titulo"])
    if ya:
        return ya
    f = RAIZ / p["archivo"]
    cuerpo = {"snippet": {"title": y["titulo"], "description": y["descripcion"],
                          "tags": y.get("etiquetas", []), "categoryId": "1",
                          "defaultLanguage": "es", "defaultAudioLanguage": "es"},
              "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False,
                         "containsSyntheticMedia": False}}
    r = pedir("POST", "https://www.googleapis.com/upload/youtube/v3/videos",
              params={"uploadType": "resumable", "part": "snippet,status"},
              headers={**cab, "X-Upload-Content-Type": "video/mp4",
                       "X-Upload-Content-Length": str(f.stat().st_size)}, json=cuerpo)
    with open(f, "rb") as fh:
        r = pedir("PUT", r.headers["Location"], data=fh, timeout=600,
                  headers={**cab, "Content-Type": "video/mp4"})
    d = r.json()
    if d.get("status", {}).get("privacyStatus") != "public":
        print("  aviso: YouTube no lo ha dejado en publico")
    return d["id"]


# ---------- Instagram ----------
def ig_entrar():
    cab = {"Authorization": "Bearer " + clave("IG_TOKEN")}
    d = pedir("GET", IG + "/me", headers=cab, params={"fields": "user_id,username"}).json()
    if d.get("username") != USUARIO_IG:
        raise Fallo("la clave de Instagram no es de la cuenta trastodrama; no se publica")
    return cab, d.get("user_id") or d["id"]


def ig_buscar(cab, uid, texto):
    d = pedir("GET", f"{IG}/{uid}/media", headers=cab,
              params={"fields": "id,caption", "limit": 25}).json()
    for m in d.get("data", []):
        if (m.get("caption") or "").strip() == texto.strip():
            return m["id"]
    return None


def ig_publicar(p):
    cab, uid = ig_entrar()
    texto = p["instagram"]["texto"]
    ya = ig_buscar(cab, uid, texto)
    if ya:
        return ya
    cid = pedir("POST", f"{IG}/{uid}/media", headers=cab, data={
        "media_type": "REELS", "video_url": RAW + p["archivo"], "caption": texto,
        "share_to_feed": "true", "is_ai_generated": "true"}).json()["id"]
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
    return pedir("POST", f"{IG}/{uid}/media_publish", headers=cab,
                 data={"creation_id": cid}).json()["id"]


def ig_renovar(hecho):
    """Alarga la clave de Instagram (60 dias). Si la nueva es distinta, hay que cambiar el secret."""
    ahora = datetime.now(ZONA)
    ult = hecho.get("instagram_renovado")
    if ult and ahora - datetime.fromisoformat(ult) < timedelta(days=7):
        return
    tok = clave("IG_TOKEN")
    d = pedir("GET", IG + "/refresh_access_token",
              params={"grant_type": "ig_refresh_token", "access_token": tok}).json()
    hecho["instagram_renovado"] = ahora.isoformat(timespec="seconds")
    if d.get("access_token") == tok:
        hecho["instagram_caduca"] = (ahora + timedelta(seconds=int(d["expires_in"]))).date().isoformat()
    else:
        print("  aviso: Instagram ha dado una clave distinta; la guardada sigue con su caducidad original")


REDES = {"youtube": yt_publicar, "instagram": ig_publicar}


def leer(ruta, defecto):
    return json.loads(ruta.read_text("utf-8")) if ruta.exists() else defecto


def guardar(hecho):
    HECHO.write_text(json.dumps(hecho, ensure_ascii=False, indent=1) + "\n", "utf-8")


def comprobar():
    ok = True
    for nombre, f in (("YouTube", yt_entrar), ("Instagram", ig_entrar)):
        try:
            f()
            print(f"{nombre}: correcto")
        except Fallo as e:
            ok = False
            print(f"{nombre}: {e}")
    return ok


def main(ahora=None):
    ahora = ahora or datetime.now(ZONA)
    hecho = leer(HECHO, {"videos": {}})
    ok = True
    for p in leer(COLA, []):
        cuando = datetime.fromisoformat(p["fecha"]).replace(tzinfo=ZONA)
        if ahora < cuando:
            continue
        reg = hecho["videos"].setdefault(p["id"], {})
        faltan = [r for r in REDES if r in p and r not in reg]
        if not faltan:
            continue
        if ahora - cuando > MARGEN:
            print(f"{p['id']}: ha pasado demasiado tiempo, no se publica {faltan}")
            continue
        for red in faltan:
            try:
                reg[red] = REDES[red](p)
                guardar(hecho)
                print(f"{p['id']}: publicado en {red} ({reg[red]})")
            except Fallo as e:
                ok = False
                print(f"{p['id']}: fallo en {red}: {e}")
    if os.environ.get("IG_TOKEN"):
        try:
            ig_renovar(hecho)
            guardar(hecho)
        except Fallo as e:
            print("Instagram, renovar clave:", e)
    return ok


if __name__ == "__main__":
    sys.exit(0 if (comprobar() if "--comprobar" in sys.argv else main()) else 1)
