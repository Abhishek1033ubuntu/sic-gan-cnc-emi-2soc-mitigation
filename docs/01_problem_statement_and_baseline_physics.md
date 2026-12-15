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
  <img src="../images/stage1_baseline_physics.jpg" alt="Stage 1 Baseline Physics" width="850">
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
