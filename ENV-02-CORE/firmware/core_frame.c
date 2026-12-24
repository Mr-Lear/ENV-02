#include "core_frame.h"

static void put16(uint8_t *p, uint16_t v) {
    p[0] = (uint8_t)v;
    p[1] = (uint8_t)(v >> 8);
}

static void put32(uint8_t *p, uint32_t v) {
    put16(p, (uint16_t)v);
    put16(p + 2, (uint16_t)(v >> 16));
}

static void header(uint8_t *p, uint8_t type, uint8_t flags, uint16_t seq,
                   uint32_t ms) {
    p[0] = type;
    p[1] = flags;
    put16(p + 2, seq);
    put32(p + 4, ms);
}

void core_pack_env(uint8_t out[CORE_ENV_LEN], uint16_t seq, uint32_t ms,
                   const core_env *s) {
    uint8_t flags = s->flags & 0x1f;
    if (!(flags & CORE_SOUND)) flags &= ~CORE_CALIBRATED_DBA;
    if ((flags & CORE_RH) && s->rh_centi_pct > 10000) flags &= ~CORE_RH;
    header(out, 0x11, flags, seq, ms);
    put16(out + 8, flags & CORE_TEMP ? s->temp_centi_c : 0);
    put16(out + 10, flags & CORE_RH ? s->rh_centi_pct : 0);
    put32(out + 12, flags & CORE_LUX ? s->centi_lux : 0);
    put16(out + 16, flags & CORE_SOUND ? s->sound_centi_db : 0);
}

void core_pack_imu(uint8_t out[CORE_IMU_LEN], uint16_t seq, uint32_t ms,
                   const core_imu *s) {
    header(out, 0x12, s->flags & 3, seq, ms);
    for (int axis = 0; axis < 3; ++axis) {
        put16(out + 8 + 2 * axis, s->flags & CORE_ACCEL ? s->accel_mg[axis] : 0);
        put16(out + 14 + 2 * axis, s->flags & CORE_GYRO ? s->gyro_deci_dps[axis] : 0);
    }
}
