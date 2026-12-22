# Decisions
V0.1: static HTML/CSS/JS prototype without external dependencies, to allow direct preview. Production stack remains open; previously proposed React/TS/Vite not implemented. No live database changes. No direct reuse of third-party UI code or execution of local UI skills. All app compatibility contracts remain provisional until verified.

## V0.2
Dùng localStorage tạm để thử nghiệp vụ trước backend; không coi là hoàn thành Supabase. Xóa chủ đề chuyển item về chưa phân loại, con lên cấp 1; khôi phục không tự hoàn tác chuyển. Test browser dùng mock storage do môi trường chặn điều hướng. Giữ HTML/CSS/JS thuần của V0.1.

## V0.3
Giữ khóa lưu trữ V0.2 và nâng schema 2. Văn bản cũ giữ nguyên, loại nội dung chưa phân loại; không đoán nghĩa/loại từ. Collocations/examples lưu thành mảng bản ghi độc lập tham chiếu ID từ; bảng hiển thị tổng hợp.

## V0.4
- Giữ HTML/CSS/JS thuần và storage key hiện có. Schema 3 thêm metadata, không đoán phân loại dữ liệu cũ.
- SRT lưu thời gian theo ms, không tự dịch, không tự xóa câu lặp; xem trước bắt buộc, nhập bổ sung.
- Ngữ cảnh từ Shadowing có thể tham chiếu một câu cùng kho hoặc giữ văn bản độc lập. Các liên kết bài học cũ giữ nguyên. Giới hạn SRT là quyết định triển khai tạm thời.

## V0.5
- Lịch minh họa cũ chỉ lưu lưu trữ legacy; không tự kích hoạt tiến độ.
- UTC+7 cố định trong phiên bản local. Lịch tháng đếm mốc dự kiến, bảng động đếm từ có mốc tiếp theo.
- Chỉ xác nhận mốc đến hạn; mỗi thao tác xử lý một mốc mỗi từ. Chỉnh mặc định chỉ ảnh hưởng chu kỳ mới. Hủy giữ lịch sử.
- Đồng bộ đa thiết bị và bảo đảm giao dịch backend hoãn đến V0.7/V0.9.

## V0.6
Dependency-free limited XLSX parser/writer using browser DecompressionStream for ordinary workbooks; no formulas executed. Max 10 MB file, 30 MB unpacked, 10,000 rows, 200 columns. No guessed dates/SRS, unknown mapping ignored. Backup export before restore feature (V0.7); local snapshot before import. All task statuses stay open until complete acceptance.

## V0.7 – Shared Supabase
Dựa vào quy trình Kết nối Supabase trước đây và mã nguồn hiện có: tất cả 6 ứng dụng dùng cùng Project URL; Sentence Studio có schema-check, schema-new-only và CAS. Tái sử dụng cơ chế này; không thay đổi schema đang hoạt động. APP_ID và auth storage riêng. Snapshot Schema 4 là phương án triển khai trước, khác thiết kế chuẩn hóa 23 bảng V1.5; cần đánh giá lại tại V0.8, đặc biệt quyền công khai theo bài. Chưa kiểm tra Supabase thực tế. Nhập phục hồi là additive, không replace; giữ riêng bản ghi câu/SRT và không nhập SRS đè lên từ đã tồn tại. Xung đột Cloud/Local giữ hai bản, chỉ thay bản toàn phần khi xác nhận. Không tự ghi dữ liệu V0.6 chưa gắn tài khoản lên Cloud.

## V0.8
Dùng bảng share riêng chỉ service_role truy cập, Edge Function xác minh owner JWT và token 256-bit; snapshot vẫn dùng chung V0.7. Version dùng SHA-256 thay số tăng dần; CORS mở, chưa rate limit riêng; token lưu server-only để sao chép lại. Chưa chạy SQL thật.

