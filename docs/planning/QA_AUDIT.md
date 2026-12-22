# V0.10 – Rà soát phạm vi và điều kiện nghiệm thu

Đối chiếu backlog 24 module / 132 task (V1.8), tài liệu tóm tắt V1.0–V1.8 và mã nguồn V0.9–V0.10. Đây là audit cấp module/task-range, không thay thế đặc tả và acceptance criteria riêng cho từng task. Trạng thái chi tiết 132 ID trong TASK_STATUS.json; không đánh dấu DONE khi chưa có đủ bằng chứng. Không thực hiện thao tác trên Supabase/GitHub của người dùng.

| Module / task | Hiện trạng / bằng chứng | Còn thiếu trước nghiệm thu |
|---|---|---|
| M01 T001–004 | App HTML/CSS/JS, docs, tests | Bộ SDD đầy đủ từng task; pipeline build/CI chưa có; không dùng stack React đề xuất ban đầu |
| M02 T005–009 | SQL kiểm tra shared schema, schema-new-only, share migration | 23 bảng chuẩn hóa chưa triển khai; kiểm tra RLS, quyền RPC, schema thật, migration/rollback |
| M03 T010–013 | Auth + account partition, auth_mock.py | Email confirm/reset, hai tài khoản thực, phiên và đăng xuất thật, cấu hình redirect |
| M04 T014–018 | Precision Workspace, CSS tokens, light/dark, smoke.py | Không chạy orchestrator trên E:; chưa tích hợp trực tiếp các thư viện UI; accessibility, thiết bị thật |
| M05 T019–021 | 4 nhóm/9 kho/11 cấu hình, điều hướng | Lưu vị trí từng kho chưa đầy đủ |
| M06 T022–029 | Bảng dùng chung, CRUD, lọc, chọn hàng, collapse, inline edit; crud.py, completion.py | Chọn vùng ô, đổi rộng/thứ tự cột, freeze cột tùy chọn, phân trang/virtualization, IME thật, benchmark lớn |
| M07 T030–033 | Chủ đề 2 cấp, đổi tên/cha, chuyển chủ đề, soft-delete | Sắp xếp chủ đề thủ công, khôi phục đầy đủ quan hệ sau xóa cha |
| M08 T034–038 | Bài học, ID chung, thứ tự, copy/merge/split; completion.py | Lặp cố ý cùng ID trong UI, sắp xếp nhiều bài, nghiệm thu thao tác nhiều bài |
| M09 T039–043 | 17/18 cột, collocation, ví dụ, metadata; vocabulary.py | Từ loại/cấp độ chuẩn hóa, xóa/khôi phục đầy đủ collocation con |
| M10 T044–046 | EN/CN, bài khóa, custom segmentation; specialized.py | Thử import end-to-end với Sentence Studio |
| M11 T047–050 | Câu/từ lưu, video, SRT, context; specialized.py | Mọi biến thể SRT, liên kết từ toàn kho và tương thích app |
| M12 T051–053 | EN/CN/general; specialized.py | Thử import end-to-end Memory Metro |
| M13 T054–059 | IPA từ dictionary người dùng cung cấp; Pinyin code CDN; glossary Hán Việt do người dùng nhập; language.test.mjs | Pinyin thật, từ đa âm, Hán Việt tự động từ từ điển đáng tin cậy, IPA theo ngữ cảnh, phiên âm hàng loạt cho collocation/ví dụ, phát âm T059, license dictionary trước công bố |
| M14 T060–065 | SRS sáu mốc, history, cancel, restart; srs.py | Idempotency và cạnh tranh giữa thiết bị thật, timezone cấu hình |
| M15 T066–069 | Today/upcoming từ bản ghi gốc; srs.py | Nghiệm thu tất cả thao tác bảng động, qua ngày thực |
| M16 T070–073 | Dashboard/calendar/history/in-app reminder; srs.py | Kiểm thử qua ngày, các thống kê chi tiết, reminder thiết bị thật |
| M17 T074–077 | Search không dấu, scan trùng, import/inline guard; exchange.py, completion.py | Chọn nhiều kho khi tìm, giản/phồn thể, trùng collocation con, phân tích khác nghĩa đầy đủ |
| M18 T078–085 | CSV/TSV/XLSX mapping preview, export, backup; exchange.py | Nhiều phạm vi export/format app chuyên biệt, workbook phức tạp, clipboard/download thật |
| M19 T086–090 | JSON package/merge, giữ SRS, cross-copy same language; transfer.test.cjs, completion.py | Hai tài khoản thật; map đầy đủ trường chuyên biệt, lựa chọn kho/bài đích chi tiết; không dịch tự động |
| M20 T091–095 | Trash, JSON backup, additive import, undo table/JSON, export IDB code | Restore settings/full snapshot đúng nghĩa, undo chọn lọc sau sửa, IDB thật, xung đột thật, quota |
| M21 T096–106 | Share API/SQL, six adapters, hash; share.test.mjs, share_api.test.mjs, share_ui.py | Deploy, RLS, expiry/rate limiting, tải lớn, actual app contract, token lifecycle thực |
| M22 T107–112 | CAS, offline mock, PWA shell, IDB secondary | Localhost bị chặn; IndexedDB/SW/install chưa kiểm chứng, mở offline vẫn cần auth, multi-tab, two devices, field merge chưa có |
| M23 T113–122 | Chưa thay đổi 6 ứng dụng | Recheck exact app sources, connector, per-app mapping, progress preservation, regression |
| M24 T123–132 | QA regression local, mock security, docs; V0.10 | Security live, performance benchmark, deploy staging, acceptance, production release, rollback thật |

## Release gate
1. Sao lưu JSON và kiểm tra schema hiện có (read-only schema-check.sql), không chạy schema-new-only nếu hệ sinh thái đang hoạt động.
2. Kiểm tra hai tài khoản và RLS/RPC thật; auth/reset/redirect, đồng bộ và xung đột hai thiết bị.
3. Triển khai lại Edge Function vh-share bản V0.10, chạy share-v08.sql chỉ khi migration chưa có, kiểm tra guest đọc đúng bài và không lộ dữ liệu riêng.
4. Kiểm tra PWA/IndexedDB trên HTTPS, quota, mất mạng, cập nhật cache, IME, clipboard, dữ liệu lớn. Hoàn thiện phần language tools còn thiếu.
5. Connector Core và 6 ứng dụng, nghiệm thu end-to-end trước production V1.0.
