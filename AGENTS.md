# V0.9 – Sync, Offline & PWA
- Giữ APP_ID, auth storage key, Schema 4, CAS RPC, các Adapter và SQL V0.8. Không đổi sáu app.
- LocalStorage vẫn là nguồn lưu cục bộ chính. IndexedDB `vh-offline-v1` là bản sao phụ theo project/user, ghi tuần tự; không tự khôi phục/ghi đè từ bản sao. Chưa có UI khôi phục IndexedDB.
- Khi mất mạng trong phiên đã xác thực đang mở, tiếp tục CRUD/SRS local, đồng bộ snapshot khi online, focus hoặc mỗi 60 giây khi tab hiển thị; retry lỗi với backoff tối đa 60 giây. CAS chặn ghi đè revision khác; không gộp theo trường, không có background sync. Tab khác thay đổi: yêu cầu tải lại trước khi ghi; chưa chứng minh tính nguyên tử đa tab.
- PWA manifest, 192/512 icons, service worker cache danh sách tài nguyên tĩnh cùng origin; không cache API, auth, nội dung link. Cache shell không bảo đảm đăng nhập offline: mở lại khi mất mạng vẫn khóa giao diện. SDK CDN cần mạng. Không có thông báo OS.
- HTTPS hoặc localhost để cài. Trên Chrome/Edge dùng menu Cài đặt ứng dụng nếu được hỗ trợ; iOS Safari dùng Thêm vào MH chính. Khi cập nhật, đóng toàn bộ tab/app cũ rồi mở lại để SW mới activate. Không xóa site data nếu chưa xuất JSON. IndexedDB và LocalStorage không mã hóa; chỉ sử dụng thiết bị tin cậy.
- Kiểm thử: 12 bộ local/mocked PASS (6 hồi quy UI, auth_mock, transfer, share, share_api, share_ui, offline_mock); node --check các JS PASS. tests/offline.py bị ERR_BLOCKED_BY_ADMINISTRATOR khi mở localhost, chưa kiểm chứng real IndexedDB, SW, install, offline reload. Chưa kết nối Supabase thật hoặc thử hai thiết bị. T107–T112 IN_PROGRESS, không DONE.
- Tiếp theo: V0.10 QA, xử lý các chức năng còn thiếu và kiểm thử thực tế, sau đó Connector Core và 6 app. Không coi là production-ready.

# V0.8 – Sharing & Adapters

Xem `supabase/SHARING_SETUP.md`, `docs/technical/API_SPEC_V08.md` và `docs/planning/PROJECT_STATUS.md`. Chưa triển khai Supabase thật. Không sửa 6 app.

# Development rules
- Kế thừa các đặc tả V1.0–V1.8 trong cuộc trò chuyện. Tài liệu trong gói này là bản tóm tắt nền tảng, không thay thế toàn bộ đặc tả.
- Bốn nhóm kho, 11 cấu hình bảng; từ vựng EN 17 cột/CN 18 cột.
- Không ghi đè dữ liệu tài khoản nhận. Bài học tham chiếu ID ổn định; STT không là ID.
- SRS 1–3–5–7–12–30 tính từ ngày bắt đầu; Chưa nhớ giữ mốc; bỏ lỡ không dời lịch. Học hôm nay và Sắp học là truy vấn động.
- Public link chỉ đọc nội dung học; không trả dữ liệu riêng tư. Supabase Auth + RLS + xác thực backend, không lưu khóa quản trị ở client.
- Adapter tại Hub, connector tối thiểu tại app; bảo toàn tiến độ, chức năng cũ và lượt luyện đang diễn ra.
- Không đánh dấu DONE nếu chưa có kiểm thử. Cập nhật PROJECT_STATUS, TASK_STATUS và TEST_REPORT sau mỗi đợt.

V0.5: giữ schema 4, không tính SRS từ legacySchedule; các bảng động đọc cùng logic mốc tiếp theo. Không chuyển tiến độ giữa tài khoản hoặc sửa app học khi chưa có kế hoạch.

V0.6: mọi import phải xem trước và bổ sung, không tự ghi đè hoặc kích hoạt SRS; mapping chưa rõ phải bỏ qua hoặc do người dùng chọn. Giữ schema 4. JSON backup chứa dữ liệu riêng tư, không dùng làm public API. Không đánh dấu DONE các task chuyển tài khoản/restore chưa triển khai.

## V0.7: hệ thống tài khoản chung
Dùng project chung theo src/config.js, sessionStorage key riêng, APP_ID vocabulary_hub_v1. Không chạy SQL tạo mới khi bảng/RPC tồn tại. Không tự ghi đè Cloud hoặc dữ liệu account khác. Không công khai snapshot có SRS; V0.8 cần backend đọc bài học có allowlist. Không dùng service_role trong client. Không đánh dấu task DONE chỉ dựa trên mock.

## V0.10
Giữ nguồn bài học, không xóa bản gốc khi copy/gộp/tách; sao chép liên kho không chuyển SRS. Không suy đoán phiên âm chưa có nguồn. Kiểm thử và nghiệm thu thật trước V1.0. Xem QA_AUDIT.md.

## V0.11
Trước phát hành đọc docs/planning/RELEASE_ACCEPTANCE_V011.md; không chạy migrations trên hệ sinh thái khi chưa kiểm tra schema và duyệt. Không mark DONE khi chỉ có mock. Không sửa sáu app trước M23.

# V0.12 UI redesign
Giữ các nghiệp vụ, dữ liệu và backend V0.11.1. Xem docs/design/FOCUSED_WORKSPACE_V012.md trước khi chỉnh UI. Chỉ đánh dấu task DONE khi đủ nghiệm thu; 17 bộ local/mocked PASS không thay thế UAT thiết bị thật.
