"""Generate 7 Storytelling-with-Data (SWD) compliant Vietnamese figures for the 16-slide deck.

Follows all 6 SWD lessons:
- Zero-baseline for all bar charts; Dumbbell/Dot Plot when zooming into 70%-100%
- Gray + 1/2 Strategic Accent palette matching the Mint-Teal (#0E9F9A) & Coral (#D94701) deck
- Direct data labels, zero overlapping legends, sorted logical order, Vietnamese plain language
- Reads verified CSVs only; never modifies locked Protocol 1.0 `results/`
"""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".cache/matplotlib"))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import pandas as pd

OUT = ROOT / "report" / "figures_swd"
OUT.mkdir(parents=True, exist_ok=True)

TEAL = "#0E9F9A"
TEAL_DARK = "#0A5C63"
CORAL = "#D94701"
GRAY_LIGHT = "#CBD5E1"
GRAY_MID = "#94A3B8"
GRAY_TEXT = "#475569"
DARK_TEXT = "#1E293B"

ACTIVITIES = ["WALKING", "WALKING_UPSTAIRS", "WALKING_DOWNSTAIRS", "SITTING", "STANDING", "LAYING"]
VN_ACTS = ["Đi bộ", "Lên cầu thang", "Xuống cầu thang", "Ngồi", "Đứng", "Nằm"]

plt.rcParams.update({
    "font.family": "Segoe UI",
    "font.size": 10.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#CBD5E1",
    "text.color": DARK_TEXT,
    "axes.labelcolor": GRAY_TEXT,
    "xtick.color": GRAY_TEXT,
    "ytick.color": GRAY_TEXT,
})


def plot_01_class_distribution():
    summary = json.loads((ROOT / "results/data_summary.json").read_text(encoding="utf-8"))
    fit_c = [summary["fit_train"]["class_counts"][a] for a in ACTIVITIES]
    val_c = [summary["validation"]["class_counts"][a] for a in ACTIVITIES]
    tst_c = [summary["test"]["class_counts"][a] for a in ACTIVITIES]

    fig, ax = plt.subplots(figsize=(8.6, 4.7), layout="constrained")
    x = np.arange(6)
    w = 0.26
    ax.bar(x - w, fit_c, width=w, color=GRAY_LIGHT, label="Dạy máy (17 người)")
    ax.bar(x, val_c, width=w, color=TEAL, label="Chọn máy (4 người)")
    ax.bar(x + w, tst_c, width=w, color=TEAL_DARK, label="Thi thật (9 người)")

    for i in range(6):
        ax.text(x[i] - w, fit_c[i] + 22, str(fit_c[i]), ha="center", va="bottom", fontsize=8.5, color=GRAY_TEXT)
        ax.text(x[i], val_c[i] + 22, str(val_c[i]), ha="center", va="bottom", fontsize=8.5, color=TEAL_DARK, fontweight="bold")
        ax.text(x[i] + w, tst_c[i] + 22, str(tst_c[i]), ha="center", va="bottom", fontsize=8.5, color=TEAL_DARK)

    ax.set(xticks=x, xticklabels=VN_ACTS, ylim=(0, 1320), ylabel="Số đoạn đo (2,56 giây)")
    ax.set_title("Cả 3 nhóm người tách biệt đều có đủ và cân đối 6 hoạt động", loc="left", fontsize=12.5, fontweight="bold", pad=26, color=TEAL_DARK)
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.0, 1.07), ncol=3, fontsize=9.5)
    fig.savefig(OUT / "swd_01_class_distribution.png", dpi=200, facecolor="white")
    plt.close(fig)


