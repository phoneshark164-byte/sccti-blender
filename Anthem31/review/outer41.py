"""1142x641 red-frame UAV screenshot. Approximate ground registration only.
U,V are raw pixels from top-left. x east, y north, z above lawn in model m.
The ellipse and T anchor are geometric priors from Huguo, not surveyed points.
The screenshot is a single view. A conic alone cannot determine the 3D camera.
Use outer_px, ground(), project(), and start your independent camera fit from
the T intersection and the other markers. Run as a script to refine the fit.
"""
from math import hypot
W,H=1142,641
outer_px=[[502,38],[567,52],[618,62],[655,80],[688,90],[714,105],[735,116],[793,153],[823,185],[834,200],[849,220],[862,240],[880,290],[884,305],[871,404],[831,470],[811,495],[800,510],[772,533],[736,552],[701,570],[677,580],[642,595],[590,609],[546,619],[472,630],[407,634],[335,634],[230,628],[132,608],[62,584]]
# These are samples on an observed grey road, not correspondences at known angles.
CX,CY,RX,RY=.4,.4,192.65,171.95
# The first two coefficients extrapolate the road axis intersection T.
# The next two pairs are tangent pixel vectors toward south and east.
# e and g are projective denominator terms (per metre).
P=(583.1664282690982,319.06498396914884,2.957927845710338,.6037478489397333,
   .6865815576198647,-1.5193536694053111,.0009486907503296778,-.00027074226033743957)
P0=(583.,319.,2.91,.613,.52,-1.46,.0008,-.00012)
SCALES=(3.,2.2,.17,.06,.3,.13,.0004,.0004)
# Direct visual anchors, occasionally uncertain by several pixels.
landmarks={'T':(583,319),'grass_center':(371,273),'south_lake_junction':(875,380),
 'hall_roof_center':(562,157),'hall_entrance':(570,243),
 'crossing_deck_center':(740,345),'east_foot':(650,288),'west_foot':(621,381)}
# Apparent Z correction only for locating elevated stairs. The outer boundary
# constrains the ground plane only. Replace this by physical camera calibration.
ZXY=(.07,-1.9)
def ground(u,v,z=0,p=P,dz=ZXY):
    """Pixel to model x,y on a Z plane (z=0 recommended)."""
    u0,v0,a,b,c,d,e,g=p
    du=u-u0-z*dz[0]; dv=v-v0-z*dz[1]
    m11=a-du*g; m12=c-du*e; m21=b-dv*g; m22=d-dv*e
    det=m11*m22-m12*m21
    x=(dv*m11-du*m21)/det
    return x,-73-(du*m22-dv*m12)/det

def project(x,y,z=0,p=P,dz=ZXY):
    """Model x,y to raw image pixels, floating coordinates."""
    u0,v0,a,b,c,d,e,g=p
    t=-y-73;w=1+g*t+e*x
    return u0+(a*t+c*x)/w+z*dz[0],v0+(b*t+d*x)/w+z*dz[1]

def residuals(p=P):
    return [180*(hypot((x-CX)/RX,(y-CY)/RY)-1) for x,y in
            (ground(*pt,p=p) for pt in outer_px)]

def fit(reg=2.):
    """Regularized least-squares radial ellipse approximation. Requires numpy."""
    import numpy as np
    seed=np.array(P0);scale=np.array(SCALES)
    def err(p):return np.r_[np.asarray(residuals(p))/1.8,reg*(p-seed)/scale]
    p=seed.copy()
    for _ in range(16):
        d=err(p)
        J=np.array([(err(p+z)-d)*1e6 for z in np.eye(8)*scale*1e-6]).T
        p-=np.linalg.lstsq(J,d,rcond=None)[0]*scale
    return tuple(map(float,p))

if __name__=='__main__':
    import numpy as np
    p=fit()
    print('P =',p)
    print('Outer px count:',len(outer_px),'radial std in approximate m:',np.std(residuals(p)))
    for name,uv in landmarks.items():
        z={'hall_roof_center':18,'crossing_deck_center':6.2}.get(name,0)
        X=ground(*uv,z=z,p=p)
        print(name,uv,tuple(round(v,2) for v in X),'z',z)
        assert hypot(*(a-b for a,b in zip(uv,project(*X,z=z,p=p))))<1e-5

