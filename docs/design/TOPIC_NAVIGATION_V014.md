# V0.14 — Topic Navigation & Duplicate Management

## Phân tích và định hướng
Theo MASTER-PROMPT-UI-UX-DESIGN-OPTIMIZATION-V1.0: ưu tiên bảng học tập, thanh phụ gọn và progressive disclosure, không thay đổi chức năng ngoài phạm vi được duyệt. Danh sách chủ đề trước đây luôn mở, không tìm tên thư mục; xử lý different chỉ cho phép nghĩa/loại từ khác. Cần chế độ allow riêng và dấu trùng nhẹ tại từ gốc.

## Design system
- Kế thừa bảy bảng màu sáng, dark theme, màu nhấn và token surface/border/text/muted/blue.
- Tên chủ đề 13px desktop, 14px mobile; cha/đang chọn đậm 600; metadata 11px. Hàng 34px desktop, 44px mobile. Tìm kiếm mobile 16px. Khoảng cách 2/4/6/8/12px; thụt cấp 12–14px.
- Mũi tên mở/đóng độc lập với nút chọn; menu ⋯ vẫn truy cập được. Tìm kiếm mở tạm nhánh phù hợp, giữ trạng thái trước tìm. Nút mở hết/thu gọn có tên truy cập. Sidebar desktop cuộn riêng; mobile giới hạn chiều cao và cuộn trong panel.
- Dấu trùng nét chấm cam trầm (#8e5719 sáng, #e9b76e tối), chỉ cột word ở kho vocab EN/CN, tooltip số bản ghi trùng; không dùng màu đơn thuần. Không thêm cột; giữ bảng và danh sách mobile.

## Nghiệp vụ
- allow tạo từng mục với ID riêng, kể cả trùng trong cùng lần nhập; preview thống kê số mục trùng được tạo riêng, commit vẫn kiểm tra snapshot baseline, lưu undo và không ghi đè. skip/reuse/different giữ nguyên. Không kích hoạt SRS từ file.
- Đếm trùng toàn kho vocab cùng ngôn ngữ, bỏ deleted, chuẩn hóa NFKC/khoảng trắng/hoa thường như VHExchange.norm; không đếm số lần tham chiếu bài học. Tự tính lại mỗi lần render bảng. Tắt dấu trùng trong Giao diện hoặc Thiết lập. Preferences lưu local theo tài khoản; không đồng bộ qua Supabase.
- Cây chủ đề áp dụng tất cả kho, tìm chủ đề và bài học trong kho/ngôn ngữ hiện tại. Không đổi quan hệ dữ liệu, quyền xóa hoặc schema.

## Kiểm tra
Chromium/Playwright local với localStorage mô phỏng: tìm không dấu, kết quả con/cha, mở/đóng và tải lại, nhập trùng EN/CN, vào bài học, ID độc lập, dấu trùng theo kho và bật/tắt, mobile không tràn ngang, SRS giữ nguyên. 20 bộ local/mocked gồm hồi quy đã đạt. Chưa chạy offline.py thật, Supabase live, PWA update thật, iOS/Android thật; không coi là nghiệm thu production.