def plot_02_model_comparison():
    test = pd.read_csv(ROOT / "results/metrics_summary.csv").set_index("model").loc[["cnn_a", "cnn_b", "cnn_c"]]
    val = pd.read_csv(ROOT / "results/validation_metrics_summary.csv").set_index("model").loc[["cnn_a", "cnn_b", "cnn_c"]]

    fig, ax = plt.subplots(figsize=(8.8, 4.4), layout="constrained")
    x = np.arange(3)
    w = 0.34
    val_vals = val["accuracy_mean"].to_numpy() * 100
    tst_vals = test["accuracy_mean"].to_numpy() * 100
    val_sd = val["accuracy_std"].to_numpy() * 100
    tst_sd = test["accuracy_std"].to_numpy() * 100

    # Gray for A & C, Teal highlight for selected CNN-B
    val_colors = [GRAY_LIGHT, "#99E2DC", GRAY_LIGHT]
    tst_colors = [GRAY_MID, TEAL, GRAY_MID]

    b1 = ax.bar(x - w / 2, val_vals, width=w, yerr=val_sd, capsize=3.5, color=val_colors, edgecolor="none")
    b2 = ax.bar(x + w / 2, tst_vals, width=w, yerr=tst_sd, capsize=3.5, color=tst_colors, edgecolor="none")

    for i in range(3):
        fw = "bold" if i == 1 else "normal"
        col_t = TEAL_DARK if i == 1 else GRAY_TEXT
        ax.text(x[i] - w / 2, val_vals[i] + val_sd[i] + 1.4, f"{val_vals[i]:.1f}%", ha="center", va="bottom", fontsize=9.5, color=GRAY_TEXT)
        ax.text(x[i] + w / 2, tst_vals[i] + tst_sd[i] + 1.4, f"{tst_vals[i]:.2f}%", ha="center", va="bottom", fontsize=10.5, fontweight=fw, color=col_t)

    # Custom clean top legend (zero overlap)
    from matplotlib.patches import Patch
    handles = [
        Patch(facecolor="#99E2DC", label="Nhóm chọn máy (4 người) — CNN-B nổi bật"),
        Patch(facecolor=TEAL, label="Nhóm thi thật (9 người) — CNN-B đạt cao nhất"),
    ]
    ax.legend(handles=handles, frameon=False, loc="upper left", bbox_to_anchor=(0.0, 1.08), ncol=2, fontsize=9.2)
    ax.set(xticks=x, xticklabels=["CNN-A\n(Nhẹ — 7,5k)", "CNN-B (chọn)\n(Vừa — 36,3k)", "CNN-C\n(Nặng — 85,6k)"], ylim=(0, 112), ylabel="Tỷ lệ đoán đúng (%)")
    ax.set_title("CNN-B đạt 91,53% trên nhóm thi thật — bản nặng hơn (CNN-C) không giỏi hơn", loc="left", fontsize=12, fontweight="bold", pad=26, color=TEAL_DARK)
    fig.savefig(OUT / "swd_02_model_comparison.png", dpi=200, facecolor="white")
    plt.close(fig)


def plot_03_confusion_cnn_b():
    m = json.loads((ROOT / "results/runs/cnn_b_seed42/test_metrics.json").read_text(encoding="utf-8"))
    cm = np.array(m["confusion_matrix"])
    rec = cm / cm.sum(axis=1, keepdims=True)

    fig, axes = plt.subplots(1, 2, figsize=(11.2, 5.2), layout="constrained")
    for ax, vals, title, is_cnt in zip(axes, (cm, rec), ("Số đoạn đo thực tế (tổng 2.947)", "Tỷ lệ nhận đúng theo từng hoạt động (%)"), (True, False)):
        ax.imshow(vals, cmap="YlGnBu", vmin=0, vmax=cm.max() if is_cnt else 1.0)
        ax.set(xticks=range(6), yticks=range(6), xticklabels=VN_ACTS, yticklabels=VN_ACTS,
               xlabel="Máy đoán", ylabel="Thực tế", title=title)
        plt.setp(ax.get_xticklabels(), rotation=28, ha="right", rotation_mode="anchor")
        for i in range(6):
            for j in range(6):
                lbl = str(vals[i, j]) if is_cnt else f"{vals[i, j]*100:.1f}%"
                is_ss_err = (i == 3 and j == 4) or (i == 4 and j == 3)
                txt_col = CORAL if is_ss_err else ("white" if vals[i, j] > 0.52 * (cm.max() if is_cnt else 1.0) else DARK_TEXT)
                fw = "bold" if (i == j or is_ss_err) else "normal"
                ax.text(j, i, lbl, ha="center", va="center", fontsize=8.8, fontweight=fw, color=txt_col)
        # Gestalt Enclosure: Coral box around the Sitting <-> Standing 2x2 hotspot
        rect = Rectangle((2.52, 2.52), 1.96, 1.96, fill=False, edgecolor=CORAL, linewidth=2.4)
        ax.add_patch(rect)

    fig.suptitle("Khung cam: Riêng cặp Ngồi ↔ Đứng chiếm 197 / 265 lỗi (74,3%) ở CNN-B (lượt 42)", fontsize=12.5, fontweight="bold", color=TEAL_DARK)
    fig.savefig(OUT / "swd_03_confusion_cnn_b.png", dpi=200, facecolor="white")
    plt.close(fig)


