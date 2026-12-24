#ifndef ENV02_CORE_FRAME_H
#define ENV02_CORE_FRAME_H

#include <stdint.h>

enum { CORE_ENV_LEN = 18, CORE_IMU_LEN = 20 };
enum {
    CORE_TEMP = 1, CORE_RH = 2, CORE_LUX = 4, CORE_SOUND = 8,
    CORE_CALIBRATED_DBA = 16
};
enum { CORE_ACCEL = 1, CORE_GYRO = 2 };

typedef struct {
    int16_t temp_centi_c;
    uint16_t rh_centi_pct;
    uint32_t centi_lux;
    int16_t sound_centi_db;
    uint8_t flags;
} core_env;

typedef struct {
    int16_t accel_mg[3], gyro_deci_dps[3];
    uint8_t flags;
} core_imu;

void core_pack_env(uint8_t out[CORE_ENV_LEN], uint16_t seq, uint32_t ms,
                   const core_env *sample);
void core_pack_imu(uint8_t out[CORE_IMU_LEN], uint16_t seq, uint32_t ms,
                   const core_imu *sample);
#endif
