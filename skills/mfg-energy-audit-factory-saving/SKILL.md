---
name: mfg-energy-audit-factory-saving
description: >-
  Kích hoạt khi: Chi phí tiền điện, nhiên liệu lò hơi hoặc khí nén chiếm tỷ trọng lớn trong giá thành sản xuất và tăng cao bất thường. Thực hiện kiểm toán năng lượng nội bộ, phân tích cơ cấu tiêu thụ điện - khí nén - nhiệt/hơi, xác định các điểm lãng phí năng lượng lớn (rò rỉ khí nén, chạy không tải, hệ số công suất thấp) và lập danh mục giải pháp tiết kiệm có tính toán thời gian hoàn vốn (ROI). Đầu ra: Báo cáo phân tích cơ cấu tiêu thụ năng lượng 12 tháng và biểu đồ Suất tiêu hao năng lượng (SEC).
---

# Kiểm toán năng lượng nhà máy và giải pháp tiết kiệm điện, khí nén

> **Nhóm chuyên môn:** Sản xuất, Chất lượng, ISO & An toàn | **Repository:** `vbc-official/mfg-energy-audit-factory-saving`

## 1. Khi nào kích hoạt
- Chi phí tiền điện, nhiên liệu lò hơi hoặc khí nén chiếm tỷ trọng lớn trong giá thành sản xuất và tăng cao bất thường.
- Nhà máy thuộc danh sách cơ sở sử dụng năng lượng trọng điểm cần thực hiện kiểm toán năng lượng định kỳ 3 năm/lần theo luật định.
- Cần tìm các giải pháp kỹ thuật khả thi (Quick Wins và Đầu tư nâng cấp) để giảm phát thải Carbon (Scope 1 & 2) và giảm chi phí vận hành.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Sử dụng năng lượng tiết kiệm và hiệu quả số 50/2010/QH12 và Nghị định 21/2011/NĐ-CP.
- Thông tư 25/2020/TT-BCT quy định về lập kế hoạch, báo cáo thực hiện kế hoạch sử dụng năng lượng tiết kiệm và hiệu quả; thực hiện kiểm toán năng lượng.
- Tiêu chuẩn ISO 50001:2018 (Hệ thống quản lý năng lượng) và phương pháp tính chỉ số hiệu quả năng lượng (EnPI).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Hóa đơn năng lượng 12 tháng gần nhất** | Hóa đơn tiền điện (theo 3 khung giờ: cao điểm, bình thường, thấp điểm, công suất phản kháng), lượng dầu/than/biomass/gas và nước. |
| **Dữ liệu sản lượng tương ứng 12 tháng** | Tổng sản lượng sản xuất hằng tháng để tính suất tiêu hao năng lượng trên 1 đơn vị sản phẩm (SEC). |
| **Danh mục thiết bị tiêu thụ năng lượng lớn** | Máy nén khí, chiller/điều hòa trung tâm, lò hơi, lò nung, hệ thống bơm quạt công suất lớn và chiếu sáng xưởng. |
| **Lịch vận hành và sơ đồ hệ thống** | Số ca làm việc/ngày, sơ đồ tuyến ống khí nén/hơi nước và thông số công suất lắp đặt trạm biến áp. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Thu thập dữ liệu hóa đơn 12 tháng và tính Suất tiêu hao năng lượng (SEC)
  - Tổng hợp sản lượng kWh điện theo 3 khung giờ (Cao điểm, Bình thường, Thấp điểm), tiền phạt công suất phản kháng (Cos phi) và chi phí nhiên liệu nhiệt.
  - Tính Suất tiêu hao năng lượng (SEC = Tổng năng lượng / Tổng sản lượng) theo từng tháng và vẽ biểu đồ tương quan để phát hiện tháng bất thường.

### Bước 2: Phân tích cân bằng năng lượng (Energy Balance) xác định phụ tải trọng điểm
  - Đo đạc hoặc ước tính tỷ trọng tiêu thụ của từng hệ thống: Động cơ sản xuất, Máy nén khí, Làm mát (HVAC/Chiller), Lò hơi/Gia nhiệt và Chiếu sáng.
  - Xác định 20% khu vực/hệ thống tiêu thụ 80% năng lượng (SEU - Significant Energy Uses) để tập trung kiểm toán sâu.

