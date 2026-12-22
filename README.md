# Vocabulary Hub V0.15 — Learning Status

- Chủ đề dạng cây: mũi tên thu gọn độc lập với chọn chủ đề, mở hết / thu gọn, tìm tên chủ đề và bài học không dấu, ghi nhớ trạng thái theo tài khoản trên trình duyệt.
- Nhập bảng: thêm lựa chọn **Cho phép nhập tất cả mục trùng**; tạo bản ghi mới có ID riêng kể cả trùng trong file, không ghi đè. Ba lựa chọn cũ giữ nguyên.
- Kho từ vựng EN/CN: gạch chân chấm màu cam tại cột từ/chữ Hán nếu nhiều bản ghi cùng từ trong kho cùng ngôn ngữ. Giao diện → Đánh dấu từ trùng (mặc định bật).
- Giữ V0.13.1 Soft Light Themes, schema 4, Auth, Supabase, SRS, Adapter và quy tắc xóa. Không cần SQL mới.
- Kiểm thử: 20 bộ local/mocked đạt, chưa nghiệm thu Supabase/PWA thật. Xem `docs/design/TOPIC_NAVIGATION_V014.md` và `docs/planning/TEST_REPORT.md`.

# Vocabulary Hub V0.13.1 — Soft Light Themes

Mã nguồn đầy đủ gồm bản vá V0.13 và 6 bảng màu sáng dịu. Mặc định Soft Slate, giữ thêm Sáng nguyên bản. Giao diện → Màu nền sáng; hoặc Thiết lập → Giao diện. Màu nhấn độc lập, có tùy chọn tự động. Chế độ tối giữ nguyên. Tùy chọn cũ được giữ, màu nền mới lưu riêng trong prefs cục bộ. Login và trang chia sẻ công khai dùng Soft Slate mặc định. Không thay đổi nghiệp vụ, SQL, Auth, APP_ID hoặc Edge Function. Xem `docs/design/SOFT_LIGHT_THEMES_V0131.md`.

19 bộ kiểm thử local/mocked đạt, chưa nghiệm thu Supabase/PWA/iOS thật. Sao lưu JSON, upload đè toàn bộ mã nguồn tại địa chỉ website cũ; đóng các tab/PWA cũ và mở lại. Không xóa site data.

# Vocabulary Hub V0.13 — Data Ownership & Deletion

Bản vá trên V0.12; giữ nguyên giao diện chính, APP_ID, Schema 4 và Supabase. Chỉ thêm trường nội bộ tùy chọn `ownerLessonId` (không có cột hoặc biểu tượng mới). Nội dung tạo/nhập trực tiếp vào bài học thuộc bài đó; thêm vào bài, sao chép/gộp/tách bài bằng ID chỉ tạo tham chiếu. Phân loại lại chủ đề không đổi nơi tạo gốc của bài học. Xóa ở chủ đề hoặc toàn kho xóa bản gốc cùng mọi liên kết và SRS. Xóa trong bài chỉ xóa toàn kho nếu bài sở hữu bản gốc, nếu không chỉ bỏ liên kết. Xóa chủ đề cha xóa cả nhánh; xóa bài xóa các mục do bài sở hữu. Có xác nhận phạm vi ảnh hưởng. Không còn giao diện Thùng rác; dữ liệu đã xóa từ phiên bản cũ vẫn được giữ trong bản sao lưu, trừ phần liên quan trực tiếp tới một nhánh bị người dùng xác nhận xóa vĩnh viễn.

V0.12 không lưu nguồn tạo bản ghi: không suy đoán quyền sở hữu từ số bài học liên kết. Khi xóa ở bài học, mặc định giữ bản gốc cũ; nếu chưa có chủ đề và chưa rõ nguồn, có lựa chọn xác nhận xóa toàn kho. Khi xóa cả bài, giữ lại mục cũ chưa xác định nguồn; có thể xóa chủ động trước đó hoặc ở Tất cả nội dung. Sao lưu JSON trước khi triển khai. Đóng các tab/PWA phiên bản cũ ở mọi thiết bị để tránh dùng đồng thời hai quy tắc xóa. Không chạy lại SQL hoặc Edge Function. Link chia sẻ phản ánh thay đổi sau đồng bộ Cloud; không thu hồi bản sao đã nhập vào app học.

Kiểm thử V0.13: `node tests/ownership.test.cjs`, `python tests/crud.py`, `node tests/transfer.test.cjs`, `node tests/share.test.mjs`, `node tests/share_api.test.mjs`, `python tests/specialized.py`, `python tests/srs.py`, `python tests/completion.py`, `python tests/share_ui.py` đã đạt local/mocked. Chưa kiểm thử Supabase thật và cập nhật PWA trên thiết bị thật.

