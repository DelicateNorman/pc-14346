"""Rational independent count by channel of the initial position."""
from fractions import Fraction as Q
from random import Random
from math import comb

def verify(H0,base,gap,parent):
    """Indices grow upwards, with parent=-1 for a root."""
    n=len(H0)
    H=list(H0)
    L=[base[i]+gap[i] for i in range(n)]
    desc=[{i} for i in range(n)]
    for i,j in enumerate(parent):
        if j!=-1:
            assert j>i
            L[j]+=L[i]
            desc[j].update(desc[i])
    for i in reversed(range(n)):
        j=parent[i]
        if j!=-1:H[i]+=H[j]
    assert sum(H0[i]*L[i] for i in range(n))==sum(H[i]*(base[i]+gap[i]) for i in range(n))
    # The odd vertical-length moments determine the Taylor expansion in 1/t.
    # Directly integrate over the initial altitude in each channel.
    for k in (2,4,6,8):
        pos=0
        for i in range(n):
            hi,u=H[i],H0[i]
            pos+=L[i]*(hi**k-(hi-u)**k)
            for j in desc[i]:
                drop=H[j]-hi
                for weight,v in [(base[j],drop+H[j]),(gap[j],drop)]:
                    pos+=weight*((u+v)**k-v**k)
        flux=sum(base[i]*(2*H[i])**k+2*gap[i]*H[i]**k for i in range(n))
        assert pos==flux
        if any(gap):
            assert pos!=sum(base[i]*(2*H[i])**k+gap[i]*H[i]**k for i in range(n))
    allpaths=sum((2*base[i]+gap[i])*H[i]**2 for i in range(n))
    restricted=sum((L[i]+base[i])*H0[i]**2 for i in range(n))
    assert allpaths>=restricted
    return allpaths,restricted

assert verify([1,1],[1,1],[0,2],[1,-1])==(12,7)
assert verify([3],[4],[0],[-1])==(72,72)
assert verify([2],[0],[1],[-1])==(4,4)
for n in range(2,65):
    a,b=verify([1]*n,[1]*n,[0]*(n-1)+[2],list(range(1,n))+[-1])
    assert a==n*(n+1)*(2*n+1)//3+2 and b==n*(n+3)//2+2
print('Irrational example, rectangle, open-bottom channel and 63 staircases verified.')
r=Random(14346)
for n in range(1,19):
    for _ in range(9):
        h,s,d=[[Q(r.randrange(1,9),r.randrange(1,6)) for i in range(n)] for _ in range(3)]
        p=[r.choice([-1]+list(range(i+1,n))) for i in range(n)]
        verify(h,s,d,p)
print('162 rational forests, four even powers each, including branching and multiple roots.')
print('Missing the second orientation at a lower opening is detected.')
