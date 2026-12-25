#include "a07_sensor.h"
#include <assert.h>
#include <math.h>
#include <stdio.h>
int main(void) {
 assert(fabs(a07_lux(1000,0.0672f,1.0f)-67.2)<0.001);
 assert(a07_lux(65535u,0.0672f,1)<0);
 assert(fabs(a07_accel_g(16384)-1)<0.001);
 assert(fabs(a07_gyro_dps(-1000)+8.75)<0.0001);
 for(int mode=0;mode<3;mode++){
  a07_pdm z={0};int16_t val=0;
  for(int i=0;i<8192;i++) a07_push_bit(&z,(mode==2)?(i&1):mode,&val);
  assert(val==(mode==0?-32768:mode==1?32767:0));
 }
 a07_pdm z={0};
 int count=0;double residue=0,energy=0,cs=0,sn=0;
 for(int i=0;i<A07_PDM_HZ;i++){
  residue+=0.5*sin(6.283185307179586*1000.0*i/A07_PDM_HZ);
  int bit=residue>=0;residue-=bit?1.0:-1.0;
  int16_t y=0;
  if(a07_push_bit(&z,bit,&y)){
   if(count>=64){
    double t=6.283185307179586*1000.0*count/A07_PCM_HZ;
    cs+=y*cos(t);sn+=y*sin(t);energy+=(double)y*y;
   }
   count++;
  }
 }
 assert(count==A07_PCM_HZ);
 double amp=2*hypot(cs,sn)/(count-64);
 double purity=2*(cs*cs+sn*sn)/((count-64)*energy);
 printf("A07 sensor tests: %d PCM samples, 1kHz amplitude %.1f, bin fraction %.5f\n",count,amp,purity);
 assert(amp>15800 && amp<16500 && purity>0.99);
 return 0;
}
