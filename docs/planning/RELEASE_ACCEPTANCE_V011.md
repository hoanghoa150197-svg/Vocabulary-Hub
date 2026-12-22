# V0.11 — Release candidate, nghiệm thu có điều kiện

Không có triển khai thật trong lần nâng cấp này. Không thay APP_ID, Schema 4, Auth storage key, cấu trúc CAS, hay SQL migration V0.8. Không sửa sáu ứng dụng học. Không đánh dấu DONE các task chưa đạt toàn bộ tiêu chí. Bản ứng viên QA, chưa đủ điều kiện production.

## Thứ tự triển khai có kiểm soát

1. Sao lưu JSON từ Vocabulary Hub (nếu đã có dữ liệu), lưu bản ZIP đang chạy. Không xóa dữ liệu site. Xác minh quyền phân phối từ điển IPA trước khi đưa mã nguồn chứa từ điển lên GitHub công khai. Nếu chưa xác minh thì chỉ test cục bộ/môi trường được phép; không phát hành public.
2. Mở Supabase My Web Ecosystem, SQL Editor, chạy `supabase/release-preflight-v011.sql` (chỉ đọc). Gửi kết quả metadata nếu cần trợ giúp; không gửi token, khóa service_role, mật khẩu, dữ liệu bảng hay ảnh chứa bí mật. Kiểm tra ràng buộc unique `(user_id,app_id)`, RLS, policy và quyền RPC thực tế. Không kết luận an toàn chỉ vì RLS enabled. Không chạy `schema-new-only.sql` trên hệ sinh thái đang hoạt động. Nếu thiếu thành phần hoặc khác chữ ký thì dừng.
3. Nếu chưa có `vh_share_links` và `vh_share_replace` và không xung đột, xem xét migration `share-v08.sql` theo `supabase/SHARING_SETUP.md`. Nếu đã có, không chạy lại. Xác minh anon/authenticated không có quyền trực tiếp đọc/sửa token; service_role có quyền cần thiết. RPC share chỉ service_role execute. RPC CAS không cho anon execute và phải ràng buộc auth.uid() bên server.
4. Dùng tài khoản quản trị của bạn triển khai Edge Function `vh-share` từ bản V0.11 theo SHARING_SETUP.md. Không đặt service_role trong frontend. Chỉ function này được cấu hình public gateway và tự kiểm tra JWT cho thao tác chủ sở hữu. Không thay đổi các app/function khác.
5. Triển khai frontend thử nghiệm trên HTTPS. Giữ origin của bản đang dùng khi cập nhật chính thức để nhận lại dữ liệu local; staging origin khác có storage riêng nhưng dùng cùng APP_ID sẽ thao tác Cloud thật, vì thế **chỉ dùng tài khoản thử A/B chưa chứa dữ liệu quan trọng**. Không dùng tài khoản thật để thử ghi đè/xóa. Thêm redirect URL chính xác của môi trường thử nghiệm vào Auth; không thay Site URL của hệ sinh thái. Đóng tab cũ để SW mới hoạt động.
6. Thực hiện bảng nghiệm thu dưới đây, ghi PASS/FAIL/BLOCKED cùng bằng chứng đã loại bỏ thông tin riêng tư. Bất kỳ lỗi bảo mật, mất dữ liệu, CAS, chia sẻ hoặc đăng nhập đều chặn phát hành. Không thử xâm nhập app/tài khoản của người khác.

## Checklist nghiệm thu thực tế (đều chưa thực hiện)