## V0.12 — Focused Workspace (lịch sử)

Bổ sung phân trang 100 hàng, giới hạn body API chia sẻ 4096 byte, cập nhật cache. Giữ APP_ID/Schema 4/CAS và SQL cũ. Không cần migration mới. Xem `docs/planning/RELEASE_ACCEPTANCE_V011.md` trước triển khai; chạy `supabase/release-preflight-v011.sql` chỉ đọc. Không phát hành công khai từ điển IPA nếu chưa xác minh quyền phân phối. Không sửa sáu app.

# Vocabulary Hub V0.10 – QA & Completion (bản thử nghiệm)

Giữ nguyên cấu hình Supabase chung, Schema 4, APP_ID. Sao lưu JSON trước khi cập nhật; triển khai toàn bộ file tại cùng địa chỉ HTTPS. Nếu đã deploy V0.8, không chạy lại SQL share-v08.sql; cần cập nhật Edge Function vh-share và kiểm thử. Đóng các tab cũ để Service Worker V0.10 kích hoạt. Xem hướng dẫn V0.9/V0.7 bên dưới.

- Bảng: chọn hàng → Quản lý bài học (copy/merge/split; tách khi đang mở bài); Chép sang kho (cùng ngôn ngữ, bản ghi độc lập); Tạo phiên âm (chỉ trường trống, xem trước và tích kết quả).
- Thiết lập: Hoàn tác nhập bảng gần nhất nếu chưa có chỉnh sửa khác; Xuất bản sao IndexedDB nếu có (không tự khôi phục).
- Xem `docs/planning/QA_AUDIT.md`, `docs/technical/LANGUAGE_TOOLS_V010.md`, `docs/planning/TEST_REPORT.md` và `TASK_STATUS.json`. Hán Việt hiện chỉ hỗ trợ TSV do người dùng cung cấp; chưa nghiệm thu Pinyin, TTS, đồng bộ/PWA/Supabase thực tế; chưa tích hợp 6 app. Kiểm tra license dictionary trước công bố GitHub. Không coi V0.10 là production-ready.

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

# Vocabulary Hub V0.7 – My Web Ecosystem

## Cài đặt
1. Sao lưu JSON từ V0.6 trước khi thay mã nguồn. Giữ nguyên địa chỉ web nếu muốn chuyển dữ liệu local cũ.
2. Không tạo Supabase Project mới. `src/config.js` dùng Project URL và publishable key công khai được đọc từ Sentence Studio V1.4.4 (cùng URL với 5 app còn lại). APP_ID: `vocabulary_hub_v1`; sessionStorage key: `vocabulary-hub-auth-v1`. Không đưa service_role/secret vào frontend.
3. Vào SQL Editor của Supabase chung, chạy **supabase/schema-check.sql** (chỉ đọc). Kiểm tra bảng `public.ecosystem_app_data`, các cột `user_id, app_id, data, revision`, khóa chính hoặc UNIQUE `(user_id,app_id)`, RLS và RPC `ecosystem_save_cas(text,bigint,jsonb)` trả `{ok, revision}`. Bảng/RPC đã có và tương thích thì **không chạy SQL tạo mới**. Nếu thiếu một phần hoặc khác chữ ký, dừng và kiểm tra; không thay thế schema đang dùng. `supabase/schema-new-only.sql` chỉ dành cho trường hợp cả bảng và RPC đều không tồn tại, và đã được người quản trị duyệt.
4. Authentication → Providers/Sign In: bật Email và Allow new users to sign up theo cấu hình cũ. Giữ chính sách Confirm email đang dùng. Authentication → URL Configuration → Redirect URLs: thêm chính xác URL GitHub Pages của Vocabulary Hub (ví dụ `https://hoanghoa150197-svg.github.io/Vocabulary-Hub/` nếu repo đúng tên đó; nếu khác thì dùng URL thực tế). Không thay Site URL của hệ sinh thái nếu chưa cần.
5. Giải nén, đưa toàn bộ file trong thư mục dự án lên repo mới Vocabulary Hub, bật GitHub Pages. Mở HTTPS. Đăng nhập dùng chung email/mật khẩu với các app khác. File:// không hỗ trợ login. SDK Supabase JS v2 tải qua CDN nên lần đăng nhập cần mạng.
6. Tài khoản mới bắt đầu với kho rỗng, không lấy dữ liệu minh họa hoặc dữ liệu người khác. Muốn đưa dữ liệu V0.6 vào: Thiết lập → Chuyển dữ liệu V0.6 cũ (cùng origin) hoặc Nhập JSON (file sao lưu). Chọn kèm SRS/ghi chú nếu muốn phục hồi. Xem trước rồi xác nhận; dữ liệu cũ local không bị xóa.
7. Thiết lập → Tài khoản: kiểm tra trạng thái và Đồng bộ ngay. Thử đăng nhập trên thiết bị khác. Khi xung đột, không tự ghi đè; chọn bản Cloud hoặc Local có xác nhận và bản sao. Thao tác lựa chọn bản toàn phần không phải gộp tự động.

