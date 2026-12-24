#include "../firmware/core_frame.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>

static void emit(const uint8_t *data, int size) {
    for (int i = 0; i < size; ++i) printf("%02x", data[i]);
    putchar('\n');
}

int main(void) {
    uint8_t data[CORE_IMU_LEN];
    core_env env = {-125, 5000, 10000000, -3200, 15};
    const uint8_t expected[] = {
        0x11, 0x0f, 0xff, 0xff, 0xe8, 3, 0, 0, 0x83, 0xff, 0x88, 0x13,
        0x80, 0x96, 0x98, 0, 0x80, 0xf3
    };
    core_pack_env(data, 65535, 1000, &env);
    assert(sizeof expected == CORE_ENV_LEN && !memcmp(data, expected, sizeof expected));
    emit(data, CORE_ENV_LEN);
    env.flags = CORE_TEMP | CORE_CALIBRATED_DBA | CORE_RH;
    env.rh_centi_pct = 10001;
    core_pack_env(data, 0, 2000, &env);
    assert(data[1] == CORE_TEMP);
    for (int i = 10; i < CORE_ENV_LEN; ++i) assert(data[i] == 0);
    emit(data, CORE_ENV_LEN);
    env.flags = CORE_SOUND | CORE_CALIBRATED_DBA;
    env.sound_centi_db = 6450;
    core_pack_env(data, 1, 3000, &env);
    emit(data, CORE_ENV_LEN);
    core_imu imu = {{0, 0, 1000}, {-900, 0, 450}, CORE_ACCEL | CORE_GYRO};
    core_pack_imu(data, 10, 1000, &imu);
    assert(data[14] == 0x7c && data[15] == 0xfc);
    emit(data, CORE_IMU_LEN);
    return 0;
}
