# Copyright (c) 2026 Abhishek Singh (ORCID: 0009-0004-6913-096X)
# Centralized Baseline, Stress & ROM Guardrail Parameters for Aviation CNC 2-SoC Suite

NOMINAL_DRIVE_PARAMS = {
    "v_bus": 800.0,            # Nominal DC bus voltage (V)
    "f_sw": 50e3,              # PWM carrier frequency (Hz)
    "slew_v_ns": 80.0,         # Nominal SiC/GaN switching slew rate (V/ns)
    "c_cm": 1.5e-9,            # Common-mode parasitic coupling capacitance (F)
    "l_bal": 0.8e-6,           # Effective balancing/choke inductance (H)
    "c_par": 180e-12,          # Effective node parasitic capacitance (F)
    "r_damp": 65.0,            # Balanced passive damping resistance (Ohm)
    "c_wr": 4.0e-12,           # Winding-to-rotor parasitic capacitance (F)
    "c_rf": 120.0e-12,         # Rotor-to-frame bearing film capacitance (F)
    "r_contact": 2.0,          # Conductive micro-nano solid lubricant resistance (Ohm)
    "l_gnd_local": 3.0e-9,     # Partitioned 2-SoC local reference inductance (H)
    "cmrr_db": 80.0,           # Inter-SoC galvanic isolation CMRR (dB)
    "temp_c": 55.0,            # Nominal bearing/stator temperature (C)
}

STRESS_DRIVE_PARAMS = {
    "v_bus": 880.0,            # +10% DC bus overvoltage stress (V)
    "f_sw": 50e3,
    "slew_v_ns": 100.0,        # Fast 100 V/ns edge stress
    "c_cm": 1.8e-9,            # +20% CM capacitance tolerance
    "l_bal": 0.96e-6,          # +20% inductance detuning
    "c_par": 216e-12,          # +20% parasitic capacitance detuning
    "r_damp": 55.0,            # Negative damping resistor tolerance
    "c_wr": 4.8e-12,           # +20% winding-to-rotor coupling
    "c_rf": 120.0e-12,
    "r_contact": 3.5,          # Aged/degraded solid lubricant resistance (Ohm)
    "l_gnd_local": 10.0e-9,    # Elevated local inductance stress (H)
    "cmrr_db": 80.0,
    "temp_c": 84.0,            # Elevated thermal load (C)
}

ROM_HARD_LIMITS = {
    "v_bearing_hard_trip_v": 3.0,
    "v_bearing_warn_min_v": 0.5,
    "v_bearing_warn_max_v": 2.2,
    "sense_noise_hard_uv": 500.0,
    "overshoot_hard_pct": 25.0,
    "temp_hard_c": 110.0,
    "watchdog_timeout_us": 50.0,
    "drift_score_decel_limit": 1.15,
}
