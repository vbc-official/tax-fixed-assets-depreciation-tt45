#!/usr/bin/env python3
"""Python runner and input validator for tax-fixed-assets-depreciation-tt45."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "048",
  "slug": "tax-fixed-assets-depreciation-tt45",
  "title": "Quản lý Tài sản cố định và kiểm soát khung khấu hao hợp lệ thuế",
  "description": "Quản lý vòng đời Tài sản cố định (TSCĐ) hữu hình và vô hình theo Thông tư 45/2013/TT-BTC, phân biệt TSCĐ và Công cụ dụng cụ (CCDC), kiểm soát khung thời gian khấu hao hợp lệ thuế TNDN và xử lý thanh lý, nhượng bán.",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Hồ sơ hình thành TSCĐ",
      "detail": "Hóa đơn GTGT, hợp đồng mua bán, biên bản bàn giao nghiệm thu, chứng từ thanh toán >= 5 triệu không dùng tiền mặt, lệ phí trước bạ (nếu có)."
    },
    {
      "field": "Bảng tính khấu hao kỳ trước",
      "detail": "Nguyên giá, giá trị hao mòn lũy kế, giá trị còn lại và thời gian khấu hao còn lại của từng mã tài sản."
    },
    {
      "field": "Thông báo phương pháp khấu hao",
      "detail": "Văn bản đăng ký phương pháp trích khấu hao đã gửi cơ quan thuế."
    },
    {
      "field": "Biên bản kiểm kê & thanh lý",
      "detail": "Hồ sơ đánh giá hiện trạng TSCĐ đang sử dụng, tạm ngừng hoạt động hoặc thanh lý trong kỳ."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thẩm định 3 tiêu chuẩn ghi nhận TSCĐ vs CCDC",
      "actions": [
        "Kiểm tra đủ 3 điều kiện: (1) Chắc chắn thu được lợi ích kinh tế trong tương lai; (2) Thời gian sử dụng trên 1 năm; (3) Nguyên giá được xác định tin cậy và >= 30.000.000 đồng.",
        "Nếu nguyên giá < 30 triệu đồng (dù dùng trên 1 năm) -> hạch toán vào Công cụ dụng cụ (TK 153 / TK 242) và phân bổ tối đa không quá 3 năm."
      ]
    },
    {
      "stepTitle": "Xác định Nguyên giá TSCĐ và kiểm tra trần ô tô 1,6 tỷ",
      "actions": [
        "Nguyên giá = Giá mua thực tế (chưa VAT nếu khấu trừ) + Thuế không hoàn lại (trước bạ, NK) + Chi phí vận chuyển, lắp đặt, chạy thử.",
        "Với ô tô chở người <= 9 chỗ (không kinh doanh vận tải, du lịch, khách sạn): theo dõi riêng phần nguyên giá vượt 1,6 tỷ đồng để loại khấu hao tương ứng khỏi chi phí được trừ TNDN."
      ]
    },
    {
      "stepTitle": "Chọn thời gian trích khấu hao trong khung Phụ lục I TT 45",
      "actions": [
        "Đối chiếu nhóm tài sản với khung thời gian tối thiểu - tối đa tại Phụ lục I Thông tư 45/2013/TT-BTC.",
        "Trích khấu hao theo ngày (hoặc tròn tháng theo quy định nội bộ) bắt đầu từ ngày TSCĐ tăng đưa vào sử dụng; lưu ý không trích khấu hao nếu TSCĐ đã khấu hao hết giá trị hoặc không phục vụ SXKD."
      ]
    },
    {
      "stepTitle": "Hạch toán trích khấu hao và đối chiếu TK 211/213/214",
      "actions": [
        "Phân bổ chi phí khấu hao đúng bộ phận sử dụng (TK 154/627 cho sản xuất, TK 641/6421 cho bán hàng, TK 642/6422 cho quản lý).",
        "Đối chiếu tổng hao mòn phát sinh trên Bảng tính khấu hao khớp 100% với số phát sinh Có TK 214 trên Bảng cân đối tài khoản."
      ]
    },
    {
      "stepTitle": "Xử lý thanh lý, nhượng bán TSCĐ và xuất hóa đơn",
      "actions": [
        "Khi thanh lý/nhượng bán: Bắt buộc lập Hội đồng thanh lý, Biên bản thanh lý và xuất HĐĐT theo giá bán thực tế.",
        "Ghi giảm nguyên giá (Có TK 211), giảm hao mòn lũy kế (Nợ TK 214), đưa giá trị còn lại vào TK 811 và doanh thu thanh lý vào TK 711."
      ]
    }
  ],
  "rules": [
    "Tiêu chuẩn nguyên giá TSCĐ: >= 30.000.000 đồng và thời gian sử dụng > 1 năm.",
    "Mức trích khấu hao trung bình hàng năm (Đường thẳng) = Nguyên giá TSCĐ / Thời gian trích khấu hao (năm).",
    "Phần khấu hao không được trừ (ô tô <= 9 chỗ) = (Nguyên giá - 1.600.000.000) / Thời gian trích khấu hao."
  ],
  "pitfalls": [
    "Đưa tài sản mua về có giá trị < 30 triệu đồng vào TSCĐ hoặc phân bổ CCDC kéo dài > 36 tháng (sai quy định TNDN tối đa 3 năm).",
    "Không tách riêng phần khấu hao vượt 1,6 tỷ của xe ô tô <= 9 chỗ để loại trừ ở Chỉ tiêu B4 khi quyết toán thuế TNDN.",
    "Thanh lý TSCĐ đã khấu hao hết hoặc bán phế liệu tài sản nhưng quên xuất HĐĐT và quên ghi giảm trên sổ TSCĐ."
  ],
  "checklist": [
    "Thẻ TSCĐ và Sổ theo dõi TSCĐ chi tiết từng mã tài sản.",
    "Bảng tính phân bổ khấu hao hàng tháng/năm khớp 100% với TK 211, 213, 214.",
    "Bảng theo dõi phần khấu hao không được trừ (xe <= 9 chỗ > 1,6 tỷ, tài sản tạm ngừng).",
    "Hồ sơ thanh lý/nhượng bán TSCĐ (Quyết định, Biên bản, HĐĐT, bút toán 711/811)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
