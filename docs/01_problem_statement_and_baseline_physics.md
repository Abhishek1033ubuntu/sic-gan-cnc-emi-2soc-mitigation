# 01. Problem Statement & Baseline Physics: High-Speed SiC/GaN CNC Drive Parasitic Coupling

**Principal Investigator:** Abhishek Singh (ORCID: 0009-0004-6913-096X)  
**Co-Development:** Google Gemini AI  
**Copyright:** Copyright (c) 2026 Abhishek Singh. All Rights Reserved.

---

## 1. Problem Statement

Upgrading wide-bandgap Silicon Carbide (SiC) and Gallium Nitride (GaN) power MOSFET technology into high-speed, multi-axis aviation CNC machining centers (e.g., 42 kW Kessler High-RPM Electro-Spindles running up to 42,000 RPM) reveals severe, unexpected electromagnetic interference (EMI) and mechanical damage mechanisms. 

While conventional IGBT drives switch at dV/dt ≈ 5–10 V/ns with an 8 kHz carrier frequency, modern SiC inverters produce:
* DC Bus Voltage: V<sub>bus</sub> = 800 V (nominal)
* Slew Rate: dV/dt ≥ 80–100 V/ns
* Rise/Fall Time: t<sub>r</sub> = 8–10 ns
* PWM Carrier Frequency: f<sub>sw</sub> = 50–60 kHz

At these nanosecond edge speeds, high-frequency spectral content extends far into the VHF band (f<sub>knee</sub> ≈ 35.0–43.7 MHz, with harmonics past 100 MHz). Unavoidable parasitic capacitances that were effectively open circuits under IGBT switching now act as low-impedance displacement current paths (I = C · dV/dt), introducing severe failure modes.

<p align="center">
  <img src="figures/stage1_baseline_physics.jpg" alt="Stage 1 Baseline Physics Model" width="850">
</p>

---

## 2. Quantitative Parasitic Network & Coupling Physics

### 2.1 Common-Mode Displacement Current Generation
The primary driving mechanism is high-frequency Common-Mode (CM) displacement current driven by fast switching transitions:
* **Winding-to-Stator Capacitance (C<sub>ws</sub>):** 2.5 nF
* **Winding-to-Rotor Capacitance (C<sub>wr</sub>):** 4.0 pF
* **Rotor-to-Frame Bearing Film Capacitance (C<sub>b</sub>):** 120 pF
* **Device Heatsink-to-Chassis Capacitance (C<sub>hs</sub>):** 250 pF
* **Cable Parasitic Capacitance (C<sub>cable</sub>):** 2.0 nF

At dV/dt = 100 V/ns:
I_cm = C_ws · (dV/dt) = 2.5 · 10⁻⁹ F · 100 · 10⁹ V/s = 250 A (peak theoretical)

In practice, series loop inductance limits peak transient current to 12–18 A on a 14 m cable with 1.5 nF effective lumped capacitance, shifting up to 120–150 A during raw edge transitions.

### 2.2 Bearing Discharge Mechanics (EDM & Fluting)
The motor rotor is coupled to the stator winding via C<sub>wr</sub> and to the grounded frame via bearing capacitance C<sub>b</sub>. This creates a high-frequency capacitive voltage divider:
V_shaft = V_common_mode · [ C_wr / (C_wr + C_b) ]
= 800 V · [ 4 pF / (4 pF + 120 pF) ] ≈ 25.81 V

A bearing lubricated by conventional insulating grease relies on a thin elastohydrodynamic (EHD) oil film (dielectric breakdown threshold typically 1.5–5.0 V). When V_shaft exceeds this breakdown voltage, energy discharges through localized micro-arcs (3–8 A peak EDM pulses). Over millions of cycles, these craters align into washing-board-like "fluting" grooves, causing mechanical vibration, bearing acoustic noise, and premature spindle destruction.

### 2.3 Cable Reflections & Stator Insulation Degradation
Traveling waves propagating down the 14 m unshielded cable encounter surge impedance mismatches at the motor terminals (Z_cable ≈ 50 Ω vs. Z_motor > 1 kΩ). Due to voltage reflection:
V_motor ≈ 2 · V_bus = 1600 V

The first few turns of the stator winding absorb the brunt of this steep dV/dt front, causing local partial discharge (IEC 60034-18-41) and rapid dielectric erosion of turn-to-turn enamel.

### 2.4 Inductive Ground Bounce & Sensor Crosstalk
High-frequency ground currents returning via inductive chassis paths (L_gnd ≈ 50 nH) produce transient ground-potential bounce:
V_bounce = L_gnd · (dI_cm / dt)

At di/dt ≈ 0.48 A / 8 ns = 60 MA/s:
V_bounce = 50 · 10⁻⁹ H · 60 · 10⁶ A/s = 3.0 V (peak bounce)

This 3 V ground bounce directly corrupts 1 V<sub>pp</sub> differential rotary encoders and analog RTD sensors routed in parallel drag chains, leading to axis position jumps, false CNC faults, and servo trips.