def plot_04_subject_accuracy():
    df = pd.read_csv(ROOT / "results/test_subject_metrics.csv")
    sub = df[df.model == "cnn_b"].groupby("subject_id")["accuracy"].agg(["mean", "std"]).sort_values("mean", ascending=True)
    means = sub["mean"].to_numpy() * 100
    sds = sub["std"].to_numpy() * 100
    labels = [f"Người số {sid}" for sid in sub.index]

    colors = []
    for sid in sub.index:
        if sid == 10:
            colors.append(CORAL)
        elif sid == 24:
            colors.append(TEAL)
        else:
            colors.append(GRAY_LIGHT)

    fig, ax = plt.subplots(figsize=(8.6, 5.2), layout="constrained")
    y = np.arange(len(sub))
    ax.barh(y, means, xerr=sds, height=0.62, color=colors, capsize=3, ecolor=GRAY_TEXT)
    ax.axvline(91.53, linestyle="--", color=TEAL_DARK, linewidth=1.4)
    ax.text(92.8, 0.0, "Trung bình\n91,5%", ha="left", va="center", fontsize=9.2, fontweight="bold", color=TEAL_DARK)

    for i, (m_val, sd_val, sid) in enumerate(zip(means, sds, sub.index)):
        col = CORAL if sid == 10 else (TEAL_DARK if sid == 24 else GRAY_TEXT)
        fw = "bold" if sid in (10, 24) else "normal"
        ax.text(m_val + sd_val + 1.2, i, f"{m_val:.1f}%", va="center", ha="left", fontsize=10, fontweight=fw, color=col)

    ax.set(yticks=y, yticklabels=labels, xlim=(0, 110), xlabel="Tỷ lệ đoán đúng trung bình qua 3 lượt (%)")
    ax.set_title("Độ chính xác phân hóa mạnh: Người số 10 tụt xuống 71,9% trong khi số 24 đạt 99,9%", loc="left", fontsize=11.5, fontweight="bold", pad=12, color=TEAL_DARK)
    fig.savefig(OUT / "swd_04_subject_accuracy.png", dpi=200, facecolor="white")
    plt.close(fig)


def plot_05_confidence_calibration():
    pred42 = pd.read_csv(ROOT / "results/runs/cnn_b_seed42/test_predictions.csv")
    probs = pred42[[f"p_{act}" for act in ACTIVITIES]].to_numpy()
    conf = probs.max(axis=1) * 100
    y_true, y_pred = pred42["y_true"].to_numpy(), pred42["y_pred"].to_numpy()
    ok = y_true == y_pred
    ss = ((y_true == 3) & (y_pred == 4)) | ((y_true == 4) & (y_pred == 3))
    bins_df = pd.read_csv(ROOT / "results_academic_v2/e5_reliability_bins_seed42.csv").dropna(subset=["accuracy", "confidence"])

    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.4), layout="constrained")
    bins_h = np.linspace(30, 100, 15)
    axes[0].hist(conf[ok], bins=bins_h, density=True, alpha=0.55, color=GRAY_MID, label=f"Đoán đúng (TB {conf[ok].mean():.0f}%)")
    axes[0].hist(conf[ss], bins=bins_h, density=True, alpha=0.78, color=CORAL, label=f"Nhầm Ngồi ↔ Đứng (TB {conf[ss].mean():.0f}%)")
    axes[0].axvspan(80, 100, color="#FFF7ED", alpha=0.65, zorder=0)
    axes[0].axvline(80, linestyle="--", color=CORAL, linewidth=1.3)
    axes[0].text(81.5, 0.105, "Vùng 'tự tin sai'\n(≥ 80%)", fontsize=8.8, fontweight="bold", color=CORAL)
    axes[0].set(xlabel="Mức độ tự tin của máy (%)", ylabel="Mật độ phân bố", title="(A) Máy vẫn rất tự tin ngay cả khi nhầm Ngồi–Đứng")
    axes[0].legend(frameon=False, loc="upper left", fontsize=8.8)

    centers = ((bins_df["bin_low"] + bins_df["bin_high"]) / 2) * 100
    axes[1].plot([0, 100], [0, 100], linestyle="--", color=GRAY_MID, label="Tự tin khớp tuyệt đối thực tế")
    axes[1].bar(centers, bins_df["accuracy"] * 100, width=7.5, color=TEAL, alpha=0.85, label="Tỷ lệ đúng thực tế")
    axes[1].set(xlim=(0, 100), ylim=(0, 105), xlabel="Mức tự tin máy báo (%)", ylabel="Tỷ lệ đúng thực tế (%)", title="(B) Biểu đồ độ khớp tự tin (ECE = 0,0223)")
    axes[1].legend(frameon=False, loc="upper left", fontsize=8.8)
    fig.savefig(OUT / "swd_05_confidence_calibration.png", dpi=200, facecolor="white")
    plt.close(fig)


