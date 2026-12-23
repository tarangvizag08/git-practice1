/* Tiny raymarcher for the 3D characters. stdin: who mood level yaw armL armR mouth blink t ; stdout: premultiplied BGRA sprite. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#define SW 480
#define SH 600
typedef struct{float x,y,z;}v;
static inline v V(float x,float y,float z){v a={x,y,z};return a;}
static inline v sub(v a,v b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline v add(v a,v b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline v mul(v a,float s){return V(a.x*s,a.y*s,a.z*s);}
static inline float dot(v a,v b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(v a){return sqrtf(dot(a,a));}
static inline v nrm(v a){return mul(a,1/len(a));}
static int who,mood;static float level,yaw,armL,armR,mouth,blink,T,cy_,sy_;
static inline float sph(v p,v c,float r){return len(sub(p,c))-r;}
static inline float ellip(v p,v c,v r){v q=sub(p,c);float k0=len(V(q.x/r.x,q.y/r.y,q.z/r.z)),k1=len(V(q.x/(r.x*r.x),q.y/(r.y*r.y),q.z/(r.z*r.z)));return k0*(k0-1)/(k1+1e-6f);}
static inline float cap(v p,v a,v b,float r){v pa=sub(p,a),ba=sub(b,a);float h=fminf(1,fmaxf(0,dot(pa,ba)/dot(ba,ba)));return len(sub(pa,mul(ba,h)))-r;}
static inline float rbox(v p,v c,v b,float r){v q=sub(p,c);v d=V(fabsf(q.x)-b.x+r,fabsf(q.y)-b.y+r,fabsf(q.z)-b.z+r);
 v m=V(fmaxf(d.x,0),fmaxf(d.y,0),fmaxf(d.z,0));return len(m)+fminf(fmaxf(d.x,fmaxf(d.y,d.z)),0)-r;}
#define U(dist,id) do{float d_=(dist);if(d_<best){best=d_;mat=id;}}while(0)
/* materials: 0 body 1 metal 2 white 3 ink 4 mouth 5 limb 6 shoe 7 water */
static float map(v w,int*m){
 v p=V(w.x*cy_-w.z*sy_,w.y,w.x*sy_+w.z*cy_);float best=1e9;int mat=0;
 float bw=who?0.78f:0.58f,bh=who?0.62f:0.78f,bz=who?0.26f:0.36f;
 U(rbox(p,V(0,0,0),V(bw,bh,bz),0.2f),0);
 if(!who)U(rbox(p,V(0,bh+0.07f,0),V(0.2f,0.11f,0.18f),0.06f),1);else U(rbox(p,V(0.4f,bh+0.03f,0),V(0.16f,0.06f,0.1f),0.03f),1);
 float f=bz;
 for(int s=-1;s<=1;s+=2){
  v e=V(s*0.23f,0.27f,f);float big=mood==2?1.2f:1.0f;
  float open=mood==4?0.1f:blink;
  U(ellip(p,e,V(0.17f*big,fmaxf(0.025f,0.2f*big*open),0.11f)),2);
  if(open>0.4f)U(sph(p,add(e,V(s*-0.02f,-0.01f,0.11f)),0.065f),3);
  if(mood==4)U(cap(p,V(s*0.36f,0.27f,f+0.07f),V(s*0.1f,0.27f,f+0.07f),0.025f),3);
  float by=mood==1?0.52f:0.56f,tilt=mood==1?0.07f:mood==2?0.0f:-0.02f;
  U(cap(p,V(s*0.36f,by-tilt,f+0.05f),V(s*0.12f,by+tilt,f+0.05f),0.035f),3);
  float a=s<0?armL:armR;v sh=V(s*(bw-0.04f),0.0f,0);v hand=add(sh,V(s*0.42f*cosf(a*0.8f),0.5f*sinf(a),0.12f));
  U(cap(p,sh,hand,0.075f),5);U(sph(p,hand,0.135f),2);
  U(cap(p,V(s*0.25f,-bh+0.05f,0),V(s*0.29f,-1.12f,0),0.085f),5);
  U(ellip(p,V(s*0.33f,-1.16f,0.1f),V(0.19f,0.11f,0.27f)),6);
  if(mood==1||mood==2){float u=fmodf(T*1.1f+(s+1)*0.23f,1.0f);U(ellip(p,V(s*(bw+0.08f+u*0.1f),0.5f-u*0.5f,0.15f),V(0.055f,0.085f,0.055f)),7);}
 }
 U(ellip(p,V(0,-0.12f,f),V(mouth>0.12f?0.15f:0.17f,fmaxf(0.03f,mouth*0.2f),0.07f)),4);
 if(m)*m=mat;return best;}
