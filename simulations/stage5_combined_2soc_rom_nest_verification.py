# Copyright (c) 2026 Abhishek Singh (ORCID: 0009-0004-6913-096X)
# Stage 5: Full Combined Verification (2-SoC Sensing, ROM Guardrails, Automation I/F & Project N.E.S.T. Drift)
import numpy as np
import matplotlib.pyplot as plt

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

class AviationCNCSoCController:
    def __init__(self):
        self.rom = ROM_HARD_LIMITS.copy()
        self.prog_warn_v_bearing = 1.5
        self.prog_warn_temp_c = 85.0
        self.prog_drift_score_warn = 0.65
        self.state = "NORMAL_RUN"

    def program_via_automation_if(self, warn_v_bearing=None, warn_temp_c=None):
        clamped = False
        if warn_v_bearing is not None:
            safe_v = float(np.clip(warn_v_bearing, self.rom["v_bearing_warn_min_v"], self.rom["v_bearing_warn_max_v"]))
            clamped = clamped or (safe_v != warn_v_bearing)
            self.prog_warn_v_bearing = safe_v
        if warn_temp_c is not None:
            safe_t = float(np.clip(warn_temp_c, 50.0, self.rom["temp_hard_c"] - 5.0))
            clamped = clamped or (safe_t != warn_temp_c)
            self.prog_warn_temp_c = safe_t
        return clamped

    def predictive_deviation_score(self, v_bearing_pk, temp_c, sense_noise_uv, r_contact_ohm):
        v_norm = v_bearing_pk / self.prog_warn_v_bearing
        t_norm = max(0.0, (temp_c - 40.0) / (self.prog_warn_temp_c - 40.0))
        n_norm = sense_noise_uv / self.rom["sense_noise_hard_uv"]
        r_norm = r_contact_ohm / 4.0
        return float(0.35 * v_norm + 0.25 * t_norm + 0.15 * n_norm + 0.25 * r_norm)

    def evaluate_step(self, v_bus, slew_v_ns, l_bal, c_par, r_damp,
                      c_wr, c_rf, r_contact, l_gnd_local, cmrr_db,
                      temp_c=55.0, encoder_ok=True, link_gap_us=5.0, desat_fault=False):
        t_edge = v_bus / (slew_v_ns * 1e9)
        zeta = (r_damp / 2.0) * np.sqrt(c_par / l_bal)
        overshoot_pct = 100.0 * np.exp(-np.pi * zeta / np.sqrt(1.0 - zeta**2)) if zeta < 1.0 else 0.0

        v_shaft_oc = v_bus * (c_wr / (c_wr + c_rf))
        i_disp_rotor = c_wr * (v_bus / t_edge)
        v_bearing_pk = min(v_shaft_oc, i_disp_rotor * r_contact)

        di_dt = i_disp_rotor / t_edge
        sense_noise_uv = (l_gnd_local * di_dt) * (10.0 ** (-cmrr_db / 20.0)) * 1e6
        drift_score = self.predictive_deviation_score(v_bearing_pk, temp_c, sense_noise_uv, r_contact)

        reasons = []
        if desat_fault or link_gap_us > self.rom["watchdog_timeout_us"] or temp_c >= self.rom["temp_hard_c"]:
            self.state = "FAST_SAFE_GATE"
            reasons.append("Hardware/Watchdog/Thermal Hard Trip")
        elif (not encoder_ok or v_bearing_pk >= self.rom["v_bearing_hard_trip_v"] or
              sense_noise_uv > self.rom["sense_noise_hard_uv"] or overshoot_pct > self.rom["overshoot_hard_pct"] or
              drift_score >= self.rom["drift_score_decel_limit"]):
            self.state = "CONTROLLED_DECEL"
            reasons.append(f"Feedback/Boundary/Drift Limit Reached (score={drift_score:.2f})")
        elif (v_bearing_pk >= self.prog_warn_v_bearing or temp_c >= self.prog_warn_temp_c or
              drift_score >= self.prog_drift_score_warn):
            self.state = "DEGRADED_WARN"
            reasons.append(f"Predictive Deviation Warning (score={drift_score:.2f})")
        else:
            self.state = "NORMAL_RUN"
            reasons.append("All Margins Nominal")

        return {
            "state": self.state,
            "overshoot_pct": overshoot_pct,
            "v_bearing_pk": v_bearing_pk,
            "sense_noise_uv": sense_noise_uv,
            "drift_score": drift_score,
            "reasons": "; ".join(reasons)
        }

