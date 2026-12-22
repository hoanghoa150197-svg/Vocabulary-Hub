## V0.14
Đã triển khai cập nhật điều hướng thư mục và nhập/đánh dấu trùng. 20 bộ local/mocked đạt. Chưa nghiệm thu thiết bị/Supabase thật; không thay đổi trạng thái DONE các task cũ.

# V0.7 – Shared Supabase & Data Transfer
Đã có mã nguồn Auth, CAS snapshot, JSON import/export/undo và chuyển dữ liệu cũ. T005, T010–T013, T086–T089, T092–T095, T107–T108 đang triển khai/kiểm thử; chưa đánh dấu DONE vì chưa xác minh Supabase thật hoặc đủ toàn bộ tiêu chí. T006–T009: schema chuẩn hóa 23 bảng chưa triển khai, tạm dùng bảng/RPC chung; RLS thực tế chưa kiểm chứng. T090 chuyển kho chưa triển khai. Các task trước còn mở. Tiếp theo V0.8 – link chia sẻ từng bài + sáu Adapter; cần xác minh RLS, quyền truy cập, schema và nguồn dữ liệu trước khi public. Không sửa các ứng dụng học.

# V0.8
T096–T106 IN_PROGRESS: đã có UI, public viewer, SQL migration bổ sung, Edge Function và 6 Adapter; 11 bộ kiểm thử local/mocked đạt. Chưa nghiệm thu SQL/RLS thật, triển khai Edge Function, hoặc tương thích end-to-end với app. V0.9 tiếp theo: offline/PWA và củng cố đồng bộ, sau đó Connector riêng từng app.

# V0.9 – Sync, Offline & PWA
- Giữ APP_ID, auth storage key, Schema 4, CAS RPC, các Adapter và SQL V0.8. Không đổi sáu app.
- LocalStorage vẫn là nguồn lưu cục bộ chính. IndexedDB `vh-offline-v1` là bản sao phụ theo project/user, ghi tuần tự; không tự khôi phục/ghi đè từ bản sao. Chưa có UI khôi phục IndexedDB.
- Khi mất mạng trong phiên đã xác thực đang mở, tiếp tục CRUD/SRS local, đồng bộ snapshot khi online, focus hoặc mỗi 60 giây khi tab hiển thị; retry lỗi với backoff tối đa 60 giây. CAS chặn ghi đè revision khác; không gộp theo trường, không có background sync. Tab khác thay đổi: yêu cầu tải lại trước khi ghi; chưa chứng minh tính nguyên tử đa tab.
- PWA manifest, 192/512 icons, service worker cache danh sách tài nguyên tĩnh cùng origin; không cache API, auth, nội dung link. Cache shell không bảo đảm đăng nhập offline: mở lại khi mất mạng vẫn khóa giao diện. SDK CDN cần mạng. Không có thông báo OS.
- HTTPS hoặc localhost để cài. Trên Chrome/Edge dùng menu Cài đặt ứng dụng nếu được hỗ trợ; iOS Safari dùng Thêm vào MH chính. Khi cập nhật, đóng toàn bộ tab/app cũ rồi mở lại để SW mới activate. Không xóa site data nếu chưa xuất JSON. IndexedDB và LocalStorage không mã hóa; chỉ sử dụng thiết bị tin cậy.
- Kiểm thử: 12 bộ local/mocked PASS (6 hồi quy UI, auth_mock, transfer, share, share_api, share_ui, offline_mock); node --check các JS PASS. tests/offline.py bị ERR_BLOCKED_BY_ADMINISTRATOR khi mở localhost, chưa kiểm chứng real IndexedDB, SW, install, offline reload. Chưa kết nối Supabase thật hoặc thử hai thiết bị. T107–T112 IN_PROGRESS, không DONE.
- Tiếp theo: V0.10 QA, xử lý các chức năng còn thiếu và kiểm thử thực tế, sau đó Connector Core và 6 app. Không coi là production-ready.

# V0.10 – QA & Completion (partial)
Đã viết và kiểm thử các thao tác sao chép/gộp/tách bài, sao chép sang kho, kiểm tra chỉnh sửa trực tiếp, undo bảng; thêm Language Tools một phần và xuất bản sao IndexedDB (chưa kiểm thử thật). Xem QA_AUDIT.md, LANGUAGE_TOOLS_V010.md và TEST_REPORT.md. Không đánh dấu toàn bộ task DONE. Chưa triển khai thật trên Supabase/GitHub Pages; cần nghiệm thu môi trường thật, các chức năng còn thiếu, Connector Core + 6 app trước V1.0. Không sửa app học trong bản này.

# V0.11 — Release candidate
Pagination và bounded body API đã qua kiểm thử; nghiệm thu backend/PWA thật và M23 chưa thực hiện. Xem RELEASE_ACCEPTANCE_V011.md. T026, T029, T106, T123–132 chưa đủ điều kiện DONE.

## V0.12 — Focused Workspace
Xem docs/design/FOCUSED_WORKSPACE_V012.md. 17 bộ local/mocked đạt; UAT V0.12 và connector sáu app chưa nghiệm thu. Không thay đổi backend hoặc schema.

## V0.13.1 — Soft Light Themes
Ghép patch sở hữu/xóa V0.13, triển khai 6 theme sáng dịu + sáng nguyên bản; giữ nguyên backend, nghiệp vụ và schema. 19 bộ local/mocked đạt. UAT thật chưa thực hiện; không đổi trạng thái các task SDD. Xem docs/design/SOFT_LIGHT_THEMES_V0131.md.
