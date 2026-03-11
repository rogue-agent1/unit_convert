#!/usr/bin/env python3
"""Unit converter — length, weight, temperature, data, time."""
import sys
CONVERSIONS = {
    "km_mi": 0.621371, "mi_km": 1.60934, "m_ft": 3.28084, "ft_m": 0.3048,
    "kg_lb": 2.20462, "lb_kg": 0.453592, "g_oz": 0.035274, "oz_g": 28.3495,
    "l_gal": 0.264172, "gal_l": 3.78541, "km_m": 1000, "m_km": 0.001,
    "gb_mb": 1024, "mb_gb": 1/1024, "tb_gb": 1024, "gb_tb": 1/1024,
}
if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: unit_convert.py <value> <from> <to>")
        print("Units: km,mi,m,ft,kg,lb,g,oz,l,gal,gb,mb,tb"); sys.exit(1)
    val, fr, to = float(sys.argv[1]), sys.argv[2].lower(), sys.argv[3].lower()
    key = f"{fr}_{to}"
    if key in CONVERSIONS:
        print(f"{val} {fr} = {val * CONVERSIONS[key]:.4f} {to}")
    else:
        print(f"Unknown conversion: {fr} → {to}")
