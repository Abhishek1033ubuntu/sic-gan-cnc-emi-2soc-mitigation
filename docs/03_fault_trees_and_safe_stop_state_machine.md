# 03. Fault Trees, Predictive Health & Safe-Stop State Machine

**Principal Investigator:** Abhishek Singh (ORCID: 0009-0004-6913-096X)  
**Co-Development:** Google Gemini AI  
**Copyright:** Copyright (c) 2026 Abhishek Singh. All Rights Reserved.

---

## 1. Multi-Stage Iterative Mitigation Architecture

The mitigation strategy applies progressive layers from physical grounding up to SoC-level predictive algorithms:

<p align="center">
  <img src="figures/stage2_mitigation_architecture.jpg" alt="Stage 2 Mitigation Architecture" width="850">
</p>

1. **Mode-Decoupled Impedance Balancing:** Shunt RC/RL networks (R_damp = 65 Ω near Z_0 = 66.7 Ω) critically damp common-mode resonance at 13.26 MHz and absorb broadband energy across 35–62.5 MHz with < 0.1% power overhead.
2. **Conductive Micro-Nano Solid Lubrication:** Formulated through `subatomic-materials-suite` and `ultra-high-rpm-granular-tribology`, replacing insulating film with a 2.0 Ω conductive interface bleeds rotor charge in τ = 0.24 ns, restricting peak shaft voltage to ≤ 0.8 V.
3. **Low-Inductance Grounding Return:** Braided bonding strap limits return path inductance to L_gnd ≤ 3–5 nH.
4. **2-SoC Isolation Barrier:** Eliminates ground-loop coupling into feedback sensors.
5. **Project N.E.S.T. Predictive Deviation Engine:** Predicts failures before threshold breach.

---

## 2. Safe-Stop State Machine

The SoC-SenseControl state machine controls the system transition across four deterministic states:

```text
                 +--------------------------------+
                 |           NORMAL_RUN           |
                 |      (Drift Score < 0.65)      |
                 +--------------------------------+
                                 |
                        Drift Score ≥ 0.65
                                 v
                 +--------------------------------+
                 |         DEGRADED_WARN          |
                 |     (0.65 ≤ Score < 1.15)      |
                 +--------------------------------+
                                 |
              Score ≥ 1.15 / V_bearing ≥ 3.0V / Encoder Fault
                                 v
                 +--------------------------------+
                 |        CONTROLLED_DECEL        |
                 |  (Trajectory ramp-down stop)   |
                 +--------------------------------+
                                 |
            Desat Fault / Watchdog Timeout / Temp ≥ 110°C
                                 v
                 +--------------------------------+
                 |         FAST_SAFE_GATE         |
                 |  (Sub-μs hardware gate clamp)  |
                 +--------------------------------+
```

## State Definitions

NORMAL_RUN: Spindle and axes operate at full performance. Bearing voltage ≤ 0.8 V, sense noise ≤ 10 μV, drift score < 0.65.

DEGRADED_WARN: Early predictive warning triggered by solid-lubricant degradation or temperature drift. Drive alerts the CNC supervisor while finishing the active cutting pass or derating speed.

CONTROLLED_DECEL: Triggered by high shaft voltage (≥ 3.0 V) or encoder fault. Drives decelerate spindle along an orderly trajectory to protect the workpiece and tool.

FAST_SAFE_GATE: Sub-microsecond hardware shutdown triggered by desaturation, overcurrent, or watchdog loss. SoC-Power disables all gates locally.

---

## 3. Project N.E.S.T. Predictive Deviation Engine

The predictive engine continuously evaluates multi-sensor drift:

Score = 0.35 · (V_bearing / V_warn) + 0.25 · (T_bearing / T_warn) + 0.15 · (Noise / Noise_max) + 0.25 · (R_contact / R_nominal)
As lubricant wears or temperature rises, the score tracks the wear trajectory, initiating DEGRADED_WARN and CONTROLLED_DECEL long before unmitigated bearing fluting or turn-to-turn insulation breakdown can occur.
