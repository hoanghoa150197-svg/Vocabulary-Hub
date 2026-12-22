# Focused Workspace V0.12

Nâng cấp UI từ bản người dùng tải `Vocabulary-Hub-main.zip` (V0.11.1), không thay đổi Schema 4, APP_ID, auth, CAS, SQL, API và các adapter.

- Logo 3D VH + sách từ ảnh đã tạo, cắt sát biểu tượng và resize 192/512 px; dùng ở sidebar, đăng nhập, favicon, PWA và topbar mobile.
- Toolbar chính: tìm kiếm, cột, A–Z, giao diện, Nhập/Xuất, menu •••, thêm. Thanh hành động hàng loạt hiện khi chọn dữ liệu: sao chép, tổ chức, SRS, xóa. Học hôm nay/Quá hạn ưu tiên Đã nhớ/Chưa nhớ. Hủy SRS V0.11.1 giữ nguyên.
- Menu giao diện: 4 màu, 3 cỡ chữ, 3 mật độ, sáng/tối (topbar), danh sách/bảng trên mobile, hai dòng/đầy đủ. Lưu tùy chọn cùng prefs cục bộ theo tài khoản. Giữ sticky table, 11 cấu hình, phân trang, sidebar chủ đề/bài học. Menu native details, đóng khi click ngoài/Escape.
- Mobile: thanh điều hướng dưới, dạng danh sách gọn (các trường chính), bảng đầy đủ trong tùy chọn. Toàn bộ trường vẫn truy cập qua chi tiết hoặc bảng. Không thêm nghiệp vụ.
- CSS dùng biến màu, font hệ thống, icon SVG inline tự chứa; không thêm dependency. Sidebar và nút giảm độ nổi bật, email không hiển thị thường trực. Hộp thoại dùng style đồng bộ; logic các hộp thoại giữ nguyên.
- Mặc định Muted Blue #315FCC, nền #F5F6F8, chữ #202B3C. Không thêm link chia sẻ chủ đề/Học hôm nay/Sắp học; đây là đề xuất chưa triển khai, cần đặc tả API riêng. Không tích hợp thư viện UI mã nguồn mở trực tiếp.

## Kiểm thử
16 bộ hồi quy local/mocked (11 Python + 5 Node), thêm `tests/redesign.py` = 17 bộ đạt. Các test cũ chỉ đổi cách tìm nút trong menu, giữ assertion nghiệp vụ. Smoke + redesign chạy lại sau chỉnh topbar mobile. Chưa kiểm tra deployment V0.12 trên Supabase thật, cài PWA/iOS/IME thiết bị thật; kiểm thử storage mô phỏng. Không xác nhận toàn bộ 132 task DONE.
