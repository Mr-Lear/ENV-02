"""Read one hex-encoded ENV-02 BLE notification per line."""
import json
import struct
import sys


def decode(data: bytes) -> dict:
    lengths = {0x11: 18, 0x12: 20}
    if not data or lengths.get(data[0]) != len(data):
        raise ValueError("invalid frame type or length")
    kind, flags, seq, ms = struct.unpack_from("<BBHI", data)
    record = dict(seq=seq, uptime_ms=ms, flags=flags)
    if kind == 0x11:
        temp, rh, lux, sound = struct.unpack_from("<hHIh", data, 8)
        record.update(
            type="environment",
            temp_c=temp / 100 if flags & 1 else None,
            rh_pct=rh / 100 if flags & 2 else None,
            lux=lux / 100 if flags & 4 else None,
            sound=sound / 100 if flags & 8 else None,
            sound_unit=("dBA" if flags & 16 else "dBFS") if flags & 8 else None,
        )
    else:
        axes = struct.unpack_from("<6h", data, 8)
        record.update(
            type="motion",
            accel_g=[v / 1000 for v in axes[:3]] if flags & 1 else None,
            gyro_dps=[v / 10 for v in axes[3:]] if flags & 2 else None,
        )
    return record


if __name__ == "__main__":
    for line in sys.stdin:
        if line.strip():
            print(json.dumps(decode(bytes.fromhex(line))))
