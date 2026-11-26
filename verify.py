"""Independently count restricted-growth arrays and check the GF identity."""
from itertools import product

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            c[i+j]+=u*v
    return c

def D(s):
    return mul([1,s],[1,-s*s-2*s,s*s])

def exhaustive(n):
    count=0
    for p in product(range(4),repeat=2*n):
        used=0
        for j,v in enumerate(p):
            if v>used or (j>=4 and p[j-4]==p[j-2]==v):
                break
            used=max(used,v+1)
        else:
            count+=1
    return count

if __name__=='__main__':
    den=mul(D(1),D(3))
    assert den==[1,-14,-14,124,6,-90,27]
    rhs=[0]*9
    for weight,p,d in [(1,[0,16,64,-48],D(1)),(6,[0,4,8,-4],D(3)),(8,[0,1,1],den)]:
        for i,u in enumerate(mul(p,d)):
            rhs[i]+=weight*u
    assert rhs==[24*u for u in [0,2,-13,-79,3,140,-57,-21,9]]
    counts=[exhaustive(n) for n in range(1,5)]
    assert counts==[2,15,159,2191],counts
    print("Burnside numerator identity passed; direct counts:",counts)
