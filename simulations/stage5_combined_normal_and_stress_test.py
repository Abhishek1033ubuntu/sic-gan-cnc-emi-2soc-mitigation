# Copyright (c) 2026 Abhishek Singh (ORCID: 0009-0004-6913-096X)
# Co-Development Support: Google Gemini AI
# Stage 5: Integrated Multi-Stage Normal vs. Rigorous Stress Verification

import numpy as np
import matplotlib.pyplot as plt
from config_parameters import NOMINAL_DRIVE_PARAMS, STRESS_DRIVE_PARAMS


def evaluate_operating_point(name, cfg):
    t_edge = cfg["v_bus"] / (cfg["slew_v_ns"] * 1e9)
    i_cm_pk = cfg["c_cm"] * (cfg["v_bus"] / t_edge)
    f_knee_mhz = (0.35 / t_edge) / 1e6

    zeta = (cfg["r_damp"] / 2.0) * np.sqrt(cfg["c_par"] / cfg["l_bal"])
    q_factor = 1.0 / (2.0 * zeta) if zeta > 0 else float("inf")
    overshoot_pct = 100.0 * np.exp(-np.pi * zeta / np.sqrt(max(1.0 - zeta ** 2, 1e-12))) if zeta < 1.0 else 0.0

    v_shaft_oc = cfg["v_bus"] * (cfg["c_wr"] / (cfg["c_wr"] + cfg["c_rf"]))
    i_disp_rotor = cfg["c_wr"] * (cfg["v_bus"] / t_edge)
    v_bearing_pk = min(v_shaft_oc, i_disp_rotor * cfg["r_contact"])
    tau_ns = cfg["r_contact"] * cfg["c_rf"] * 1e9
    duty_edge = 2.0 * t_edge * cfg["f_sw"]
    p_bearing_mw = ((v_bearing_pk ** 2) / max(cfg["r_contact"], 1e-9)) * duty_edge * 1e3

    di_dt = i_disp_rotor / t_edge
    sense_noise_uv = (cfg["l_gnd_local"] * di_dt) * (10.0 ** (-cfg["cmrr_db"] / 20.0)) * 1e6

    return {
        "name": name,
        "f_knee_mhz": f_knee_mhz,
        "i_cm_pk": i_cm_pk,
        "zeta": zeta,
        "q_factor": q_factor,
        "overshoot_pct": overshoot_pct,
        "v_bearing_pk": v_bearing_pk,
        "tau_ns": tau_ns,
        "p_bearing_mw": p_bearing_mw,
        "sense_noise_uv": sense_noise_uv,
    }


def main():
    norm_res = evaluate_operating_point("Normal Operation", NOMINAL_DRIVE_PARAMS)
    stress_res = evaluate_operating_point("Rigorous Stress", STRESS_DRIVE_PARAMS)

    for r in (norm_res, stress_res):
        print(f"=== {r['name']} ===")
        print(f"  f_knee={r['f_knee_mhz']:.1f} MHz | Peak I_cm={r['i_cm_pk']:.1f} A | zeta={r['zeta']:.3f} | Q={r['q_factor']:.2f}")
        print(f"  Overshoot={r['overshoot_pct']:.1f}% | V_bearing_pk={r['v_bearing_pk']:.2f} V | tau={r['tau_ns']:.2f} ns")
        print(f"  P_bearing_avg={r['p_bearing_mw']:.3f} mW | Isolated Sense Noise={r['sense_noise_uv']:.2f} uV\n")

    metrics = ["Overshoot (%)", "Bearing Peak (V)", "Sense Noise (mV)"]
    n_vals = [norm_res["overshoot_pct"], norm_res["v_bearing_pk"], norm_res["sense_noise_uv"] / 1e3]
    s_vals = [stress_res["overshoot_pct"], stress_res["v_bearing_pk"], stress_res["sense_noise_uv"] / 1e3]

    x = np.arange(len(metrics))
    w = 0.35
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(x - w / 2, n_vals, w, label="Normal")
    ax.bar(x + w / 2, s_vals, w, label="Rigorous Stress")
    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.set_ylabel("Magnitude")
    ax.set_title("Stage 5: Normal vs. Rigorous Stress Summary")
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend()
    plt.tight_layout()
    plt.savefig("stage5_combined_stress_output.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