### Bước 3: Khảo sát hiện trường phát hiện lãng phí (Energy Walk-through Audit)
  - Hệ thống Khí nén: Kiểm tra rò rỉ tại các khớp nối/van bằng thiết bị siêu âm hoặc nước xà phòng vào giờ nghỉ trưa; kiểm tra áp suất cài đặt có bị dư thừa không.
  - Hệ thống Điện & Chiếu sáng: Kiểm tra thiết bị chạy không tải giờ nghỉ, hệ số Cos phi tại tủ tụ bù, lọc gió điều hòa bẩn, và khả năng thay đèn cũ sang LED/lắp biến tần (VFD) cho bơm quạt.

### Bước 4: Đánh giá hệ thống Nhiệt/Hơi và Lịch vận hành khung giờ cao điểm
  - Kiểm tra bảo ôn đường ống hơi/nước nóng bị rách hở, bẫy hơi (Steam Trap) bị kẹt xì và nhiệt độ khói thải lò hơi.
  - Rà soát khả năng chuyển dịch các công đoạn tiêu thụ điện lớn (nghiền, trộn, nén khí tích trữ) ra khỏi khung giờ cao điểm.

### Bước 5: Lập danh mục giải pháp tiết kiệm năng lượng kèm tính toán Payback / ROI
  - Phân nhóm giải pháp: (1) Không tốn chi phí/Chi phí thấp (sửa rò rỉ khí nén, tắt máy giờ nghỉ, hạ áp suất nén, vệ sinh tản nhiệt) và (2) Cần đầu tư (biến tần VFD, đèn LED, thu hồi nhiệt, điện mặt trời áp mái).
  - Tính chi phí đầu tư, sản lượng kWh/nhiên liệu tiết kiệm hằng năm, tiền tiết kiệm và Thời gian hoàn vốn (Simple Payback) để trình duyệt.

## 5. Công thức & Quy tắc kiểm soát
- Suất tiêu hao năng lượng (SEC - Specific Energy Consumption) = Tổng năng lượng tiêu thụ (kWh hoặc MJ) / Tổng sản lượng sản phẩm.
- Thời gian hoàn vốn đơn giản (Simple Payback - năm) = Chi phí đầu tư ban đầu / Số tiền tiết kiệm ròng mỗi năm.
- Quy tắc khí nén: Giảm áp suất cài đặt máy nén khí xuống 1 bar giúp tiết kiệm khoảng 6-8% điện năng tiêu thụ của máy nén; một lỗ rò 3mm ở 7 bar có thể gây lãng phí hàng chục triệu đồng tiền điện mỗi năm.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Cài đặt áp suất máy nén khí quá cao (ví dụ 8-9 bar) trong khi máy sản xuất chỉ cần 6 bar, hoặc dùng khí nén áp suất cao để thổi bụi vệ sinh xưởng.
- [!] Bỏ qua việc bảo trì tủ tụ bù khiến hệ số công suất Cos phi xuống dưới 0.90, phải đóng tiền phạt công suất phản kháng hằng tháng.
- [!] Đo lượng điện tiêu thụ tổng của cả nhà máy mà không lắp đồng hồ đo nhánh (Sub-metering) cho các xưởng/máy lớn nên không biết khu vực nào đang lãng phí.

### Checklist đầu ra bắt buộc
- [ ] Báo cáo phân tích cơ cấu tiêu thụ năng lượng 12 tháng và biểu đồ Suất tiêu hao năng lượng (SEC).
- [ ] Danh sách điểm rò rỉ khí nén, điểm mất nhiệt và thiết bị chạy không tải ghi nhận tại hiện trường.
- [ ] Bảng đề xuất giải pháp tiết kiệm năng lượng kèm tính toán kWh tiết kiệm, giảm phát thải CO2 và thời gian hoàn vốn (ROI).
- [ ] Kế hoạch hành động quản lý năng lượng (EnMS Action Plan) và quy định tắt thiết bị giờ nghỉ.