# V0.9 – Sync, Offline & PWA
- Giữ APP_ID, auth storage key, Schema 4, CAS RPC, các Adapter và SQL V0.8. Không đổi sáu app.
- LocalStorage vẫn là nguồn lưu cục bộ chính. IndexedDB `vh-offline-v1` là bản sao phụ theo project/user, ghi tuần tự; không tự khôi phục/ghi đè từ bản sao. Chưa có UI khôi phục IndexedDB.
- Khi mất mạng trong phiên đã xác thực đang mở, tiếp tục CRUD/SRS local, đồng bộ snapshot khi online, focus hoặc mỗi 60 giây khi tab hiển thị; retry lỗi với backoff tối đa 60 giây. CAS chặn ghi đè revision khác; không gộp theo trường, không có background sync. Tab khác thay đổi: yêu cầu tải lại trước khi ghi; chưa chứng minh tính nguyên tử đa tab.
- PWA manifest, 192/512 icons, service worker cache danh sách tài nguyên tĩnh cùng origin; không cache API, auth, nội dung link. Cache shell không bảo đảm đăng nhập offline: mở lại khi mất mạng vẫn khóa giao diện. SDK CDN cần mạng. Không có thông báo OS.
- HTTPS hoặc localhost để cài. Trên Chrome/Edge dùng menu Cài đặt ứng dụng nếu được hỗ trợ; iOS Safari dùng Thêm vào MH chính. Khi cập nhật, đóng toàn bộ tab/app cũ rồi mở lại để SW mới activate. Không xóa site data nếu chưa xuất JSON. IndexedDB và LocalStorage không mã hóa; chỉ sử dụng thiết bị tin cậy.
- Kiểm thử: 12 bộ local/mocked PASS (6 hồi quy UI, auth_mock, transfer, share, share_api, share_ui, offline_mock); node --check các JS PASS. tests/offline.py bị ERR_BLOCKED_BY_ADMINISTRATOR khi mở localhost, chưa kiểm chứng real IndexedDB, SW, install, offline reload. Chưa kết nối Supabase thật hoặc thử hai thiết bị. T107–T112 IN_PROGRESS, không DONE.
- Tiếp theo: V0.10 QA, xử lý các chức năng còn thiếu và kiểm thử thực tế, sau đó Connector Core và 6 app. Không coi là production-ready.

## V0.10
- Giữ Schema 4, CAS snapshot, APP_ID và Auth; chưa chuyển sang 23 bảng. Giữ HTML/CSS/JS.
- Copy/merge/split tạo bài mới bằng tham chiếu ID, giữ bài gốc; gộp chỉ khi cùng kho, cùng loại bài và URL video; bỏ ID trùng khi gộp. Không nhân bản SRS. Cross-copy tạo ID độc lập cùng ngôn ngữ, chỉ copy trường tương thích, bỏ qua cùng từ + nghĩa; không dịch, không copy tiến độ hoặc dữ liệu riêng. Hạn chế này là phạm vi triển khai an toàn bước đầu.
- Phiên âm: tận dụng dictionary Sentence Studio; CDN Pinyin chưa kiểm thử; Hán Việt chỉ đối chiếu TSV tự cung cấp, chưa có dictionary chuẩn. Chỉ lưu mục người dùng xác nhận và còn trống, tối đa 200 hàng.
- Undo import bảng chỉ được phép khi snapshot hiện tại đúng snapshot ngay sau lần nhập. IndexedDB export chỉ tải JSON không tự ghi đè. Dữ liệu bản sao không mã hóa; không chia sẻ công khai.
- API trả 400 cho JSON/action sai. Không đổi SQL. Nếu function V0.8 đã deploy, deploy lại code V0.10 sau khi kiểm thử staging.
- V0.10 là ứng viên kiểm thử, chưa gọi là V1.0. T113–T122 và kiểm thử backend thật còn mở.

## V0.11
- Phân trang 100 hàng cố định, chọn tất cả vẫn là toàn bộ kết quả lọc; chưa virtualization.
- API giới hạn 4096 byte khi streaming (thay vì kiểm tra độ dài chuỗi sau khi đọc). Không thay đổi contract/SQL.
- Nghiệm thu thực tế bằng checklist; không tự deploy hay sửa database.

## V0.12 — Focused Workspace
Xem docs/design/FOCUSED_WORKSPACE_V012.md. 17 bộ local/mocked đạt; UAT V0.12 và connector sáu app chưa nghiệm thu. Không thay đổi backend hoặc schema.

## V0.13.1
Chọn Soft Slate mặc định; giữ màu sáng cũ và tùy chọn màu nhấn đã lưu. Bảng màu sáng là tùy chọn thiết bị theo tài khoản, không sync Cloud. Giữ nguyên V0.13 Data Ownership & Deletion.
