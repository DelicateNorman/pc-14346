"""Direct physical-space ray tracing. No channel residence formula drives the simulation."""
import numpy as np
from scipy.stats import qmc

# Vertices in counterclockwise order. The two last segments are transparent
# interfaces between rectangles or the wedge, used for recording separate counts.
points=[(0,0),(1,0),(1,1),(2,1),(4,0),(4,2),(0,2)]
edges=list(zip(points,points[1:]+points[:1]))+[((0,1),(1,1)),((2,1),(4,1))]
T=np.array([16.,32.,64.,128.])
def trace(packet):
    x,y,theta=packet.T
    x=4*x
    y=2*y
    inside=(y>1)|(x<1)|(x+2*y>4)
    x,y,theta=(z[inside] for z in (x,y,theta))
    a=np.cos(2*np.pi*theta)
    b=np.sin(2*np.pi*theta)
    n=len(a)
    alive=np.arange(n)
    dur=np.full((3,n),np.inf)
    init=(y<1)&(x>2)
    dur[1:,init]=0
    time=np.zeros(n)
    for it in range(512):
        if not len(x):break
        dt=np.full_like(x,np.inf)
        label=np.full(len(x),-1)
        for i,((x0,y0),(x1,y1)) in enumerate(edges):
            u,w=x1-x0,y1-y0
            den=a*w-b*u
            travel=((x0-x)*w-(y0-y)*u)/den
            loc=((x0-x)*b-(y0-y)*a)/den
            choose=(travel>1.e-9)&(loc>=0)&(loc<=1)&(travel<dt)
            dt[choose]=travel[choose]
            label[choose]=i
        assert np.min(label)>=0
        x=x+a*dt
        y=y+b*dt
        time+=dt
        for row,walls in enumerate([[5],[5,8],[5,7,8]]):
            hit=np.isin(label,walls)
            dur[row,alive[hit]]=np.minimum(dur[row,alive[hit]],time[hit])
        keep=(label!=5)&(time<T[-1])
        x,y,a,b,time,alive,label=(z[keep] for z in (x,y,a,b,time,alive,label))
        for i,((x0,y0),(x1,y1)) in enumerate(edges[:7]):
            use=label==i
            u,w=x1-x0,y1-y0
            twice=2*(a[use]*w-b[use]*u)/(u*u+w*w)
            a[use]-=w*twice
            b[use]+=u*twice
        assert np.all(abs(a*a+b*b-1)<1.e-11)
    assert not len(x)
    assert np.all(dur[0]>=dur[1]) and np.all(dur[1]>=dur[2])
    return n,np.array([(dur>t).sum(axis=1)for t in T])
total=0
counts=np.zeros((len(T),3),int)
for seed in [14346,14347,14348,14349]:
    points0=qmc.Sobol(3,scramble=True,seed=seed).random_base2(18)
    for chunk in np.array_split(points0,4):
        k,c=trace(chunk)
        total+=k
        counts+=c
        assert np.all(c[:,0]>=c[:,1]) and np.all(c[:,1]>=c[:,2])
print("Physical states",total)
print("t   survivors   channels   one    6 pi t times respective probabilities")
for t,c in zip(T,counts):
    scaled=6*np.pi*t*c/total
    print(int(t),*c,*["%.4f"%v for v in scaled])
    assert abs(scaled[1]-12)<.6 and abs(scaled[2]-7)<.5
    assert abs(scaled[0]-12)<1.2
    assert not abs(scaled[0]-7)<1.2
