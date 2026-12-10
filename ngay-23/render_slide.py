"""Tạo slide lãnh đạo một trang bằng matplotlib; chỉ dùng số kế hoạch trong bài."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parent
font_manager.fontManager.addfont(r"C:\Windows\Fonts\arial.ttf")
font_manager.fontManager.addfont(r"C:\Windows\Fonts\arialbd.ttf")
plt.rcParams["font.family"] = "Arial"
plt.rcParams["pdf.fonttype"] = 42

fig, ax = plt.subplots(figsize=(16, 9))
fig.patch.set_facecolor("#F4F7FB")
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis("off")

def box(x, y, w, h, label, lines, accent="#2457A7", size=14):
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.10,rounding_size=0.16",
                          linewidth=1, edgecolor="#D8E2F0", facecolor="white")
    ax.add_patch(rect)
    ax.text(x+0.25, y+h-0.28, label.upper(), fontsize=11, fontweight="bold",
            color=accent, va="top")
    step = 0.31 if size < 13 else 0.38
    for idx, line in enumerate(lines):
        ax.text(x+0.25, y+h-0.77-idx*step, line, fontsize=size, color="#17253B", va="top")

ax.text(0.55, 8.55, "AI TUTOR  |  LỘ TRÌNH 12 THÁNG", fontsize=22,
        fontweight="bold", color="#11284B", va="top")
ax.text(15.45, 8.55, "Bản kế hoạch - 11/12/2026", fontsize=11, color="#56708C",
        ha="right", va="top")

box(0.55, 6.56, 14.90, 1.52, "1  Kết luận",
    ["Thử phản hồi sơ bộ có căn cứ cho học viên; không để AI chấm hay nộp thay.",
     "Mục tiêu: ≥95% nhận xét đúng căn cứ, 0 lỗi nghiêm trọng. Quyết định: 15/03/2027."],
    accent="#166E69", size=17)
box(0.55, 3.52, 4.62, 2.58, "2  Ba việc chính",
    ["BÂY GIỜ: rubric, bộ đề,",
     "pilot ở Mức 0.",
     "TIẾP THEO: xét Mức 2 sau",
     "cổng 1.000 ca.",
     "SAU NÀY: chỉ xét Mức 3",
     "khi có 3.000 ca độc lập."], size=12.8)
box(5.60, 3.52, 4.62, 2.58, "3  Cần gì",
    ["Giảng viên xác nhận rubric;",
     "2 TA gắn nhãn và duyệt;",
     "trace, nút dừng và quyền",
     "dùng bài được đồng ý.",
     "Mức 0: 5.500đ/lượt",
     "(ước lượng, chưa đo)."], size=12.8)
box(10.65, 3.52, 4.80, 2.58, "4  Rủi ro lớn nhất",
    ["AI bịa tiêu chí khi môn",
     "chỉ có bài mẫu.",
     "Kiểm ca thiếu rubric.",
     "Gặp ≥1 lỗi: dừng phản hồi",
     "tự động, về Mức 0."], accent="#C05633", size=12.8)
box(0.55, 0.67, 7.12, 2.39, "5  Khi nào xem lại",
    ["Ngày 30: rubric và quyền dữ liệu.  Ngày 60: 200 ca.",
     "Ngày 90: pilot và quyết định.  Rà soát khi model, giá,",
     "đối thủ hoặc quy định thay đổi."], size=13.5)
box(8.10, 0.67, 7.35, 2.39, "Nguyên tắc ra quyết định",
    ["Chưa qua cổng ≥500 ca thì giữ Mức 0.",
     "Học viên luôn tự quyết sửa hoặc nộp;",
     "giảng viên vẫn chấm bài chính thức."], accent="#166E69", size=13.5)

fig.savefig(ROOT / "slide-lanh-dao.pdf", bbox_inches="tight", pad_inches=0.02)
plt.close(fig)
