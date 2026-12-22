# V0.8 – triển khai chia sẻ trên Supabase hiện có

1. Sao lưu và kiểm tra `schema-check.sql` của V0.7. Xác nhận `ecosystem_app_data` và `ecosystem_save_cas` hoạt động, RLS chỉ cho chủ sở hữu đọc. Xác nhận service_role có quyền đọc bảng này. Không chạy `schema-new-only.sql` trên database hiện có.
2. Trong SQL Editor của Project hiện có, chạy `share-v08.sql` **một lần**. Đây là migration bổ sung bảng `vh_share_links`, chỉ mục và RPC `vh_share_replace`. Không thay đổi các bảng/RPC của sáu app khác. Nếu có xung đột tên, transaction thất bại; dừng kiểm tra, không DROP bảng.
3. Từ thư mục dự án, dùng Supabase CLI đã đăng nhập (không đưa mật khẩu/secret vào source):

```sh
supabase functions deploy vh-share --project-ref uzpiszoukrbylktpdwql --no-verify-jwt
```

Nếu CLI yêu cầu khởi tạo, chạy `supabase init` tại thư mục dự án. Function gồm index.ts, handler.mjs, adapters.mjs. Chỉ tắt kiểm tra JWT gateway cho **vh-share**, không thay đổi các function khác. Bên trong handler, các thao tác chủ sở hữu xác minh JWT bằng `auth.getUser`, mọi query quản lý link giới hạn theo owner. Read/version yêu cầu token ngẫu nhiên 256-bit. Không đưa service role/secret key vào frontend; function sử dụng biến môi trường runtime. Tham khảo https://supabase.com/docs/guides/functions/auth và https://supabase.com/docs/guides/functions/deploy .
4. Upload frontend V0.8 lên GitHub Pages hiện tại của Vocabulary Hub (giữ origin để giữ dữ liệu cục bộ). Đăng nhập, đồng bộ V0.7 trước. Chọn bài học, nhấn Chia sẻ bài học, tạo link. Mở trong cửa sổ ẩn danh. Chỉnh sửa nội dung, đồng bộ, tải lại link. Thử pause/resume/rotate/revoke.
5. Thử tài khoản B không thể quản lý link của A, gọi Data API bảng `vh_share_links` bằng publishable key với anon/authenticated phải bị chặn; thử đọc snapshot khác tài khoản bị chặn. Không bật chia sẻ dữ liệu thật trước khi hoàn thành kiểm thử này. Kiểm tra tải, rate limit và log (không log token hay snapshot). Nếu cần dừng công khai, tạm ngừng/thu hồi link hoặc vô hiệu hóa riêng function này. Link đã tải không thể thu hồi bản sao.

Hạn chế: chưa triển khai rate limiter riêng; CORS mở cho ứng dụng web tĩnh, xác thực dựa trên token/JWT, không dựa trên origin. Token lưu plaintext trong bảng chỉ service_role đọc, để chủ sở hữu có thể sao chép lại link. Chưa có ngày hết hạn hoặc audit log. Kiểm thử local/mocked không thay thế nghiệm thu SQL/RLS trên Supabase thật. Public đọc snapshot mới nhất đã đồng bộ; xóa mềm bài sẽ làm link không truy cập được, khôi phục bài có thể làm link hoạt động lại nếu chưa thu hồi. Dữ liệu public đọc lại từng lần, không realtime push.
