"""Generate a crisp 200-DPI Research Story Map diagram for the 20-minute presentation."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".cache/matplotlib"))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = ROOT / "results_academic_v2/figures/fig0_research_story_map.png"


def draw_box(ax, x, y, w, h, title, bullets, header_color, body_color="#FFFFFF", border_color=None):
    border_color = border_color or header_color
    # Main card
    card = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.03",
                          facecolor=body_color, edgecolor=border_color, linewidth=1.8, zorder=2)
    ax.add_patch(card)
    # Header strip
    hh = 0.56
    hdr = FancyBboxPatch((x, y + h - hh), w, hh, boxstyle="round,pad=0.02,rounding_size=0.04",
                         facecolor=header_color, edgecolor=header_color, linewidth=1.0, zorder=3)
    ax.add_patch(hdr)
    ax.text(x + w / 2, y + h - hh / 2, title, ha="center", va="center",
            color="white", fontsize=11.0, fontweight="bold", linespacing=1.25, zorder=4)
    # Body bullets
    body_text = "\n".join(bullets)
    ax.text(x + 0.08, y + h - hh - 0.14, body_text, ha="left", va="top",
            color="#1E293B", fontsize=10.2, linespacing=1.55, zorder=4)


def main():
    fig, ax = plt.subplots(figsize=(13.2, 4.8), dpi=200)
    ax.set_xlim(0, 10.6)
    ax.set_ylim(0, 3.6)
    ax.axis("off")
    fig.patch.set_facecolor("#F8FAFC")

    boxes = [
        (0.15, 0.45, 2.30, 2.55, "1. Kiểm soát dữ liệu\n(Zero Leakage)", [
            "• UCI HAR: 30 người, 6 lớp",
            "• 9 kênh thô (128 × 9, 50Hz)",
            "• Chia tách người tuyệt đối:",
            "   17 Fit-train | 4 Val | 9 Test",
            "• Z-score chỉ fit trên Fit-train",
        ], "#1B365D"),
        (2.80, 0.45, 2.30, 2.55, "2. Protocol 1.0 (E1–E2)\nKhóa SHA-256 trước Test", [
            "• CNN-A / B / C × 3 seeds",
            "• Chọn CNN-B theo Validation",
            "• Khóa protocol_lock.json",
            "• Chấm Test 1 đợt duy nhất:",
            "   CNN-B: 91,53% | F1 0,9161",
        ], "#2171B5"),
        (5.45, 0.45, 2.30, 2.55, "3. Phát hiện điểm mù\n(Đặt câu hỏi điều tra)", [
            "• 74–78% lỗi là Ngồi ↔ Đứng",
            "• Phân hóa mạnh theo người:",
            "   ID 10: 71,88% vs ID 24: 99,91%",
            "• Khảo sát 5 nhóm cảm biến",
            "→ Lỗi do dữ liệu hay biểu diễn?",
        ], "#B45309"),
        (8.10, 0.45, 2.35, 2.55, "4. Protocol 2.0 (E3–E5)\nGiải phẫu & Phản biện", [
            "• E5: t-SNE & ECE (0,0318)",
            "   → Chồng lấn & Subject shift",
            "• E3: 561 HCF (RF & RBF-SVM)",
            "   → SVM 95,35%, ID 10 → 90,1%",
            "• E4a: McNemar & Wilcoxon",
        ], "#C2410C"),
    ]

    for b in boxes:
        draw_box(ax, *b)

    # Arrows between boxes
    for x_start, x_end in [(2.49, 2.76), (5.14, 5.41), (7.79, 8.06)]:
        arr = FancyArrowPatch((x_start, 1.72), (x_end, 1.72),
                              arrowstyle="-|>,head_length=8,head_width=5",
                              color="#475569", linewidth=2.2, zorder=5)
        ax.add_patch(arr)

    ax.text(5.30, 3.32, "Lộ trình điều tra khoa học: Từ tái hiện có kiểm soát đến giải phẫu giới hạn của 1D CNN",
            ha="center", va="center", fontsize=13.5, fontweight="bold", color="#0F172A")
    ax.text(5.30, 0.14, "Nguyên tắc bất biến: Protocol 1.0 (results/) được giữ nguyên và xác minh SHA-256; Protocol 2.0 lưu độc lập (results_academic_v2/).",
            ha="center", va="center", fontsize=9.5, style="italic", color="#475569")

    plt.tight_layout(pad=0.2)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=200, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved {OUT}")


if __name__ == "__main__":
    main()
