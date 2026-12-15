# Broadband Common-Mode EMI, Conductive Tribological Bleed-Off & Non-Interfering 2-SoC Predictive Control Architecture for Aviation CNC SiC/GaN Drives

**Principal Investigator & Lead Author:** Abhishek Singh | UIDAI: 9414 9122 9013   
**ORCID:** [https://orcid.org/0009-0004-6913-096X](https://orcid.org/0009-0004-6913-096X)  
**GitHub:** [https://github.com/Abhishek1033ubuntu](https://github.com/Abhishek1033ubuntu)  
**Contact:** abhishek1033@gmail.com | abhishek.s@live.in  
**Copyright:** Copyright (c) 2026 Abhishek Singh. All Rights Reserved.

[![Author ORCID](https://img.shields.io/badge/ORCID-0009--0004--6913--096X-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0004-6913-096X)
[![AI Co-Development](https://img.shields.io/badge/AI%20Co--Development-Google%20Gemini-4285F4?logo=googlegemini&logoColor=white)](https://gemini.google.com/)
[![Powered by Gemini](https://img.shields.io/badge/Analytical%20%26%20Code%20Support-Google%20Gemini%20AI-8E75B2?logo=google&logoColor=white)](https://gemini.google.com/)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Domain](https://img.shields.io/badge/Domain-Aviation%20CNC%20%7C%20SiC%2FGaN%20%7C%202--SoC-0B3D91)](#)
[![Standards](https://img.shields.io/badge/Standards-IEC%2060034--18--41%20%7C%20IEC%2061800--3%20%7C%20CISPR%2011-2E7D32)](#)
[![Verification](https://img.shields.io/badge/Verification%20Suite-7%2F7%20Boundary%20%26%20Stress%20PASS-brightgreen)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)  
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25237276-blue?style=for-the-badge&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25237276)  

---

## 1. Executive Overview & Original Problem Statement

Upgrading high-power industrial and aviation CNC spindle/servo drives from conventional IGBT inverters (`dV/dt ≈ 5–10 kV/μs`) to wide-bandgap Silicon Carbide (SiC) and Gallium Nitride (GaN) MOSFET inverters (`dV/dt ≈ 50–100 kV/μs` with `8–10 ns` switching transitions on an `800 V` DC bus at `50 kHz` PWM) introduces severe high-frequency electromagnetic interference (EMI) and ground-loop coupling challenges.

Across parasitic capacitances—winding-to-stator frame (`2–10 nF`), winding-to-rotor (`~4 pF`), rotor-to-frame bearing film (`~120 pF`), cable shield-to-ground (`1–5 nF`), and device heatsink-to-chassis (`100–500 pF`)—ultra-fast `dV/dt` transitions inject broadband common-mode displacement currents (`I = C · dV/dt`) with spectral knee frequencies extending from `35 MHz` to `62.5 MHz` and harmonic content above `100 MHz`.

### Observed Field & Baseline Failure Symptoms
* **Spindle Bearing Electrical Discharge Machining (EDM) & Fluting:** Capacitive voltage division lifts shaft potential (`~25.8 V` open-circuit peak) above lubricant dielectric breakdown thresholds, triggering repeated micro-arcs across the bearing film (`3–8 A` discharge pulses), raceway pitting, vibration, and acoustic noise.
* **Stator Turn-to-Turn Insulation Stress:** Steep wavefronts traveling down `14–35 m` motor cables reflect at impedance discontinuities, stressing end-turn enamel insulation beyond partial discharge limits.
* **Ground Bounce & Position Feedback Corruption:** Fast common-mode return edges (`di/dt`) flowing across inductive ground paths (`L ≈ 50 nH`) generate ground bounce (`V = L · di/dt ≈ 2.5–4.8 V`), corrupting `1 V<sub>pp</sub>` differential encoders, current sensors (`±8%` noise), and conducted/radiated EMC compliance (`10 MHz`, `25 MHz`, `60 MHz` spectral peaks).

---

## 2. International Standards & Benchmark Context

This architecture addresses technical failure mechanisms governed by international electrical machine, power drive, and functional safety frameworks:

* **IEC 60034-18-41 (Rotating Electrical Machines — Qualification of Type I Electrical Insulation Systems Fed by Voltage Converters):** Defines Impulse Voltage Insulation Classes (IVIC) and partial discharge inception voltage (PDIV) criteria for inverter-fed stator windings ([IEC Webstore — IEC 60034-18-41](https://webstore.iec.ch/en/publication/65356)).
* **IEC 61800-3 (Adjustable Speed Electrical Power Drive Systems — EMC Requirements and Specific Test Methods for PDS and Machine Tools):** Establishes conducted and radiated emission/immunity boundaries specifically applicable to power drive systems embedded in machine tools ([IEC Webstore — IEC 61800-3](https://webstore.iec.ch/en/publication/65056)).
* **CISPR 11 / EN 55011 (Industrial, Scientific and Medical Equipment — Radio-Frequency Disturbance Characteristics):** Governs conducted (`150 kHz – 30 MHz`) and radiated (`30 MHz+`) electromagnetic disturbance limits for industrial equipment ([IEC Webstore — CISPR 11](https://webstore.iec.ch/en/publication/66118)).

---

## 3. Step-by-Step Engineering Progression & Criteria-Driven Methodology

Rather than applying an ad-hoc filter patch, this study progressed through a structured, stage-gated systems-engineering workflow:

1. **Stage 0 — First-Principles Decomposition & Gate Criteria:** Established quantitative pass/fail gates for knee frequency (`f<sub>knee</sub>`), step overshoot (`≤ 25%`), peak bearing voltage (`≤ 2.0 V` nominal / `3.0 V` hard trip), isolated sensing noise (`≤ 500 μV`), and predictive escalation lead time before writing system code.
2. **Stage 1 — Broadband `8–10 ns` PWM Edge & Parasitic Coupling Baseline:** Modeled direct `80 V/ns` and `100 V/ns` edges on an `800 V` bus, proving that while total moved charge per edge (`Q = C · V = 1.20 μC` at `1.5 nF`) remains constant, compressing transition time from `10 ns` to `8 ns` raises peak CM current by `25%` (`120 A → 150 A`) and increases VHF spectral energy (`35–43.7 MHz` knee). 
3. **Stage 2 — Mode-Decoupled Impedance Balancing & Passive Damping:** Evaluated undamped (`R = 1.5 Ω`, `ζ = 0.011`, `Q = 44.44`, `96.5%` overshoot) vs. balanced optimum (`R = 65 Ω` near `Z<sub>0</sub> = 66.7 Ω`, `ζ = 0.488`, `Q = 1.03`, `17.3%` overshoot) vs. critical/overdamped passive damping (`R<sub>crit</sub> = 2Z<sub>0</sub> = 133.3 Ω`, `0%` overshoot) at `f<sub>0</sub> = 13.26 MHz`, confirming frequency-selective passive damping eliminates high-`Q` ringing with `< 0.1%` converter power overhead.
4. **Stage 3 — Voltage-Limited Capacitive Divider & Conductive Solid-Lubricant Bleed-Off:** Replaced insulating grease (`100 kΩ`, `τ = 12,000 ns`, `V<sub>bearing,pk</sub> = 25.81 V`) with a thermally and electrically conductive micro-nano solid lubricant (`2.0 Ω`, `τ = 0.24 ns`, `V<sub>bearing,pk</sub> = 0.64–0.80 V`, `P<sub>avg</sub> = 0.205–0.256 mW`), integrating material-discovery principles from [`subatomic-materials-suite`](https://github.com/Abhishek1033ubuntu/subatomic-materials-suite) and [`ultra-high-rpm-granular-tribology`](https://github.com/Abhishek1033ubuntu/ultra-high-rpm-granular-tribology).
5. **Stage 4 — Non-Interfering Multi-SoC Partitioning & Galvanic Isolation:** Separated high-voltage switching electronics from precision sensing across two physically partitioned chips (`SoC-Power` and `SoC-SenseControl`) with `3 nH` local reference inductance and `80 dB` CMTI/CMRR isolation, cutting encoder ground-bounce noise from `2.50 V` (shared `50 nH` ground) down to `9.60–15.00 μV`.
6. **Stage 5 — ROM Guardrails, Industrial Automation Interface & `Project N.E.S.T.` Predictive Control:** Added immutable boot/safety bounds in ROM, programmable operational warning thresholds for PLC/CNC fieldbus integration, and a multi-sensor predictive deviation score inspired by [`project-nest`](https://github.com/Abhishek1033ubuntu/project-nest) to trigger `DEGRADED_WARN` and `CONTROLLED_DECEL` ahead of hard faults.
7. **Stage 6 — Full Boundary, Fault-Injection & Stress Verification:** Validated 7 deterministic test scenarios (nominal, near-warning boundary, pre-hard-trip boundary, hard bearing trip, rigorous stress at `880 V / 100 V/ns / +20% L-C`, encoder drop injection, and inter-SoC watchdog timeout) with **7/7 PASS** confirmation.

---

![Stage 1 Baseline Physics](docs/figures/stage1_baseline_physics.jpg)
![Stage 2 Mitigation Architecture](docs/figures/stage2_mitigation_architecture.jpg)
![Stage 3 2-SoC Architecture](docs/figures/stage3_2soc_architecture.jpg)

---

## 4. Non-Interfering Two-SoC Aviation CNC Control Architecture

```text
+---------------------------------------+         +-----------------------------------------------+
|     SoC-Power (Fast Switching Side)   |         |   SoC-SenseControl (Quiet Precision Side)     |
|                                       |         |                                               |
|  * SiC/GaN Gate-Drive & Dead-Time     | <=====> |  * Differential Encoder / Resolver Front-End  |
|  * Mode-Decoupled Damping Supervision |  High-  |  * Tribological Contact & Thermal Telemetry   |
|  * Sub-us Desat / Overcurrent Trip    |  CMRR   |  * Immutable ROM Safety Bounds + PLC Regs     |
|  * Symmetrical U/V/W Phase Lanes      |  Isol.  |  * Project N.E.S.T. Predictive Drift Engine   |
|  * Tight Kelvin Local Return (3 nH)   | Barrier |  * Safe-Stop State Machine (WARN/DECEL/GATE)  |
+---------------------------------------+         +-----------------------------------------------+
                   |                                                      |
                   v                                                      v
    [ 800 V SiC Inverter & Damped Z0 ]                    [ Aviation CNC / Industrial Automation ]
                   |                                                      ^
                   v                                                      |
    [ Spindle Motor + Conductive Nano-Lube ] -----------------------------+
```

Safe-Stop State Machine
•	NORMAL_RUN: All electrical, thermal, and tribological margins nominal (DriftScore < 0.65).
•	DEGRADED_WARN: Triggered early by rising contact resistance, bearing voltage drift, or thermal slope (DriftScore ≥ 0.65), alerting the CNC controller to derate or finish a cut safely.
•	CONTROLLED_DECEL: Ordered trajectory deceleration triggered by encoder degradation, persistent multi-sensor drift (DriftScore ≥ 1.15), or bearing voltage reaching 3.0 V.
•	FAST_SAFE_GATE: Sub-microsecond hardware gate clamping triggered by phase desaturation, over-temperature (≥ 110 °C), or inter-SoC watchdog timeout (> 50 μs).

---

## 5. What Makes This Architecture Different From Conventional Solutions
Design Dimension	Conventional Industrial VFD Mitigation	This Architecture (Aviation CNC 2-SoC + Tribology)
Bearing EDM Protection	Adds external shaft grounding brushes (wear-prone) or insulated ceramic bearings (blocks current but leaves shaft floating)	Uses a conductive micro-nano solid lubricant (2.0 Ω) for continuous sub-nanosecond (0.24 ns) charge bleed-off and thermal dissipation without mechanical brush wear
High-Frequency Ringing	Relies on bulky output reactors or single-frequency filters that can detune on 8–10 ns SiC/GaN edges	Uses mode-decoupled impedance balancing (R<sub>damp</sub> ≈ Z<sub>0</sub>) to suppress high-Q resonance across 1–200 MHz with < 0.1% power loss
Control & Sensing Immunity	Co-locates driver and control logic on a shared PCB ground plane vulnerable to L · di/dt ground bounce (2.5–4.8 V)	Partitions non-interfering electronics across two isolated SoCs (SoC-Power vs. SoC-SenseControl), reducing sense noise to ~9.6 μV
Fault Response Strategy	Reactive hard trips after threshold failure, risking scrapped aerospace parts	Combines ROM-enforced hard limits, programmable automation thresholds, and Project N.E.S.T. predictive drift scoring for proactive WARN → DECEL escalation

---

## 6. Running All Simulations Directly in Google Colab

You can clone this repository directly inside any Google Colab notebook and execute all four verification modules sequentially:

```
Python
# Paste into a Google Colab cell to clone and run the complete verification suite
!git clone [https://github.com/Abhishek1033ubuntu/](https://github.com/Abhishek1033ubuntu/)<YOUR_REPO_SLUG>.git
%cd <YOUR_REPO_SLUG>

!python simulations/stage1_broadband_edge_coupling.py
!python simulations/stage2_mode_decoupled_damping.py
!python simulations/stage3_4_tribology_2soc_isolation.py
!python simulations/stage5_combined_2soc_rom_nest_verification.py

```

---

## 7. Related Repositories & Ecosystem

IntegrationGranular & Solid Tribology Modeling: Abhishek1033ubuntu/ultra-high-rpm-granular-tribology
Subatomic & Solid-State Material Discovery: Abhishek1033ubuntu/subatomic-materials-suite
Predictive Causal Deviation & Maintenance Framework: Abhishek1033ubuntu/project-nest

---

## 8. AI Collaboration & Attribution Statement

This proof-of-concept architecture and simulation suite were developed through human-directed systems engineering by Abhishek Singh (defining the aviation CNC problem statement, multi-domain physical hypotheses, non-interfering SoC partitioning rules, ROM/automation integration, and stage-gate criteria) in structured technical collaboration with Google Gemini, which assisted in physical boundary evaluation, transfer-function and capacitive-divider formulation, bug identification/refinement, and Python verification script synthesis.

---

## Repository Structure

```
aviation-cnc-sic-gan-emi-2soc-mitigation/
├── README.md                                              # Comprehensive project overview, badges, architecture & Colab runner
├── References.md                                          # IEC/CISPR standards, author prior repos & IP withholding notice
├── LICENSE                                                # MIT / Open-Science attribution license (Copyright (c) 2026 Abhishek Singh)
├── requirements.txt                                       # Exact Python dependencies (numpy, scipy, matplotlib)
├── docs/
│   ├── 01_problem_statement_and_baseline_physics.md       # 800 V / 80-100 V/ns parasitic coupling & failure analysis
│   ├── 02_non_interfering_2soc_architecture_spec.md       # SoC-Power vs. SoC-SenseControl partitioning, isolation & ROM map
│   └── 03_fault_trees_and_safe_stop_state_machine.md      # NORMAL -> WARN -> DECEL -> FAST_SAFE_GATE specification
├── simulations/
│   ├── __init__.py                                        # Package initializer for clean module imports
│   ├── config_parameters.py                               # Centralized physical, tribological, 2-SoC & ROM constants
│   ├── stage1_broadband_edge_coupling.py                  # Direct 80/100 V/ns edge & broadband spectral envelope model
│   ├── stage2_mode_decoupled_damping.py                   # Mode-decoupled impedance balancing & passive damping analysis
│   ├── stage3_tribological_charge_bleedoff.py             # Voltage-limited capacitive divider & conductive nano-lube model
│   ├── stage4_2soc_galvanic_isolation.py                  # Shared ground bounce vs. 2-SoC isolated sensing noise model
│   ├── stage5_combined_normal_and_stress_test.py          # Integrated 4-stage normal vs. rigorous stress suite
│   └── stage6_2soc_rom_nest_full_verification.py          # 7-case boundary/fault-injection suite & Project N.E.S.T. drift plot
└── notebooks/
    └── Aviation_CNC_SiC_EMI_2SoC_Master_Colab.ipynb       # Single-click Google Colab master runner

```
---

## AI Co-Development & Analytical Attribution (Google Gemini)

This open-science engineering architecture and verification suite was conceived, directed, and validated by **Abhishek Singh** (Principal Investigator & Systems Architect) in structured technical collaboration with **Google Gemini AI**:

* **Human Systems Direction (Abhishek Singh):** Defined the original wide-bandgap SiC/GaN aviation CNC EMI & ground-loop challenge; formulated the multi-domain hypothesis coupling mode-decoupled impedance balancing with conductive micro-nano solid lubrication (`ultra-high-rpm-granular-tribology` & `subatomic-materials-suite`); established the non-interfering two-chip partitioning rule (`SoC-Power` vs. `SoC-SenseControl`); specified immutable ROM safety bounds and industrial automation programmability; and integrated predictive drift anticipation (`project-nest`).
* **AI Analytical & Simulation Support (Google Gemini):** Provided first-principles physical boundary verification (`f<sub>knee</sub>`, characteristic impedance `Z<sub>0</sub>`, critical damping `R<sub>crit</sub>`, and voltage-limited capacitive shaft divider modeling), diagnosed and corrected numerical/API edge cases during iterative testing, synthesized the modular Python/SciPy verification scripts for Google Colab, and structured the 7-case normal, boundary, fault-injection, and rigorous stress verification suite.

---

## ⚡ Support

| Platform | Link |
| :--- | :--- |
| **PayPal** | [![PayPal](https://img.shields.io/badge/Donate-PayPal-blue.svg?logo=paypal)](https://www.paypal.me/Abhishek1033ubuntu) |
| **GitHub Sponsors** | [![GitHub Sponsors](https://img.shields.io/badge/Sponsor-GitHub-ea4aaa.svg?logo=github)](https://github.com/sponsors/Abhishek1033ubuntu) |

