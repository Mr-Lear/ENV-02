/* ENV-02 A07, driver-independent bring-up. C99, single-channel raw PDM.
 * One bit per selected sampling edge. DMA deinterleave/bit order are board tests.
 * No sound pressure calibration or A-weighting is implied. */
#ifndef ENV02_A07_H
#define ENV02_A07_H
#include <stdint.h>
enum {
 A07_SDA=6, A07_SCL=7, A07_IMU_INT=10, A07_PDM_CLK=5, A07_PDM_DIN=4,
 A07_ADDR_TH=0x38, A07_ADDR_LIGHT=0x10, A07_ADDR_IMU=0x6a,
 A07_IMU_WHOAMI=0x0f, A07_IMU_ID=0x6a, A07_PDM_HZ=2048000, A07_PCM_HZ=32000
};
typedef struct { uint32_t integrator[3], delayed[3]; unsigned phase; } a07_pdm;
/* 3-stage CIC, R=64, differential delay=1. Unsigned wrap is intentional. */
static inline int a07_push_bit(a07_pdm *s, unsigned bit, int16_t *pcm) {
 s->integrator[0] += bit ? 1u : UINT32_MAX;
 s->integrator[1] += s->integrator[0];
 s->integrator[2] += s->integrator[1];
 if (++s->phase != 64u) return 0;
 s->phase=0;
 uint32_t x=s->integrator[2];
 for (int k=0;k<3;k++){uint32_t prev=x; x-=s->delayed[k]; s->delayed[k]=prev;}
 int32_t signed_x = (x<=INT32_MAX) ? (int32_t)x : -1-(int32_t)(UINT32_MAX-x);
 int32_t v=signed_x/8;
 *pcm=(int16_t)(v>32767 ? 32767 : v< -32768 ? -32768 : v);
 return 1;
}
/* VEML7700-TR, x1, 100ms only. Returns -1 for saturation or invalid scale. */
static inline float a07_lux(uint16_t raw,float lux_per_count,float window_factor) {
 return (raw==65535u || !(lux_per_count>0) || !(window_factor>0)) ?
  -1.0f : (float)raw*lux_per_count*window_factor;
}
/* LSM6DS3TR-C, only for FS_XL=+-2g and FS_G=+-250dps. */
static inline float a07_accel_g(int16_t raw) { return raw*0.000061f; }
static inline float a07_gyro_dps(int16_t raw) { return raw*0.00875f; }
#endif
