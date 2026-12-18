# Quản lý Tài sản cố định và kiểm soát khung khấu hao hợp lệ thuế

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Kho độc lập:** `vbc-official/tax-fixed-assets-depreciation-tt45` | **Giấy phép:** MIT

Quản lý vòng đời Tài sản cố định (TSCĐ) hữu hình và vô hình theo Thông tư 45/2013/TT-BTC, phân biệt TSCĐ và Công cụ dụng cụ (CCDC), kiểm soát khung thời gian khấu hao hợp lệ thuế TNDN và xử lý thanh lý, nhượng bán.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quản lý Tài sản cố định và kiểm soát khung khấu hao hợp lệ thuế** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Ghi tăng TSCĐ mới mua sắm, đầu tư xây dựng cơ bản hoàn thành hoặc tài sản thuê tài chính.
- Kiểm tra khung thời gian khấu hao đăng ký với cơ quan thuế để tránh bị xuất toán phần khấu hao vượt mức tại Chỉ tiêu B4.
- Thực hiện thanh lý, nhượng bán TSCĐ hoặc kiểm kê định kỳ cuối năm.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `tax-fixed-assets-depreciation-tt45` để thực hiện: Quản lý Tài sản cố định và kiểm soát khung khấu hao hợp lệ thuế."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quản lý Tài sản cố định và kiểm soát khung khấu hao hợp lệ thuế."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quản lý Tài sản cố định và kiểm soát khung khấu hao hợp lệ thuế."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Thông tư 45/2013/TT-BTC (cùng các thông tư sửa đổi, bổ sung) về chế độ quản lý, sử dụng và trích khấu hao tài sản cố định.
- Luật Thuế TNDN 67/2025/QH15 và Nghị định 320/2025/NĐ-CP quy định điều kiện chi phí khấu hao được trừ và giới hạn nguyên giá ô tô <= 9 chỗ (1,6 tỷ đồng).
- Chuẩn mực kế toán Việt Nam VAS 03 (TSCĐ hữu hình) và VAS 04 (TSCĐ vô hình).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Hồ sơ hình thành TSCĐ** | Hóa đơn GTGT, hợp đồng mua bán, biên bản bàn giao nghiệm thu, chứng từ thanh toán >= 5 triệu không dùng tiền mặt, lệ phí trước bạ (nếu có). |
| **Bảng tính khấu hao kỳ trước** | Nguyên giá, giá trị hao mòn lũy kế, giá trị còn lại và thời gian khấu hao còn lại của từng mã tài sản. |
| **Thông báo phương pháp khấu hao** | Văn bản đăng ký phương pháp trích khấu hao đã gửi cơ quan thuế. |
| **Biên bản kiểm kê & thanh lý** | Hồ sơ đánh giá hiện trạng TSCĐ đang sử dụng, tạm ngừng hoạt động hoặc thanh lý trong kỳ. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Hồ sơ hình thành TSCĐ": "<Hóa đơn GTGT, hợp đồng mua bán, biên bản bàn gia>",
  "Bảng tính khấu hao kỳ trước": "<Nguyên giá, giá trị hao mòn lũy kế, giá trị còn >",
  "Thông báo phương pháp khấu hao": "<Văn bản đăng ký phương pháp trích khấu hao đã gử>",
  "Biên bản kiểm kê & thanh lý": "<Hồ sơ đánh giá hiện trạng TSCĐ đang sử dụng, tạm>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thẩm định 3 tiêu chuẩn ghi nhận TSCĐ vs CCDC
  - Kiểm tra đủ 3 điều kiện: (1) Chắc chắn thu được lợi ích kinh tế trong tương lai; (2) Thời gian sử dụng trên 1 năm; (3) Nguyên giá được xác định tin cậy và >= 30.000.000 đồng.
  - Nếu nguyên giá < 30 triệu đồng (dù dùng trên 1 năm) -> hạch toán vào Công cụ dụng cụ (TK 153 / TK 242) và phân bổ tối đa không quá 3 năm.