def plot_06_cnn_vs_handcrafted():
    df = pd.read_csv(ROOT / "results_academic_v2/e3_test_summary.csv").set_index("model")
    order = ["majority_baseline", "cnn_a", "cnn_c", "cnn_b", "random_forest", "rbf_svm"]
    names = [
        "Đoán bừa 1 việc (Nằm)",
        "CNN-A (9 dòng thô)",
        "CNN-C (9 dòng thô)",
        "CNN-B (được chọn — 9 dòng thô)",
        "Random Forest (561 chỉ số)",
        "SVM truyền thống (561 chỉ số)",
    ]
    vals = df.loc[order, "test_accuracy_mean"].to_numpy() * 100
    sds = df.loc[order, "test_accuracy_std"].to_numpy() * 100
    colors = [GRAY_LIGHT, GRAY_LIGHT, GRAY_LIGHT, TEAL, GRAY_MID, CORAL]

    fig, ax = plt.subplots(figsize=(11.2, 3.6), layout="constrained")
    y = np.arange(len(order))
    ax.barh(y, vals, xerr=sds, height=0.60, color=colors, capsize=3, ecolor=GRAY_TEXT)

    for i, (v, sd, key) in enumerate(zip(vals, sds, order)):
        col = CORAL if key == "rbf_svm" else (TEAL_DARK if key == "cnn_b" else GRAY_TEXT)
        fw = "bold" if key in ("cnn_b", "rbf_svm") else "normal"
        extra = "   ← Chạy chỉ 2,3 giây, cao nhất tổng thể" if key == "rbf_svm" else ("   ← AI gọn nhẹ tự học từ sóng thô" if key == "cnn_b" else "")
        ax.text(v + sd + 1.0, i, f"{v:.2f}%{extra}", va="center", ha="left", fontsize=9.8, fontweight=fw, color=col)

    ax.set(yticks=y, yticklabels=names, xlim=(0, 128), xlabel="Tỷ lệ đoán đúng trên 9 người thi thật (%)")
    ax.set_title("Xếp hạng 6 cách làm (trục bắt đầu từ 0%): CNN-B ngang Random Forest, thua SVM 3,8 điểm %", loc="left", fontsize=11.8, fontweight="bold", pad=10, color=TEAL_DARK)
    fig.savefig(OUT / "swd_06_cnn_vs_handcrafted.png", dpi=200, facecolor="white")
    plt.close(fig)


