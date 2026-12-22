# Vocabulary Hub V0.13.1 — Soft Light Themes

Kế thừa nguyên mã nguồn `Vocabulary-Hub-main(1).zip` và bản vá V0.13. Chỉ thay đổi hệ màu sáng, bộ chọn giao diện, metadata PWA và số phiên bản; không thay đổi dữ liệu, Schema 4, quy tắc sở hữu/xóa V0.13, SRS, APP_ID, Supabase, chia sẻ, các Adapter hoặc sáu ứng dụng học.

## Giao diện

- Soft Slate mặc định. Sáu bảng màu mới (Soft Slate, Warm Sand, Latte, Soft Sage, Paper Cream, Mist Blue) và lựa chọn Sáng nguyên bản.
- Màu nhấn tự động theo bảng màu hoặc bốn lựa chọn cũ: Muted Blue, Deep Teal, Graphite Slate, Soft Indigo. Giữ lựa chọn màu nhấn đã lưu từ bản trước; lựa chọn tự động là mặc định cho tài khoản chưa có thiết lập màu nhấn.
- Truy cập từ Giao diện trên thanh công cụ hoặc Thiết lập → Giao diện. Có dải màu xem trước. Khi đang ở chế độ tối, lựa chọn nền sáng được lưu nhưng không tác động lên màu tối. Các tùy chọn lưu cục bộ bằng key `:prefs` hiện có của từng tài khoản; không thêm dữ liệu vào snapshot đồng bộ Cloud.
- Biến CSS phân tách nền ứng dụng, sidebar/topbar, nền bảng/nút/dialog, tiêu đề bảng, viền, trạng thái hover/selected, chữ chính/phụ, màu nhấn và trạng thái. Native controls dùng color-scheme sáng/tối; giữ logo 3D. Màn hình đăng nhập/chia sẻ chưa xác thực dùng Soft Slate mặc định, không đọc thiết lập riêng của tài khoản chưa đăng nhập.
- Các bảng màu phối lại dựa trên mẫu đã thống nhất, tham khảo Catppuccin Latte (https://catppuccin.com/palette/), Solarized (https://github.com/altercation/solarized), Radix Sand (https://www.radix-ui.com/colors/docs/palette-composition/scales) và Primer (https://github.com/primer/primitives). Không thêm thư viện UI hoặc sao chép mã nguồn theme.
- Điều chỉnh sắc chữ, link, trạng thái khi cần để đạt tương phản. Kiểm thử 35 tổ hợp (7 nền × 5 màu nhấn), các token chữ chính/phụ, link, success/danger trên sáu nền chính và nhãn trắng trên nút chính đều >= 4.5:1. Đây là kiểm tra token, không phải chứng nhận WCAG toàn ứng dụng hay phép đo độ sáng vật lý màn hình.

## Triển khai

Sao lưu JSON, giải nén ZIP đầy đủ và upload đè đúng thư mục gốc GitHub Pages hiện có. Không chạy SQL hoặc deploy lại Edge Function. Cache PWA `vh-shell-v0131`; đóng toàn bộ tab/PWA cũ rồi mở lại. Không xóa dữ liệu trang nếu chưa sao lưu. Chưa kiểm chứng cập nhật PWA trên thiết bị thật.

## Kiểm thử

19 bộ local/mocked đạt: `soft_light.py`, `redesign.py`, `crud.py`, `srs.py`, `specialized.py`, `completion.py`, `share_ui.py`, `auth_mock.py`, `pagination.py`, `exchange.py`, `vocabulary.py`, `smoke.py`, `offline_mock.py`, `ownership.test.cjs`, `transfer.test.cjs`, `language.test.mjs`, `request_limit.test.mjs`, `share.test.mjs`, `share_api.test.mjs`. Chromium/Playwright, Node; dữ liệu và Auth/Cloud mô phỏng. Không thử tài khoản Supabase thật, iOS thật hoặc cài/cập nhật PWA thật. Không đánh dấu các task SDD chưa nghiệm thu thành DONE.
