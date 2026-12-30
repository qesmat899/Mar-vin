// Perspektivische Reflexion am Wasserfilm. Längeneinheit ist eine Flakonhöhe.
#include <cmath>
#include <algorithm>
using namespace std;
inline float sq(float x){return x*x;}
inline float g(float x){return expf(-x*x);}
inline float s(float a,float b,float v){float q=clamp((v-a)/(b-a),0.f,1.f); return q*q*(3-2*q);}
struct Color{
    float r,g,b;
    Color operator+(Color q) const{return {r+q.r,g+q.g,b+q.b};}
    Color operator*(float v) const{return {v*r,v*g,v*b};}
};
inline Color tex(const Color* im, int w,int h,float u,float v){
    u=clamp(u,0.f,w-1.01f);
    v=clamp(v,0.f,h-1.01f);
    int x=int(u),y=int(v);u-=x;v-=y;
    auto p=im+y*w+x;
    return (p[0]*(1-u)+p[1]*u)*(1-v)+(p[w]*(1-u)+p[w+1]*u)*v;
}
struct Wave{float h,x,z;};
// Schmales Spektrum radialer Kapillar-Schwerewellen. Phasen- und Gruppengeschwindigkeit sind verschieden.
constexpr int sizeL=8192;
void makeWaves(float t,Wave *table){
    for(int j=0;j<sizeL;j++){
        if(j>int(1000*(1.27f+.77f*t))){table[j]={0,0,0}; continue;}
        float r=.001f*j,h=0,d=0;
        for(int i=0;i<97;i++){
            float k=9.f+.76f*i, w=sqrtf(81.75f*k+.0051f*k*k*k);
            float weight=(.000119f*g((k-25)/10)+.000023f*g((k-45)/18))*expf(-.00026f*k*k*(.35f+t));
            float a=k*(r-.32f)-w*(t+.45f)*.425f;
            h+=weight*cosf(a);
            d-=weight*k*sinf(a);
        }
        float decay=sqrtf(.55f/(r+.09f));
        table[j]={h*decay,(d-h*.5f/(r+.09f))*decay,0};
    }
}
inline Wave surface(float x,float z,float t,const Wave* table,float waveScale,float drift){
    float u=x+.027f,v=z-.065f;
    // Leicht unterschiedliche Laufwege von den Flanken des rechteckigen Fußes.
    float r=sqrtf(u*u+v*v+.0001f);
    float a=9*x+4*z-.62f*t,b=6*z-3*x+.4f*t;
    float c=3*x-5*z+.77f*t;
    float rad=r+.061f*sq(v/r)+.020f*sinf(a)*sinf(b)+.016f*cosf(c);
    float ax=.020f*(9*cosf(a)*sinf(b)-3*sinf(a)*cosf(b))-.048f*sinf(c);
    float az=.020f*(4*cosf(a)*sinf(b)+6*sinf(a)*cosf(b))+.080f*sinf(c);
    float k=clamp(rad*1000,0.f,8190.f);
    int p=clamp(int(k),0,sizeL-2);
    float slope=table[p].x+(k-p)*(table[p+1].x-table[p].x);
    float h=table[p].h+(k-p)*(table[p+1].h-table[p].h);
    float dx=slope*(u/r+ax),dz=slope*(v/r+az);
    dx*=waveScale;dz*=waveScale;h*=waveScale;
    // Unterliegende langwellige Dünung und kleine Restwellen.
    auto add=[&](float kx,float kz,float amp,float phase){
        amp*=drift; float a=kx*x+kz*z+phase;
        h+=sinf(a)*amp;
        float dd=cosf(a)*amp;
        dx+=dd*kx;dz+=dd*kz;
    };
    add(3,8,.0011f,3.7f*t);add(13,-2,.00048f,-4.15f*t+1.4f);
    add(-7,16,.00036f,5.5f*t+2.5f);add(22,11,.00024f,-6.3f*t);
    add(-17,27,.00015f,7.3f*t-.5f);add(12,-37,.0001f,8.6f*t+4.3f);
    add(44,14,.000059f,-9.4f*t+3.f);add(31,43,.000044f,10.5f*t);
    // Meniskus am Glas
    float ex=max(fabsf(x)-.264f,0.f),ez=max(fabsf(z-.09f)-.070f,0.f);
    float rr=sqrtf(ex*ex+ez*ez+.000001f);
    float men=.0032f*expf(min(0.f,(.027f-rr)*55));
    return {h+men,dx-copysignf(55*men*ex/rr,x),dz-copysignf(55*men*ez/rr,z-.09f)};
}
extern "C" void render(Color *out,int w,int rows,int y0,float cx,float base,float scale,float D,float eye,float t,
    Color *wall,int ww,int wh,float u0,float v0,float du,float dv,Color *bottle,float speed,float waveScale,float lightScale,float pulse,float drift){
    float tw=t*.54f-.13f;
    
    Wave waves[4][sizeL];for(int n=0;n<4;n++)makeWaves(tw+speed*(n-1.5f)/324,waves[n]);
    float f=D*scale;
    #pragma omp parallel for num_threads(4) schedule(dynamic,8)
    for(int j=0;j<rows;j++){
        
        for(int i=0;i<w;i++){
            Color sum={0,0,0};
            float dist=fabsf((j+y0-base)/scale);
            int N=dist<.124f?(scale<460?7:5):(dist<.225f?2:1);
            if(i<cx-1.82f*scale)N=1;
            for(int k=0;k<N;k++){
            float down=eye/D+(j+y0-base+(k+.5f)/N-.5f)/f;
            float rx=(i-cx+((k*3)%N+.5f)/N-.5f)/f;
            float z=eye/down-D,x=(D+z)*rx;
            for(int rep=0;rep<(dist<.096f?2:1);rep++){
                Wave wave=surface(x,z,t,waves[(k+(k/4)*2)%4],waveScale,drift);
                z=(eye-wave.h)/down-D;x=(D+z)*rx;
            }
            Wave wave=surface(x,z,t,waves[(k+(k/4)*2)%4],waveScale,drift);
            float dot=(down+wave.x*rx+wave.z)/(1+sq(wave.x)+sq(wave.z));
            float rx2=(rx-2*dot*wave.x)/(1-2*dot*wave.z),ry=(2*dot-down)/(1-2*dot*wave.z);
            float wx=x+(3.2f-z)*rx2,wy=wave.h+(3.2f-z)*ry;
            Color c=tex(wall,ww,wh,u0+du*wx,v0-dv*wy);
            c=c*(.85f*s(-.12f,.07f,wy));
            float light=g((wx-1.12f)/.47f)*g((wy-.35f)/.18f);
            float streak=g((wx-1.28f)/.22f)*g((wy-.32f)/.047f);
            float bounce=g((wx+.92f)/.56f)*g((wy-.57f)/.1f);
            c=c+Color{205,114,42}*(light+bounce)+Color{290,229,127}*streak;
            c=c+Color{260,180,85}*(g((wx+.83f)/.35f)*g((wy-.564f)/.027f));
            c=c+Color{270,184,88}*(g((wx-.1f)/.95f)*g((wy-.235f)/.024f));
            c=c+Color{450,307,153}*(g((wx+.07f)/1.35f)*g((wy-.81f+.08f*wx)/.093f));
            c=c+Color{222,142,76}*(g((wx-.61f)/.24f)*g((wy-.45f)/.11f));
            // Reflektiertes Streiflicht an der rechten Flanke der ankommenden Welle.
            c=c*lightScale+Color{365,249,127}*(pulse*g((wx-1.04f)/.51f)*g((wy-.44f)/.095f));
            if(z<.003f){
                float px=x-z*rx2, py=wave.h-z*ry+.53f*max(fabsf(px)-.22f,0.f);
                if(fabsf(px)<.309f && py<.65f){
                    float atten=s(.309f,.302f,fabsf(px))*s(-.009f,.007f,py);
                    Color refl=tex(bottle,640,960,324+px*909,952-py*909);
                    c=c*(1-atten)+refl*atten;
                }
            }
            float cs=clamp(dot/sqrtf(1+rx*rx+down*down),0.f,1.f);
            float trans=sqrtf(1-(1-cs*cs)/1.777f);
            float fr=.5f*(sq((cs-1.333f*trans)/(cs+1.333f*trans))+sq((1.333f*cs-trans)/(1.333f*cs+trans)));
            float shadow=1-.82f*g(max(fabsf(x)-.24f,0.f)/.082f)*g((z-.03f)/.124f);
            c=c*(sqrtf(fr)*shadow)+Color{6,4,3};
            sum=sum+c;
            }
            out[j*w+i]=sum*(1.f/N);
        }
    }
}