def main():
    soc = AviationCNCSoCController()
    was_clamped = soc.program_via_automation_if(warn_v_bearing=4.5, warn_temp_c=82.0)
    assert was_clamped and soc.prog_warn_v_bearing == ROM_HARD_LIMITS["v_bearing_warn_max_v"]
    soc.program_via_automation_if(warn_v_bearing=1.6, warn_temp_c=82.0)

    test_cases = [
        ("1. Normal Nominal Run", dict(
            v_bus=800.0, slew_v_ns=80.0, l_bal=0.8e-6, c_par=180e-12, r_damp=65.0,
            c_wr=4.0e-12, c_rf=120e-12, r_contact=2.0, l_gnd_local=3e-9, cmrr_db=80.0, temp_c=55.0
        ), "NORMAL_RUN"),
        ("2. Near-Warn Margin Check (3.95 Ohm -> 1.26 V, score=0.63)", dict(
            v_bus=800.0, slew_v_ns=80.0, l_bal=0.8e-6, c_par=180e-12, r_damp=65.0,
            c_wr=4.0e-12, c_rf=120e-12, r_contact=3.95, l_gnd_local=3e-9, cmrr_db=80.0, temp_c=58.0
        ), "NORMAL_RUN"),
        ("3. High Stress / Pre-Hard-Trip (6.14 Ohm -> 2.95 V, score=1.24)", dict(
            v_bus=880.0, slew_v_ns=100.0, l_bal=0.8e-6, c_par=180e-12, r_damp=65.0,
            c_wr=4.8e-12, c_rf=120e-12, r_contact=6.14, l_gnd_local=5e-9, cmrr_db=80.0, temp_c=75.0
        ), "CONTROLLED_DECEL"),
        ("4. Crossed Hard Bearing Limit (6.36 Ohm -> 3.05 V)", dict(
            v_bus=880.0, slew_v_ns=100.0, l_bal=0.8e-6, c_par=180e-12, r_damp=65.0,
            c_wr=4.8e-12, c_rf=120e-12, r_contact=6.36, l_gnd_local=5e-9, cmrr_db=80.0, temp_c=75.0
        ), "CONTROLLED_DECEL"),
        ("5. Rigorous Stress + Improved Lube (3.5 Ohm)", dict(
            v_bus=880.0, slew_v_ns=100.0, l_bal=0.96e-6, c_par=216e-12, r_damp=55.0,
            c_wr=4.8e-12, c_rf=120e-12, r_contact=3.5, l_gnd_local=10e-9, cmrr_db=80.0, temp_c=84.0
        ), "DEGRADED_WARN"),
        ("6. Fault Injection: Encoder Drop -> Controlled Decel", dict(
            v_bus=800.0, slew_v_ns=80.0, l_bal=0.8e-6, c_par=180e-12, r_damp=65.0,
            c_wr=4.0e-12, c_rf=120e-12, r_contact=2.0, l_gnd_local=3e-9, cmrr_db=80.0, encoder_ok=False
        ), "CONTROLLED_DECEL"),
        ("7. Fault Injection: Inter-SoC Watchdog Timeout -> Fast Gate", dict(
            v_bus=800.0, slew_v_ns=80.0, l_bal=0.8e-6, c_par=180e-12, r_damp=65.0,
            c_wr=4.0e-12, c_rf=120e-12, r_contact=2.0, l_gnd_local=3e-9, cmrr_db=80.0, link_gap_us=75.0
        ), "FAST_SAFE_GATE"),
    ]

    print("=== FULL COMBINED VERIFICATION REPORT ===")
    all_ok = True
    for name, p, exp in test_cases:
        r = soc.evaluate_step(**p)
        ok = (r["state"] == exp)
        all_ok = all_ok and ok
        print(f"[{'PASS' if ok else 'FAIL'}] {name} -> State={r['state']} | V_brg={r['v_bearing_pk']:.2f} V | Score={r['drift_score']:.2f}")

    print(f"\nALL 7 VERIFICATION CASES PASSED: {all_ok}")

    steps = np.arange(0, 100)
    r_traj = np.linspace(1.8, 6.8, 100)
    t_traj = np.linspace(52.0, 96.0, 100)
    s_map = {"NORMAL_RUN": 0, "DEGRADED_WARN": 1, "CONTROLLED_DECEL": 2, "FAST_SAFE_GATE": 3}
    scores, st_nums = [], []

    for rv, tv in zip(r_traj, t_traj):
        out = soc.evaluate_step(
            v_bus=800.0, slew_v_ns=85.0, l_bal=0.8e-6, c_par=180e-12, r_damp=65.0,
            c_wr=4.0e-12, c_rf=120e-12, r_contact=rv, l_gnd_local=4e-9, cmrr_db=80.0, temp_c=tv
        )
        scores.append(out["drift_score"])
        st_nums.append(s_map[out["state"]])

    fig, ax1 = plt.subplots(figsize=(10, 4))
    ax1.plot(steps, scores, "b-", lw=2, label="Predictive Deviation Score")
    ax1.axhline(soc.prog_drift_score_warn, color="orange", ls="--", label="Warn Threshold (0.65)")
    ax1.axhline(ROM_HARD_LIMITS["drift_score_decel_limit"], color="purple", ls=":", label="Decel Drift Limit (1.15)")
    ax1.set_xlabel("Operating Window / Cycle Index")
    ax1.set_ylabel("Drift Score", color="b")
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="upper left")

    ax2 = ax1.twinx()
    ax2.step(steps, st_nums, "r-", where="post", lw=2)
    ax2.set_ylabel("State", color="r")
    ax2.set_yticks([0, 1, 2, 3])
    ax2.set_yticklabels(["NORMAL", "WARN", "DECEL", "SAFE_GATE"])
    plt.title("Refined Predictive Escalation: NORMAL -> WARN -> CONTROLLED_DECEL")
    fig.tight_layout()
    plt.savefig("stage5_predictive_escalation.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    main()
