## V0.14
PASS 20 bộ: auth_mock, completion, crud, exchange, language.test, navigation_duplicates, offline_mock, ownership.test, pagination, redesign, request_limit.test, share.test, share_api.test, share_ui, smoke, soft_light, specialized, srs, transfer.test, vocabulary. Node syntax check PASS. Chưa chạy offline.py thật; không thử Supabase live hoặc thiết bị thật.

# V0.3 Test report
PASS node --check src/app.js. PASS tests/crud.py (hồi quy V0.2: CRUD, chủ đề, bài, lưu/nạp mô phỏng, cột, navigation, mobile). PASS tests/vocabulary.py (migration ID, legacy text, nested examples, order, validation, reload, independent collocation, CN fields). Chromium/Playwright nạp trực tiếp mã và localStorage mô phỏng. Chưa thử lưu thực tế, IME, clipboard, Supabase, hiệu năng kho lớn; chưa kiểm thử đầy đủ mọi đường dẫn xóa hoặc khôi phục collocation.

## V0.4
- PASS `node --check src/app.js`.
- PASS `python tests/specialized.py`: metadata câu/bài khóa CN, video HTTPS, SRT xem trước/thêm theo thứ tự với câu lặp, phát hiện SRT lỗi, liên kết ngữ cảnh, Metro kiến thức chung.
- PASS `python tests/crud.py`, `python tests/vocabulary.py`, `python tests/smoke.py`: hồi quy CRUD, migration schema 1→2→3, collocation, điều hướng, số cột, tìm kiếm, responsive 390px.
- Chromium/Playwright nạp mã trực tiếp; kiểm thử lưu trữ mô phỏng trong CRUD, vocabulary, specialized; smoke chạy UI. Chưa kiểm thử trình duyệt thiết bị thật, file picker SRT, mọi biến thể SRT, IME, clipboard, Supabase, API.

## V0.5
PASS node --check src/app.js. PASS tests/srs.py: migration, opt-in, sáu ngày, quá hạn, ngày mai, chưa nhớ, hoàn thành, bắt đầu lại, chặn chu kỳ active trùng, lịch tháng, thay đổi mặc định, hủy chu kỳ, tách EN/CN, mobile. PASS tests/smoke.py, crud.py, vocabulary.py, specialized.py. Nạp mã trực tiếp vào Chromium, localStorage mô phỏng. Chưa thử storage thật, đổi ngày khi tab mở, nhiều tab đồng thời, clipboard, IME, Supabase, thông báo hệ điều hành.

## V0.6
PASS `node --check src/app.js`, `node --check src/exchange.js`. PASS tests/exchange.py: CSV quoted multiline, TSV mapping/preview/skip, additive import, SRS preservation, snapshot, accent-insensitive search, compressed multi-sheet XLSX (generated independently), re-read exported XLSX with openpyxl incl Chinese, multiline and literal formula-like text, scoped content JSON and full backup via intercepted Blob, duplicate scan. PASS smoke.py, crud.py, vocabulary.py, specialized.py (explicitly accept newly introduced duplicate warning for intentional repeated sentence), srs.py. Browser loaded source directly; localStorage mocked; backup/export Blob captured without browser download permission test. File picker XLSX exercised via Playwright. Not yet tested real device storage, clipboard, all spreadsheet variants, import of JSON/restore, large-scale performance, IME or Supabase.

## V0.7
PASS: 6 bộ hồi quy smoke, crud, vocabulary, specialized, srs, exchange trên Chromium/Playwright (localStorage mô phỏng); Node transfer.test.cjs kiểm tra gói nội dung, riêng tư, quan hệ, trùng tên, additive, giữ SRS, thùng rác, gói lỗi; auth_mock.py kiểm tra gate, chuyển form, phân vùng key, tài khoản rỗng, CAS, xung đột và bản sao trước pull. Auth test thay import SDK và tải app bằng mock tại runtime chỉ trong test. Không chạy SQL hoặc gọi Supabase thật, không xác minh OTP/SMTP, RLS, sign-out thực, hai thiết bị thật. Chưa nghiệm thu UI undo/nhập gói mọi biến thể. Test screenshots dùng dữ liệu giả.

## V0.8
PASS smoke.py, crud.py, vocabulary.py, specialized.py, srs.py, exchange.py, auth_mock.py, transfer.test.cjs, share.test.mjs, share_api.test.mjs, share_ui.py. Chromium/Playwright, Node, mock storage/database. Chưa kiểm chứng SQL, Deno deployment, RLS, concurrent DB operations, tải thật, six app integration.