def plot_07_dynamic_vs_static_dumbbell():
    """Dumbbell/Dot plot (SWD Chapter 2 & 9 compliant: zooming 72%-100% cleanly without truncating bars!)."""
    p1 = pd.read_csv(ROOT / "results/test_class_metrics.csv")
    e3 = pd.read_csv(ROOT / "results_academic_v2/e3_class_metrics.csv")
    cnn_b = p1[p1.model == "cnn_b"].groupby("activity")["recall"].mean().loc[ACTIVITIES].to_numpy() * 100
    svm = e3[e3.model == "rbf_svm"].groupby("activity")["recall"].mean().loc[ACTIVITIES].to_numpy() * 100

    # Order: Static postures at bottom (highlighted) -> Dynamic at top
    idx_order = [3, 4, 2, 1, 0, 5]  # Sitting, Standing, Downstairs, Upstairs, Walking, Laying
    y_labels = [VN_ACTS[i] for i in idx_order]
    c_vals = [cnn_b[i] for i in idx_order]
    s_vals = [svm[i] for i in idx_order]

    fig, ax = plt.subplots(figsize=(8.6, 4.9), layout="constrained")
    y = np.arange(len(idx_order))

    # Soft highlight band for Sitting & Standing
    ax.axhspan(-0.45, 1.45, color="#FFF7ED", alpha=0.8, zorder=0)
    ax.text(72.8, 0.5, "Tư thế tĩnh\n(SVM thắng rõ)", fontsize=9.2, fontweight="bold", color=CORAL, va="center")

    for i, (cv, sv) in enumerate(zip(c_vals, s_vals)):
        line_col = TEAL if cv > sv else CORAL
        ax.plot([cv, sv], [i, i], color=line_col, linewidth=2.6, alpha=0.75, zorder=2)

    ax.scatter(c_vals, y, s=110, color=TEAL, zorder=4, label="CNN-B (AI tự đọc 9 dòng thô)")
    ax.scatter(s_vals, y, s=105, color=CORAL, marker="D", zorder=4, label="SVM (561 chỉ số tính sẵn)")

    for i, (cv, sv) in enumerate(zip(c_vals, s_vals)):
        if abs(cv - sv) < 1.2:
            ax.text(max(cv, sv) + 0.9, i, f"{cv:.1f}% / {sv:.1f}%", va="center", ha="left", fontsize=9.0, color=GRAY_TEXT)
        elif cv > sv:
            ax.text(cv + 0.8, i, f"{cv:.1f}%", va="center", ha="left", fontsize=9.5, fontweight="bold", color=TEAL_DARK)
            ax.text(sv - 0.8, i, f"{sv:.1f}%", va="center", ha="right", fontsize=9.2, color=CORAL)
        else:
            ax.text(sv + 0.8, i, f"{sv:.1f}%", va="center", ha="left", fontsize=9.5, fontweight="bold", color=CORAL)
            ax.text(cv - 0.8, i, f"{cv:.1f}%", va="center", ha="right", fontsize=9.2, color=TEAL_DARK)

    ax.set(yticks=y, yticklabels=y_labels, xlim=(71.5, 105.5), xlabel="Tỷ lệ nhận đúng từng hoạt động (%)")
    ax.set_title("Biểu đồ chấm nối: CNN-B thắng Xuống cầu thang (+6,4%), SVM thắng Ngồi & Đứng (+11–14%)", loc="left", fontsize=11.0, fontweight="bold", pad=26, color=TEAL_DARK)
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.0, 1.07), ncol=2, fontsize=9.5)
    fig.savefig(OUT / "swd_07_dynamic_vs_static_dumbbell.png", dpi=200, facecolor="white")
    plt.close(fig)


def plot_08_learning_curves():
    """SWD-compliant learning curves: 1 shared legend (not 6!), integer epochs, Gray+Teal, shaded overfitting zone."""
    fig, axes = plt.subplots(3, 1, figsize=(8.2, 6.4), layout="constrained")
    seeds = [(42, "Lượt 1 (seed 42)"), (123, "Lượt 2 (seed 123)"), (2026, "Lượt 3 (seed 2026)")]
    for idx, (seed, label) in enumerate(seeds):
        ax = axes[idx]
        hist = pd.read_csv(ROOT / f"results/runs/cnn_b_seed{seed}/history.csv")
        best = int(json.loads((ROOT / f"results/runs/cnn_b_seed{seed}/validation_metrics.json").read_text(encoding="utf-8"))["best_epoch"])
        ep = hist["epoch"].to_numpy() + 1
        tr_loss = hist["loss"].to_numpy()
        vl_loss = hist["val_loss"].to_numpy()
        best_val = vl_loss[best - 1]

        # Shade overfitting region after best epoch
        ax.axvspan(best, ep[-1], color="#FFF7ED", alpha=0.85, zorder=0)
        ax.axvline(best, linestyle="--", color=CORAL, linewidth=1.3, zorder=2)

        ax.plot(ep, tr_loss, color=GRAY_MID, linewidth=1.8, label="Độ lỗi lúc ôn bài (17 người học)", zorder=3)
        ax.plot(ep, vl_loss, color=TEAL, linewidth=2.3, label="Độ lỗi lúc kiểm tra (4 người chọn)", zorder=4)
        ax.scatter([best], [best_val], color=CORAL, s=65, zorder=5, label="Điểm lưu máy tốt nhất")

        # Direct callout on overfitting zone
        y_top = max(tr_loss.max(), vl_loss.max()) * 0.82
        ax.text(best + (ep[-1] - best) * 0.5, y_top,
                f"Lưu ở vòng {best}\n(Sau đó bắt đầu học vẹt → dừng sớm)",
                ha="center", va="top", fontsize=8.8, fontweight="bold", color=CORAL)

        # Clean integer x-ticks
        step = 2 if ep[-1] >= 12 else 1
        ax.set_xticks(np.arange(2, ep[-1] + 1, step))
        ax.set_xlim(1, ep[-1] + 0.3)
        ax.set_ylabel("Độ lỗi (Loss)")
        ax.set_title(label, loc="left", fontsize=10.5, fontweight="bold", color=TEAL_DARK)
        if idx == 2:
            ax.set_xlabel("Số vòng học (Epoch)")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.03), ncol=3, fontsize=9.0)
    fig.suptitle("Quá trình học của CNN-B: Tự lưu điểm tốt nhất trước khi máy 'học vẹt'", fontsize=12.0, fontweight="bold", color=TEAL_DARK, y=1.07)
    fig.savefig(OUT / "swd_08_learning_curves.png", dpi=200, facecolor="white", bbox_inches="tight")
    plt.close(fig)


