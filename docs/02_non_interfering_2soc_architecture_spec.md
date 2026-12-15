# 02. Non-Interfering 2-SoC Architecture & Isolation Specification

**Principal Investigator:** Abhishek Singh (ORCID: 0009-0004-6913-096X)  
**Co-Development:** Google Gemini AI  
**Copyright:** Copyright (c) 2026 Abhishek Singh. All Rights Reserved.

---

## 1. Architectural Overview

To eliminate high-frequency cross-coupling and ground bounce, the aviation CNC drive is partitioned into two physically and electrically isolated Systems-on-Chip (SoCs):

1. **SoC-Power (SoC-A):** Switching-adjacent high-voltage domain.
2. **SoC-SenseControl (SoC-B):** Quiet precision control and telemetry domain.

<p align="center">
  <img src="figures/stage3_2soc_architecture.jpg" alt="Stage 3 2-SoC Architecture" width="850">
</p>

---

## 2. Chip Partitioning & Internal Non-Interference

### 2.1 SoC-Power (SoC-A) — High-Voltage Switching Domain
Located physically contiguous to the SiC half-bridge power modules, SoC-Power contains only components capable of operating with minimal noise sensitivity:
* **U/V/W Gate Drive Controller:** High-speed complementary PWM dead-time generation, active Miller clamping, and slew-rate control.
* **Desaturation & Overcurrent Protection:** High-speed analog comparators (sub-microsecond response) monitoring V_ds desat.
* **Passive Damping Monitor:** Thermal and voltage sensing across the mode-decoupled balancing network.
* **Kelvin Ground Return (L_gnd_local ≤ 3 nH):** Isolated local reference plane tied directly to the DC link capacitor ground.

### 2.2 SoC-SenseControl (SoC-B) — Quiet Precision Domain
Located on an isolated reference plane, SoC-SenseControl handles precision signal processing and trajectory control:
* **FOC Motion Control Engine:** Multi-axis vector control, coordinate transformations, and velocity loops.
* **Sensor Analog Front-Ends:** Differential 1 V<sub>pp</sub> sin/cos encoder interpolators, RTD thermal conditioners, and current-sense ADC interfaces.
* **Immutable ROM Guardrails:** Read-only boot limits safeguarding hardware bounds.
* **Project N.E.S.T. Predictive Deviation Engine:** Real-time multi-sensor degradation assessment.
* **Industrial Automation Gateway:** Fieldbus communication (EtherCAT/OPC-UA).

---

## 3. Galvanic Isolation & Signal Interface

The boundary between SoC-Power and SoC-SenseControl is physically bridged by high-CMRR digital isolation devices across a physical moat:
* **Common-Mode Transient Immunity (CMTI):** ≥ 100 kV/μs
* **Isolation Voltage:** 5 kV<sub>rms</sub> (per UL 1577 / IEC 60747-17)
* **Maximum Inter-Chip Skew:** < 2.5 ns

### Signal Boundary Mapping
| Signal Name | Source | Destination | Type | Rate / Bandwidth |
| :--- | :--- | :--- | :--- | :--- |
| **PWM_UH / UL** | SoC-SenseControl | SoC-Power | Isolated Digital | 50–100 kHz |
| **PWM_VH / VL** | SoC-SenseControl | SoC-Power | Isolated Digital | 50–100 kHz |
| **PWM_WH / WL** | SoC-SenseControl | SoC-Power | Isolated Digital | 50–100 kHz |
| **FAST_FAULT** | SoC-Power | SoC-SenseControl | Isolated Digital | Sub-μs edge |
| **SPI_DATA_CLK**| SoC-SenseControl | SoC-Power | Isolated Digital | 25 MHz |
| **SPI_TELEMETRY**| SoC-Power | SoC-SenseControl | Isolated Digital | 25 MHz |
| **WATCHDOG_HB** | Bidirectional | Bidirectional | Isolated Digital | 50 μs period |

---

## 4. Immutable ROM Parameter Map

Critical safety thresholds are etched into SoC-SenseControl ROM to prevent malicious or accidental fieldbus overrides:

```text
+--------------------------------------------------------------------------+
| ROM HARD BOUNDS (IMMUTABLE)                                              |
+----------------------------------------+---------------------------------+
| Register Name                          | Hard Value / Limit              |
+----------------------------------------+---------------------------------+
| ROM_V_BEARING_TRIP                     | 3.0 V (Max shaft voltage)       |
| ROM_SENSE_NOISE_CEILING                | 500 μV                          |
| ROM_OVERSHOOT_CEILING                  | 25.0 %                          |
| ROM_TEMP_HARD_TRIP                     | 110.0 °C                        |
| ROM_WATCHDOG_TIMEOUT                   | 50.0 μs                         |
| ROM_DRIFT_DECEL_LIMIT                  | 1.15 (Predictive index)         |
+----------------------------------------+---------------------------------+
```
