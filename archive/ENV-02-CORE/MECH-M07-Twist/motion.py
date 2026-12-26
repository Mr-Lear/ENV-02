from math import sqrt,radians,sin
def center(deg,lift):
    # ball tangent to flat underside, lip circle or spherical seat
    q=2*41*sin(radians(abs(deg)/2))
    a=sqrt(1.8**2-1.32**2)
    if q>=a:z=27.5
    elif q<=a*(1-1.5/1.8):z=27.68+sqrt(max(0,.3**2-q*q))
    else:z=29-sqrt(max(0,1.5**2-(a-q)**2))
    return min(28.25,z+lift)