# V0.9 – Sync, Offline & PWA
- Giữ APP_ID, auth storage key, Schema 4, CAS RPC, các Adapter và SQL V0.8. Không đổi sáu app.
- LocalStorage vẫn là nguồn lưu cục bộ chính. IndexedDB `vh-offline-v1` là bản sao phụ theo project/user, ghi tuần tự; không tự khôi phục/ghi đè từ bản sao. Chưa có UI khôi phục IndexedDB.
- Khi mất mạng trong phiên đã xác thực đang mở, tiếp tục CRUD/SRS local, đồng bộ snapshot khi online, focus hoặc mỗi 60 giây khi tab hiển thị; retry lỗi với backoff tối đa 60 giây. CAS chặn ghi đè revision khác; không gộp theo trường, không có background sync. Tab khác thay đổi: yêu cầu tải lại trước khi ghi; chưa chứng minh tính nguyên tử đa tab.
- PWA manifest, 192/512 icons, service worker cache danh sách tài nguyên tĩnh cùng origin; không cache API, auth, nội dung link. Cache shell không bảo đảm đăng nhập offline: mở lại khi mất mạng vẫn khóa giao diện. SDK CDN cần mạng. Không có thông báo OS.
- HTTPS hoặc localhost để cài. Trên Chrome/Edge dùng menu Cài đặt ứng dụng nếu được hỗ trợ; iOS Safari dùng Thêm vào MH chính. Khi cập nhật, đóng toàn bộ tab/app cũ rồi mở lại để SW mới activate. Không xóa site data nếu chưa xuất JSON. IndexedDB và LocalStorage không mã hóa; chỉ sử dụng thiết bị tin cậy.
- Kiểm thử: 12 bộ local/mocked PASS (6 hồi quy UI, auth_mock, transfer, share, share_api, share_ui, offline_mock); node --check các JS PASS. tests/offline.py bị ERR_BLOCKED_BY_ADMINISTRATOR khi mở localhost, chưa kiểm chứng real IndexedDB, SW, install, offline reload. Chưa kết nối Supabase thật hoặc thử hai thiết bị. T107–T112 IN_PROGRESS, không DONE.
- Tiếp theo: V0.10 QA, xử lý các chức năng còn thiếu và kiểm thử thực tế, sau đó Connector Core và 6 app. Không coi là production-ready.

## V0.10
14 bộ test local/mocked đã PASS: smoke.py, crud.py, vocabulary.py, specialized.py, srs.py, exchange.py, auth_mock.py, share_ui.py, offline_mock.py, transfer.test.cjs, share.test.mjs, share_api.test.mjs, completion.py, language.test.mjs. Node syntax check. completion.py kiểm thử copy/merge/split, ID và thứ tự nguồn, cross-copy, giữ SRS, chặn ô rỗng/trùng, hoàn tác bảng và từ chối khi đã chỉnh sửa thêm. language.test.mjs kiểm thử dictionary IPA local, từ không nhận dạng, glossary Hán Việt và xung đột glossary. Pinyin qua CDN và màn hình tạo phiên âm end-to-end trên HTTPS chưa test. tests/offline.py vẫn ERR_BLOCKED_BY_ADMINISTRATOR khi truy cập localhost; chưa kiểm chứng IDB/SW/PWA thật. Không kết nối Supabase thật; chưa benchmark kho lớn/IME/thiết bị thật. Không đánh dấu DONE chỉ dựa trên mock.

## V0.11
16 bộ kiểm thử đạt: 14 bộ hồi quy V0.10 và hai bộ mới pagination.py, request_limit.test.mjs. Pagination: 5001 bản ghi Memory EN, 100 hàng DOM, số thứ tự trang 2, chọn toàn bộ tập lọc, tìm kiếm reset trang, lượt đo click + render 0.22s trong Chromium nạp code và localStorage mô phỏng. Không phải benchmark toàn kho hoặc thiết bị thật. Request limit: ASCII, Unicode, streaming, JSON lỗi. tests/offline.py chạy lại, bị ERR_BLOCKED_BY_ADMINISTRATOR trên localhost, chưa nghiệm thu IDB/SW/PWA. Supabase thật chưa truy cập.

## V0.12 — Focused Workspace
Xem docs/design/FOCUSED_WORKSPACE_V012.md. 17 bộ local/mocked đạt; UAT V0.12 và connector sáu app chưa nghiệm thu. Không thay đổi backend hoặc schema.

## V0.13.1 — Soft Light Themes
PASS 19 bộ local/mocked: soft_light.py, redesign.py, crud.py, srs.py, specialized.py, completion.py, share_ui.py, auth_mock.py, pagination.py, exchange.py, vocabulary.py, smoke.py, offline_mock.py, ownership.test.cjs, transfer.test.cjs, language.test.mjs, request_limit.test.mjs, share.test.mjs, share_api.test.mjs. 35 tổ hợp màu, contrast token >=4.5, nền sidebar/table/body, dialog, mobile, lưu prefs, đổi dark/light, dữ liệu không đổi. Không kiểm thử Supabase/PWA/iOS thật; không phải chứng nhận WCAG toàn app.
