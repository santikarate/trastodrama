import sys; sys.argv=['x']; exec(open('/home/claude/e2/ren2.py').read().split("HD={")[0])
# lavadora con la puerta abierta
s=reset(); s.cycles.samples=30; F=washer(''); f=F.f
kill=[]
for o in list(bpy.context.scene.objects):
    if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] in('chr','gls','cl'): kill.append(o)
for o in kill: bpy.data.objects.remove(o,do_unlink=True)
y=F.y(0,-.76); ch=mat('chr',(.75,.77,.80),.12,metal=1); dk=mat('hole',(.012,.018,.03),.6)
ell((0,y+.05,-.76),(.52,.09,.52),dk,n=70); tube([(.55*math.cos(a),y-.03,-.76+.55*math.sin(a)) for a in np.linspace(0,6.283,72,endpoint=False)],.06,ch,closed=True)
for i in range(3): r=.44-.11*i; tube([(r*math.cos(a),y-.05+.0*i,-.76+r*math.sin(a)) for a in np.linspace(0,6.283,60,endpoint=False)],.008,mat('rg',(.10,.13,.17),.4,metal=1),closed=True)
# puerta girada, bisagra a la izquierda
c=(-.98,y-.42,-.76); a0=D(68)
pts=[(c[0]+.55*math.cos(a)*math.cos(a0),c[1]+.55*math.cos(a)*math.sin(a0)*1.0,c[2]+.55*math.sin(a)) for a in np.linspace(0,6.283,72,endpoint=False)]; tube(pts,.085,ch,closed=True)
g=ell(c,(.50,.10,.50),mat('gl',(.35,.55,.70),.04,coat=1,alpha=.55),rot=(0,0,a0),n=60)
E=e(lid=30,low=52,brow=(-.02,.05,-.03),gaze=(0,-.6)); F.parts(E,ms(-.05)['X']); render(s,OUT+'washer_abierta_X.png'); json.dump(dict(bm=[0]*4,be=[0]*4),open(OUT+'washer_abierta.json','w'))