int main(){
 static unsigned char out[SW*SH*4];
 while(scanf("%d %d %f %f %f %f %f %f %f",&who,&mood,&level,&yaw,&armL,&armR,&mouth,&blink,&T)==9){
  cy_=cosf(yaw);sy_=sinf(yaw);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<SH;j++)for(int i=0;i<SW;i++){
   unsigned char*o=out+(j*SW+i)*4;o[0]=o[1]=o[2]=o[3]=0;
   v ro=V(0,0.55f,6.0f);float px=(i-SW/2+0.5f)/SW*2.7f,py=-(j-SH/2+0.5f)/SW*2.7f-0.1f;
   v rd=nrm(sub(V(px,py,0),ro));float pix=2.7f/SW;
   /* skip pixels that miss the bounding box */
   float t0=0,t1=20;{float o_[3]={ro.x,ro.y,ro.z},d_[3]={rd.x,rd.y,rd.z},lo[3]={-1.4f,-1.32f,-0.95f},hi[3]={1.4f,1.05f,0.95f};
    for(int a_=0;a_<3;a_++){float iv=1.0f/(d_[a_]+1e-9f),x0=(lo[a_]-o_[a_])*iv,x1=(hi[a_]-o_[a_])*iv;t0=fmaxf(t0,fminf(x0,x1));t1=fminf(t1,fmaxf(x0,x1));}}
   if(t0>t1)continue;
   float t=t0,minr=1e9,mt=0;int hit=0,mat=0;
   for(int k=0;k<60&&t<t1;k++){v q=add(ro,mul(rd,t));float d=map(q,0);if(d<0.0025f){hit=1;break;}if(d/pix<minr){minr=d/pix;mt=t;}t+=d*0.95f;}
   float alpha=1;
   if(!hit){if(minr>1.0f)continue;alpha=1-minr;t=mt;}
   v q=add(ro,mul(rd,t));map(q,&mat);
   const float e=0.003f;
   float a=map(V(q.x+e,q.y-e,q.z-e),0),b=map(V(q.x-e,q.y-e,q.z+e),0),c=map(V(q.x-e,q.y+e,q.z-e),0),d=map(V(q.x+e,q.y+e,q.z+e),0);
   v n=nrm(V(a-b-c+d,-a-b+c+d,-a+b-c+d));
   v base;
   switch(mat){case 0:base=who?V(0.20f,0.30f,0.62f):V(0.93f,0.93f,0.97f);break;case 1:base=V(0.66f,0.68f,0.75f);break;case 2:base=V(1,1,1);break;
    case 3:base=V(0.09f,0.08f,0.15f);break;case 4:base=V(0.45f,0.1f,0.16f);break;case 5:base=V(0.13f,0.12f,0.2f);break;case 6:base=V(0.9f,0.27f,0.22f);break;default:base=V(0.45f,0.78f,1.0f);}
   if(mat==0){v p=V(q.x*cy_-q.z*sy_,q.y,q.x*sy_+q.z*cy_);
    if(!who){float top=-0.64f+level*1.1f;if(p.z>0.3f&&fabsf(p.x)<0.44f&&p.y>-0.64f&&p.y<fminf(top,-0.3f+level*0.2f))base=level<0.3f?V(1,0.22f,0.22f):V(0.3f,0.86f,0.4f);}
    else if(p.z>0.2f&&p.y<-0.36f&&p.y>-0.48f){for(int k=0;k<4;k++)if(fabsf(p.x-(-0.3f+0.2f*k))<0.055f)base=(k<(int)(level*4+0.99f))?V(1,0.3f,0.25f):V(0.1f,0.12f,0.25f);}}
   v l=nrm(V(-0.55f,0.7f,0.75f));float dif=fmaxf(0,dot(n,l));
   float ao=fminf(1,fmaxf(0.35f,map(add(q,mul(n,0.14f)),0)/0.14f));
   float spec=powf(fmaxf(0,dot(n,nrm(sub(l,rd)))),40)*0.45f;
   float rim=powf(1-fmaxf(0,-dot(n,rd)),3)*0.35f;
   float k=(0.42f+0.66f*dif)*(0.55f+0.45f*ao);
   float r=base.x*k+spec+rim*0.6f,g=base.y*k+spec+rim*0.7f,bb=base.z*k+spec+rim;
   o[0]=(unsigned char)(fminf(1,bb)*alpha*255);o[1]=(unsigned char)(fminf(1,g)*alpha*255);o[2]=(unsigned char)(fminf(1,r)*alpha*255);o[3]=(unsigned char)(alpha*255);
  }
  fwrite(out,1,sizeof out,stdout);fflush(stdout);
 }
 return 0;}
