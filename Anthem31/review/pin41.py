"""Least squares calibration of the supplied picture. Pixel measurements are manual.
The ground-plane backprojection is approximate. Architectural positions are not surveyed.
"""
from pathlib import Path
from math import sin,cos,pi
import numpy as np,json
from numpy.linalg import norm
W,H=1142,641
def camera(p):
    x,y,h,az,down,f=p[:6]
    u=np.array([cos(az),sin(az),0])
    right=np.array([sin(az),-cos(az),0]);up=np.array([0,0,1])
    return np.array([x,y,h]),np.array([right,-sin(down)*u-up*cos(down),u*cos(down)-up*sin(down)]),f
def project(p,X):
    C,R,f=camera(p)
    q=(X-C)@R.T
    return p[6:8]+f*q[...,:2]/q[...,2:3]
def back(p,xx,yy,z=0):
    C,R,f=camera(p)
    ray=np.array([(xx-p[6])/f,(yy-p[7])/f,1])@R
    return np.round(C+ray*(z-C[2])/ray[2],2).tolist()[:2]
def fit(p,res):
    for j in range(100):
        y=res(p)
        A=np.stack([(res(p+e*.000001)-y)*1e6 for e in np.eye(len(p))],axis=1)
        d=np.linalg.lstsq(A,-y,rcond=1e-9)[0]
        errs=[(norm(res(p+d*t)),t) for t in (1,.5,.25,.125,.0625,.03125,.01,.001,0)]
        k=min(errs)[1]
        if k==0 or norm(k*d)<.000001:break
        p=p+k*d
    return p
# Anchor groups define the view without using the target hall or either fork as control points.
ctrl=[
 [0,72,0,136,230,.77],[82,0,0,354,138,.6],[-82,0,0,325,401,.67],
 [0,-73,0,587,320,1.7],[0,-114,6.2,739,346,1.62],
 [0,-201,11.64,918,363,1.0],
 [0,-171.5,0,854,385,1],
 [23,-116,6.2,748,317,.95],[-23,-116,6.2,733,378,.95],
 [192,0,0,330,22,.2],[-192,0,0,366,635,.38],
 [0,95.2,0,90,210,.38],[-104.8,0,0,324,444,.35],
 [-167,54,0,197,537,.22],[-168,-50,0,525,546,.22],
 [126,-272,11.53,1134,230,.23]]
import outer41
A=np.array([[0,-73,0,583,319,2.2],[0,-171.5,0,871,379,1.6],[0,-126,6.2,739,345,1.2],[0,-196,11.64,919,363,.55],[23,-126,6.2,749,316,.5],[-23,-126,6.2,730,380,.5]])
outer=np.array(outer41.outer_px)
def res(p):
    q=(project(p,A[:,:3])-A[:,3:5])*A[:,5:]
    rays=np.c_[(outer-p[6:8])/p[5],np.ones(len(outer))]@camera(p)[1]
    ring=p[:2]-rays[:,:2]*p[2]/rays[:,2:]
    return np.r_[q.ravel(),(p[5]-1820)/48, (np.linalg.norm((ring-[.4,.4])/[192.65,171.95],axis=1)-1)*180,(p[3]-.23)*65,(p[6]-365)/48,(p[7]-256)/48]
p=fit(np.array([-504,-205,302,.249,.52,1820.0,365,256]),res)
out=Path(__file__).with_name('bridge41')/'view.json'
C,R,f=camera(p)
pts={'hall':(554,154,19),'screen':(568,245,0),'screenU':(565,209,15),'east foot':(659,286,0),'west foot':(632,389,0),'red heart':(553,281,0),'arc':(591,280,0),'inner corner':(588,323,0),'grass1':(640,310,0),'grass2':(630,351,0),'endL':(610,372,0),'endR':(685,296,0),'stop':(728,331,6.2)}
data={'shiftX':float((571-p[6])/W),'shiftY':float((p[7]-320.5)/W),'eye':C.tolist(),'aim':(C+R[2]*400).tolist(),'lens':36*f/W,'controls':A.tolist(),'RMSE':float(np.sqrt(np.mean(res(p)[:-1]**2))),'estimates':{k:back(p,*v) for k,v in pts.items()}}
if __name__=='__main__':
    print(p.round(3))
    print(np.c_[A[:,3:5],project(p,A[:,:3])].round(1))
    print(data['estimates'])
    out.write_text(json.dumps(data,indent=1),'utf8')
