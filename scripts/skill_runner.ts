import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