def plot_09_sensor_comparison():
    """SWD-compliant sensor comparison: Gray + Teal (best F1) & Coral (fewest Sit-Stand errors), direct labels."""
    df = pd.read_csv(ROOT / "practical_results/sensor_study_v1/validation_summary.csv")
    order = ["gyro", "total_acc", "total_acc_gyro", "body_acc_gyro", "all_9"]
    labels = ["Chỉ con quay\n(3 dòng)", "Chỉ gia tốc tổng\n(3 dòng)", "Gia tốc tổng\n+ Con quay (6)", "Gia tốc cơ thể\n+ Con quay (6)", "Đủ 9 dòng\ntín hiệu"]
    sub = df.set_index("group").loc[order]
    f1_m = sub["macro_f1_mean"].to_numpy()
    f1_s = sub["macro_f1_std"].to_numpy()
    ss_m = sub["sit_stand_errors_mean"].to_numpy()

    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.4), layout="constrained")
    x = np.arange(len(order))

    c_f1 = [TEAL if g == "all_9" else GRAY_LIGHT for g in order]
    axes[0].bar(x, f1_m, yerr=f1_s, capsize=3, color=c_f1, width=0.58, ecolor=GRAY_TEXT)
    for i, (v, sd, g) in enumerate(zip(f1_m, f1_s, order)):
        axes[0].text(i, v + sd + 0.02, f"{v:.3f}", ha="center", va="bottom", fontsize=9.5,
                     fontweight="bold" if g == "all_9" else "normal", color=TEAL_DARK if g == "all_9" else GRAY_TEXT)
    axes[0].set(xticks=x, xticklabels=labels, ylim=(0, 1.12), ylabel="Điểm cân bằng 6 việc (Macro-F1)")
    axes[0].set_title("(A) Đủ 9 dòng đạt điểm cân bằng cao nhất (0,954)", loc="left", fontsize=10.8, fontweight="bold", color=TEAL_DARK)

    c_ss = [CORAL if g == "body_acc_gyro" else GRAY_LIGHT for g in order]
    axes[1].bar(x, ss_m, color=c_ss, width=0.58)
    for i, (v, g) in enumerate(zip(ss_m, order)):
        axes[1].text(i, v + 1.3, f"{v:.1f}", ha="center", va="bottom", fontsize=9.5,
                     fontweight="bold" if g == "body_acc_gyro" else "normal", color=CORAL if g == "body_acc_gyro" else GRAY_TEXT)
    axes[1].set(xticks=x, xticklabels=labels, ylim=(0, 64), ylabel="Số lần nhầm Ngồi ↔ Đứng (TB)")
    axes[1].set_title("(B) Ít lỗi Ngồi–Đứng nhất (35,3) nhưng lại nhầm sang Nằm", loc="left", fontsize=10.8, fontweight="bold", color=CORAL)

    fig.savefig(OUT / "swd_09_sensor_comparison.png", dpi=200, facecolor="white")
    plt.close(fig)


def main():
    plot_01_class_distribution()
    plot_02_model_comparison()
    plot_03_confusion_cnn_b()
    plot_04_subject_accuracy()
    plot_05_confidence_calibration()
    plot_06_cnn_vs_handcrafted()
    plot_07_dynamic_vs_static_dumbbell()
    plot_08_learning_curves()
    plot_09_sensor_comparison()
    print(f"Generated 9 SWD-compliant Vietnamese figures in {OUT}")


if __name__ == "__main__":
    main()