### Bước 2: Xác định Nguyên giá TSCĐ và kiểm tra trần ô tô 1,6 tỷ
  - Nguyên giá = Giá mua thực tế (chưa VAT nếu khấu trừ) + Thuế không hoàn lại (trước bạ, NK) + Chi phí vận chuyển, lắp đặt, chạy thử.
  - Với ô tô chở người <= 9 chỗ (không kinh doanh vận tải, du lịch, khách sạn): theo dõi riêng phần nguyên giá vượt 1,6 tỷ đồng để loại khấu hao tương ứng khỏi chi phí được trừ TNDN.

### Bước 3: Chọn thời gian trích khấu hao trong khung Phụ lục I TT 45
  - Đối chiếu nhóm tài sản với khung thời gian tối thiểu - tối đa tại Phụ lục I Thông tư 45/2013/TT-BTC.
  - Trích khấu hao theo ngày (hoặc tròn tháng theo quy định nội bộ) bắt đầu từ ngày TSCĐ tăng đưa vào sử dụng; lưu ý không trích khấu hao nếu TSCĐ đã khấu hao hết giá trị hoặc không phục vụ SXKD.

### Bước 4: Hạch toán trích khấu hao và đối chiếu TK 211/213/214
  - Phân bổ chi phí khấu hao đúng bộ phận sử dụng (TK 154/627 cho sản xuất, TK 641/6421 cho bán hàng, TK 642/6422 cho quản lý).
  - Đối chiếu tổng hao mòn phát sinh trên Bảng tính khấu hao khớp 100% với số phát sinh Có TK 214 trên Bảng cân đối tài khoản.

### Bước 5: Xử lý thanh lý, nhượng bán TSCĐ và xuất hóa đơn
  - Khi thanh lý/nhượng bán: Bắt buộc lập Hội đồng thanh lý, Biên bản thanh lý và xuất HĐĐT theo giá bán thực tế.
  - Ghi giảm nguyên giá (Có TK 211), giảm hao mòn lũy kế (Nợ TK 214), đưa giá trị còn lại vào TK 811 và doanh thu thanh lý vào TK 711.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tiêu chuẩn nguyên giá TSCĐ: >= 30.000.000 đồng và thời gian sử dụng > 1 năm.
- Mức trích khấu hao trung bình hàng năm (Đường thẳng) = Nguyên giá TSCĐ / Thời gian trích khấu hao (năm).
- Phần khấu hao không được trừ (ô tô <= 9 chỗ) = (Nguyên giá - 1.600.000.000) / Thời gian trích khấu hao.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Đưa tài sản mua về có giá trị < 30 triệu đồng vào TSCĐ hoặc phân bổ CCDC kéo dài > 36 tháng (sai quy định TNDN tối đa 3 năm).
- [!] Không tách riêng phần khấu hao vượt 1,6 tỷ của xe ô tô <= 9 chỗ để loại trừ ở Chỉ tiêu B4 khi quyết toán thuế TNDN.
- [!] Thanh lý TSCĐ đã khấu hao hết hoặc bán phế liệu tài sản nhưng quên xuất HĐĐT và quên ghi giảm trên sổ TSCĐ.

### Checklist đầu ra bắt buộc
- [ ] Thẻ TSCĐ và Sổ theo dõi TSCĐ chi tiết từng mã tài sản.
- [ ] Bảng tính phân bổ khấu hao hàng tháng/năm khớp 100% với TK 211, 213, 214.
- [ ] Bảng theo dõi phần khấu hao không được trừ (xe <= 9 chỗ > 1,6 tỷ, tài sản tạm ngừng).
- [ ] Hồ sơ thanh lý/nhượng bán TSCĐ (Quyết định, Biên bản, HĐĐT, bút toán 711/811).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/tax-fixed-assets-depreciation-tt45.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\tax-fixed-assets-depreciation-tt45` (Windows) hoặc `~/.gemini/config/plugins/tax-fixed-assets-depreciation-tt45` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/tax-fixed-assets-depreciation-tt45/` vào `.agents/skills/tax-fixed-assets-depreciation-tt45` hoặc `.claude/skills/tax-fixed-assets-depreciation-tt45`.

### Cấu trúc tệp trong Repository
```text
tax-fixed-assets-depreciation-tt45/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/tax-fixed-assets-depreciation-tt45/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