| ID | Kiểm tra | Kỳ vọng | Trạng thái |
|---|---|---|---|
| R01 | Metadata schema, RLS, ACL, CAS | Đúng hợp đồng; owner isolation; quyền tối thiểu | TODO |
| R02 | Đăng ký thử A/B, confirm email nếu bật, reset | Đúng redirect và phiên hợp lệ | TODO |
| R03 | Đăng nhập, đăng xuất, đổi tài khoản cùng browser | Không hiển thị dữ liệu A cho B | TODO |
| R04 | A tạo bài test; B đọc/sửa hàng A qua Data API trong môi trường được phép | Không truy cập dữ liệu A, không ghi đè | TODO |
| R05 | A sửa từ, mở thiết bị 2, đồng bộ | Cùng dữ liệu và revision hợp lệ | TODO |
| R06 | Hai thiết bị chỉnh từ cùng revision | Không tự ghi đè; cảnh báo, sao lưu hai bản | TODO |
| R07 | Mất mạng khi đang mở, thêm từ, SRS; online lại | Giữ local, đồng bộ đúng, không nhân đôi lịch sử | TODO |
| R08 | Public link từ bài test, mở ẩn danh | Chỉ dữ liệu cho phép; không lộ snapshot/SRS/email | TODO |
| R09 | B thử quản lý link A; Data API bảng share | Từ chối truy cập trái phép | TODO |
| R10 | Pause, resume, rotate, revoke | Link cũ bị chặn đúng trạng thái | TODO |
| R11 | Sửa nội dung rồi sync; sửa ghi chú/SRS | Hash đổi với nội dung, không đổi với trường riêng tư | TODO |
| R12 | PWA cài HTTPS, cập nhật phiên bản, offline shell | Cache đúng tài nguyên; không cache auth/API; không bypass auth | TODO |
| R13 | IndexedDB: lưu, đọc, phân vùng, xuất bản sao | Đúng tài khoản, không trộn dữ liệu | TODO |
| R14 | Nhập/xuất, undo, JSON chuyển A→B | Bảo toàn dữ liệu, SRS cũ; không ghi đè | TODO |
| R15 | Windows IME tiếng Trung, Android/iOS, clipboard/download | Không mất focus hoặc ký tự, đúng bố cục | TODO |
| R16 | Tập dữ liệu 5.000–10.000 mục có collocation/SRS | Đo thời gian tải, tìm, sửa, export, quota và bộ nhớ | TODO |
| R17 | Pinyin CDN, IPA và Hán Việt | Kiểm tra từ đa âm, không ghi đè phiên âm đã có | TODO |
| R18 | So sánh 6 app thực tế với hợp đồng Adapter | Chưa đủ để kết luận tương thích end-to-end; cần M23 | TODO |

## Rollback
- Giữ ZIP trước nâng cấp và bản sao JSON; nếu lỗi frontend, quay lại bundle cũ cùng origin, đóng các tab để SW cập nhật. Cache V0.10 có thể đã bị xóa khi V0.11 activate; phải deploy lại toàn bộ bundle cũ, không chỉ index.html. Không dùng bản cũ có lỗi bảo mật cho dữ liệu chia sẻ thật.
- Nếu lỗi chia sẻ, ngừng tạo link, pause/revoke link test hoặc vô hiệu hóa riêng function `vh-share`; không DROP bảng/RPC chung và không xóa dữ liệu app khác. Không thể thu hồi bản sao đã tải.
- Nếu xung đột, dừng chỉnh sửa, xuất bản sao Local và Cloud trước khi chọn hướng khôi phục. Không tự chạy SQL UPDATE/DELETE hàng thật.

## Phạm vi còn mở
Xem QA_AUDIT.md của V0.10. V0.11 chỉ bổ sung pagination 100 hàng (không phải virtualization; lọc toàn bộ vẫn tính trong bộ nhớ), giới hạn 4096 byte body API trước khi đọc toàn bộ, cache version, checklist. Chưa hoàn thành Hán Việt tự động, TTS, cấu hình timezone, 23 bảng chuẩn hóa, rate limiter/expiry, merge theo field, open offline với phiên đã xác thực, hiệu năng toàn bộ kho, license từ điển, tích hợp Connector. Không tuyên bố đạt nghiệm thu toàn hệ sinh thái.
