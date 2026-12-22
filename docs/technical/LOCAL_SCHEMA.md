# Local schema 2
items: id, key, tab, topicId, word, phon, meaning, partOfSpeech, kind, hanviet, level, difficulty, note, legacyExample, deleted và trường mẫu SRS.
collocations: id, vocabularyId, text, phon, meaning, sortOrder, deleted.
examples: id, vocabularyId, collocationId (nullable), text, phon, translation, sortOrder, deleted.
Các bản ghi con được lọc theo ID từ; xóa mềm từ không xóa quan hệ con. Văn bản cũ không phân tích tự động. View meaning và example được tổng hợp khi hiển thị. Đây là schema local, chưa phải migration SQL.

## Schema 3 (V0.4)
Kế thừa schema 2. `sentence|*` items: sentenceType (unclassified/sentence/collocation), custom (chuỗi phân tách từ). Sentence lessons: lessonType (unclassified/collection/passage). `shadow|*` sentence items: startMs/endMs (nullable, cặp số nguyên không âm, end > start, dưới 24h). Shadow word items: contextSentenceId nullable tham chiếu câu cùng kho, văn bản extra giữ độc lập. Shadow lessons: videoUrl (HTTPS hoặc rỗng). `memory|general` ánh xạ word→thông tin, meaning→nội dung, extra→ghi chú; EN/CN word/phon/meaning/extra. Không thay đổi ID hoặc quan hệ bài học. SRT tạo bản ghi riêng theo thứ tự file, không tự phân loại hoặc dịch. Adapter/SQL thật chưa triển khai.

## Schema 4 (V0.5)
- srsSettings.intervals: sáu số nguyên dương tăng dần, tối đa 3650 ngày mỗi mốc. Mặc định [1,3,5,7,12,30].
- srsCycles: id, itemId, startDate (ISO date), intervals, status (active/completed/cancelled), createdAt, completedAt/cancelledAt tùy trạng thái. Một chu kỳ active mỗi từ.
- srsReviews: id, cycleId, number 1–6, intervalDays, dueDate (ISO date), status pending/completed, completedAt tùy chọn. Sáu mốc tạo cùng lần lưu.
- reviewHistory: id, operationId, reviewId, itemId, result remembered/forgotten, reviewedAt ISO instant, localDate UTC+7.
- legacySchedule: dữ liệu ngày minh họa cũ giữ riêng, không tính vào SRS thực tế. Cột ngày học, lần 1–6 và lần học tiếp theo lấy từ cycle/reviews. Derived views loại từ đã xóa hoặc chu kỳ không active.
- Mỗi lần lưu dùng bản sao DB và kiểm tra dữ liệu lưu trước đó để giảm nguy cơ ghi đè tab cũ. Không phải bảo đảm atomic cross-tab hoặc server-side idempotency.