## Chuyển bài học
Thiết lập → Xuất bài học JSON: chọn 1/nhiều bài, hoặc toàn bộ kho đang hoạt động. Mặc định chỉ nội dung. Tùy chọn kèm SRS/độ khó/ghi chú. Tài khoản khác nhập JSON, xem trước, xác nhận. Bài trùng tên thêm hậu tố (2), nội dung từ vựng giống nhau được dùng lại; các câu/SRT giữ lần xuất hiện riêng. ID mới cho nội dung mới, giữ quan hệ. SRS đã có của tài khoản đích luôn giữ nguyên; SRS nhập chỉ áp dụng cho từ mới. Full backup từ Sao lưu JSON có thể khôi phục bổ sung cả thùng rác khi chọn kèm SRS. Hoàn tác JSON chỉ thực hiện nếu dữ liệu không thay đổi sau lần nhập. Không có khôi phục ghi đè mặc định. Giới hạn file nhập JSON 20MB.

## Kiến trúc và giới hạn
V0.7 sử dụng snapshot Schema 4 trong `ecosystem_app_data.data.state` và CAS revision, tương thích cách làm của Sentence Studio. Đây là quyết định thay đổi lưu trữ tạm thời so với 23 bảng chuẩn hóa V1.5, chưa triển khai migration 23 bảng, chưa có Public API/Adapter, chưa có PWA/offline đầy đủ, chưa tự động tạo phiên âm. Không thay đổi các ứng dụng khác. Chưa xác minh schema/RLS/SMTP/redirect URL hoặc kết nối Supabase thật; dùng mock để kiểm tra. Không coi đây là bản production đã nghiệm thu. LocalStorage phân vùng theo project + user ID; đăng xuất khóa UI nhưng không xóa dữ liệu lưu trên thiết bị. Không phải mã hóa dữ liệu local. Chỉ sử dụng thiết bị tin cậy.

## Kiểm thử
`node tests/transfer.test.cjs`; `python tests/auth_mock.py`; các bộ `smoke.py`, `crud.py`, `vocabulary.py`, `specialized.py`, `srs.py`, `exchange.py`. Python tests dùng Playwright/Chromium, exchange dùng OpenPyXL để kiểm chứng XLSX. Không gọi Supabase thật. Cần kiểm tra trực tiếp hai tài khoản và hai thiết bị sau khi deploy.

## V0.12 — Focused Workspace
Bản đầy đủ nâng cấp từ V0.11.1. Sao lưu JSON trước khi upload đè nội dung thư mục vào repository hiện tại, giữ nguyên origin/APP_ID. Không chạy lại SQL hay deploy lại Edge Function. Đóng tab/PWA cũ rồi mở lại; nếu cần Ctrl+F5. Không xóa site data khi chưa có sao lưu. Logo 3D và tùy chỉnh giao diện nằm trong menu Giao diện. Chia sẻ vẫn chỉ cho Bài học. Xem `docs/design/FOCUSED_WORKSPACE_V012.md`.

## V0.15 — Trạng thái học tập
- Hai bộ lọc độc lập: tiến độ SRS và mức độ ghi nhớ thủ công. Mặc định từ cũ chưa đánh giá; không suy diễn từ lịch SRS.
- Chọn từ rồi mở Ghi nhớ để đánh dấu đã thuộc, chưa thuộc, hoặc bỏ đánh dấu. Không tạo, hủy hay thay đổi chu kỳ SRS.
- Hai cột hiển thị có thể ẩn qua Cột; nhóm truy cập nhanh có thể thu gọn. Áp dụng kho từ vựng EN/CN.
- `memoryStatus` là trường tùy chọn trên bản ghi Schema 4, lưu qua cơ chế đồng bộ hiện có. Sao lưu đầy đủ giữ trạng thái; xuất nội dung và chia sẻ công khai không kèm trạng thái riêng tư. Gói chuyển tài khoản chỉ giữ trạng thái trên bản ghi mới nếu chọn kèm tiến độ; không ghi đè bản ghi đã có.
- Bản vá: đè file đúng đường dẫn sau khi sao lưu JSON. Không đổi Supabase, SQL, Adapter hoặc ứng dụng học.
