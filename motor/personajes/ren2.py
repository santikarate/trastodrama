import sys; _h=sys.argv[1:]
src=open('/home/claude/s/chars3.py').read().split("S3={")[0]; exec(src)
def arms(*a,**k): pass
W,H=1620,2160; OUT='/home/claude/e2/r2/'
TZ=1.45; off=lambda z:z+TZ
HD={'sock':(lambda:sock(''),e(lid=56,brow=(.11,-.07,.02),roll=10),ms(-.05),{'L':(.8,0)}),
 'washer':(lambda:washer(''),e(lid=6,brow=(-.02,-.02,-.07)),ms(-.05),{'L':(-.8,0)}),
 'tomato':(lambda:tomato(''),e(lid=62,brow=(.11,-.10,.03),roll=10,pupil=.8),ms(-.05),{'L':(-.8,0)}),
 'broccoli':(lambda:broccoli(''),e(lid=32,brow=(-.10,.05,-.05),roll=-14),ms(-.09),{'L':(-.7,0)}),
 'orange':(lambda:orange(''),e(lid=22,brow=(-.05,.05,-.04),roll=-6),ms(-.05),{'L':(-.8,0)})}
AC=dict(sock=((.10,.30,.62),.066,.95),washer=((.55,.58,.62),.06,.3),tomato=((.70,.05,.012),.06,.4),broccoli=((.32,.50,.11),.07,.5),orange=((.46,.27,.12),.085,.8))
for job in _h:
    k,part=job.split(':'); s=reset(); s.cycles.samples=26
    if part=='head':
        mk,E,Ms,gz=HD[k]; F=mk(); f=F.f
        bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72); be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.0)
        for q,EE,M,b in [('X',E,Ms['X'],None)]+[(q,E,Ms[q],bm) for q in 'AEOW']+[('blink',dict(E,blink=1),Ms['X'],be)]+[('g'+q,dict(E,gaze=g),Ms['X'],be) for q,g in gz.items()]: F.parts(EE,M); render(s,f'{OUT}{k}_{q}.png',b); F.clear()
        json.dump(dict(bm=bm,be=be),open(f'{OUT}{k}.json','w'))
    else:
        c,r,ro=AC[k]; m=mat('arm',c,ro,sss=.15)
        if part=='upper': tube([(0,0,off(0)),(0,0,off(-.27)),(0,0,off(-.54))],r,m,n=24)
        else: tube([(0,0,off(0)),(0,0,off(-.25)),(0,0,off(-.5))],r,m,n=24); hand((0,-.02,off(-.58)),(0,0,-1),m if k!='orange' else mat('hn',(.90,.30,.01),.4,sss=.2),s=1.12)
        render(s,f'{OUT}{k}_{part}.png',(.3,.7,0,1))
