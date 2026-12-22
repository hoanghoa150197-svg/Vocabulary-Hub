## V0.14
Cây chủ đề, tìm thư mục/bài học, lưu trạng thái thu gọn, import allow, underline trùng EN/CN, cache vh-shell-v014. Giữ schema/backend.

# V0.1
Initial executable UI prototype, sample data, configurable table schemas, navigation, detail, search, theme and density; planning and test notes. No real CRUD, auth, SRS or integrations.

## V0.2
Local store, tạo/sửa/xóa mềm item, chỉnh sửa ô, chủ đề hai cấp, tạo/sửa/xóa mềm bài, thêm/loại mục, đổi thứ tự bài, khôi phục. SRS vẫn mẫu. Không sửa sáu app.

## V0.3
Structured vocabulary, collocations, examples, stable IDs, ordering and local migration.

## V0.4
Specialized sentence metadata and passage settings; Shadowing video URL, SRT preview and append, timing metadata and optional context relation; memory mode schemas; schema 3 migration; regression tests. No changes to six learning apps.

## V0.5
Local SRS engine, six milestones, active cycle protection, due review confirmation, history, derived topics, calendar, custom defaults, schema 4 migration. No changes to learning apps.

## V0.6
Search, duplicate warnings and scan, additive CSV/TSV/XLSX preview import, configurable export, scoped JSON and full backup. No schema change. No changes to learning apps.

## V0.7
- Auth gate bắt buộc đăng nhập; kế thừa project/SDK/CAS từ Sentence Studio; session riêng, cache theo tài khoản.
- Xuất/nhập JSON chọn nhiều bài, kiểm tra cấu trúc/quan hệ, bổ sung và ánh xạ ID, giữ SRS hiện có, hoàn tác khi chưa có chỉnh sửa mới.
- Không triển khai migration 23 bảng; tạm sử dụng snapshot tương thích hệ sinh thái. Không sửa 6 ứng dụng.

## V0.8
Bổ sung chia sẻ bài học, trạng thái private/active/paused/revoked, rotate, đọc bản Cloud hiện tại, 6 projection adapters, trang public chỉ đọc, version hash. Giữ Schema 4, APP_ID, RPC CAS.

# V0.9 – Sync, Offline & PWA
- Giữ APP_ID, auth storage key, Schema 4, CAS RPC, các Adapter và SQL V0.8. Không đổi sáu app.
- LocalStorage vẫn là nguồn lưu cục bộ chính. IndexedDB `vh-offline-v1` là bản sao phụ theo project/user, ghi tuần tự; không tự khôi phục/ghi đè từ bản sao. Chưa có UI khôi phục IndexedDB.
- Khi mất mạng trong phiên đã xác thực đang mở, tiếp tục CRUD/SRS local, đồng bộ snapshot khi online, focus hoặc mỗi 60 giây khi tab hiển thị; retry lỗi với backoff tối đa 60 giây. CAS chặn ghi đè revision khác; không gộp theo trường, không có background sync. Tab khác thay đổi: yêu cầu tải lại trước khi ghi; chưa chứng minh tính nguyên tử đa tab.
- PWA manifest, 192/512 icons, service worker cache danh sách tài nguyên tĩnh cùng origin; không cache API, auth, nội dung link. Cache shell không bảo đảm đăng nhập offline: mở lại khi mất mạng vẫn khóa giao diện. SDK CDN cần mạng. Không có thông báo OS.
- HTTPS hoặc localhost để cài. Trên Chrome/Edge dùng menu Cài đặt ứng dụng nếu được hỗ trợ; iOS Safari dùng Thêm vào MH chính. Khi cập nhật, đóng toàn bộ tab/app cũ rồi mở lại để SW mới activate. Không xóa site data nếu chưa xuất JSON. IndexedDB và LocalStorage không mã hóa; chỉ sử dụng thiết bị tin cậy.
- Kiểm thử: 12 bộ local/mocked PASS (6 hồi quy UI, auth_mock, transfer, share, share_api, share_ui, offline_mock); node --check các JS PASS. tests/offline.py bị ERR_BLOCKED_BY_ADMINISTRATOR khi mở localhost, chưa kiểm chứng real IndexedDB, SW, install, offline reload. Chưa kết nối Supabase thật hoặc thử hai thiết bị. T107–T112 IN_PROGRESS, không DONE.
- Tiếp theo: V0.10 QA, xử lý các chức năng còn thiếu và kiểm thử thực tế, sau đó Connector Core và 6 app. Không coi là production-ready.

## V0.10
- Quản lý bài học: sao chép, gộp, tách theo mục chọn; giữ nguồn.
- Sao chép giữa kho cùng ngôn ngữ, ID mới, không mang SRS.
- Xem trước tạo IPA/Pinyin và đối chiếu Hán Việt tự cung cấp; chỉ lưu trường trống được chọn.
- Chỉnh sửa ô: chống nội dung trống/cảnh báo từ trùng; hủy chỉnh sửa khi blur giữa IME composition.
- Undo nhập bảng có snapshot guard; xuất bản sao IndexedDB.
- Sửa thông tin trạng thái tài khoản, phiên bản UI, API malformed request; cache shell V0.10.
- QA audit, báo cáo test và release gates. Chưa phát hành chính thức.

## V0.11
- Pagination 100 hàng, STT liên tục, reset trang khi lọc/chuyển kho.
- Bounded API request body, Unicode/stream tests.
- Cache shell v011, SQL preflight read-only, release acceptance and rollback instructions.

## V0.12 — Focused Workspace
Xem docs/design/FOCUSED_WORKSPACE_V012.md. 17 bộ local/mocked đạt; UAT V0.12 và connector sáu app chưa nghiệm thu. Không thay đổi backend hoặc schema.

## V0.13.1 — Soft Light Themes
- Tích hợp bản vá V0.13 vào gói đầy đủ.
- Sáu bảng màu nền sáng, màu sáng cũ, màu nhấn tự động hoặc chọn riêng.
- Soft Slate mặc định; giữ Dark, logo và dữ liệu cũ.
- Kiểm tra tương phản 35 tổ hợp và đổi cache PWA.
