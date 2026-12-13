# Phân tích lỗi trình soạn mô tả (`DescriptionEditor`)

## 1. Chạy tay kịch bản với mã hiện tại

- `write("Tai nghe")`: `parts = ["Tai nghe"]`, `undo_stack = ["Tai nghe"]`, `redo_stack = []`
- `write("không dây")`: `parts = ["Tai nghe", "không dây"]`, `undo_stack = ["Tai nghe", "không dây"]`, `redo_stack = []`
- `write("chống ồn")`: `parts = ["Tai nghe", "không dây", "chống ồn"]`, `undo_stack = ["Tai nghe", "không dây", "chống ồn"]`, `redo_stack = []`
- `undo()`: `parts = ["Tai nghe", "không dây"]`, `undo_stack = ["Tai nghe", "không dây"]`, `redo_stack = ["chống ồn"]`
  -> In: `Hoàn tác: Tai nghe không dây`
- `redo()` *(lỗi: không đẩy lại vào `undo_stack`)*: `parts = ["Tai nghe", "không dây", "chống ồn"]`, `undo_stack = ["Tai nghe", "không dây"]`, `redo_stack = []`
- `undo()` *(lần 2)*: pop `"không dây"` từ `undo_stack`, pop `"chống ồn"` từ `parts`, push `"không dây"` vào `redo_stack`
  -> `parts = ["Tai nghe", "không dây"]`, `undo_stack = ["Tai nghe"]`, `redo_stack = ["không dây"]`
  -> In: `Làm lại rồi hoàn tác: Tai nghe không dây`
- `write("pin 30 giờ")` *(lỗi: không xóa `redo_stack`)*: `parts = ["Tai nghe", "không dây", "pin 30 giờ"]`, `undo_stack = ["Tai nghe", "không dây", "pin 30 giờ"]`, `redo_stack = ["không dây"]`
- `redo()` *(lần 2)*: pop `"không dây"` từ `redo_stack`, append vào `parts`
  -> `parts = ["Tai nghe", "không dây", "pin 30 giờ", "không dây"]`
  -> In: `Viết mới rồi làm lại: Tai nghe không dây pin 30 giờ không dây`
- Vòng lặp `for _ in range(5): ed.undo()`:
  - Lần 1: pop `"pin 30 giờ"` -> `parts = ["Tai nghe", "không dây", "pin 30 giờ"]`, `undo_stack = ["Tai nghe", "không dây"]`, `redo_stack = ["không dây", "pin 30 giờ"]`
  - Lần 2: pop `"không dây"` -> `parts = ["Tai nghe", "không dây"]`, `undo_stack = ["Tai nghe"]`, `redo_stack = ["không dây", "pin 30 giờ", "không dây"]`
  - Lần 3: pop `"Tai nghe"` -> `parts = ["Tai nghe"]`, `undo_stack = []`, `redo_stack = ["không dây", "pin 30 giờ", "không dây", "Tai nghe"]`
  - Lần 4: gọi `self.undo_stack.pop()` khi `undo_stack` rỗng -> **`IndexError: pop from empty list`**.

**Vì sao `undo_stack` rỗng dù mô tả vẫn còn cụm từ?**
Vì ở bước `redo()` đầu tiên, cụm `"chống ồn"` được đưa trở lại `parts` nhưng **không** được `append` vào `undo_stack`. Sự lệch pha này khiến số phần tử trong `undo_stack` ít hơn số thao tác thực sự đang có trên `parts`, dẫn đến `undo_stack` cạn trước khi `parts` hết cụm từ.



## 2. Sửa `redo()` và kiểm tra chuỗi `"viết A, B; hoàn tác; làm lại; hoàn tác"`

Khi thực hiện `redo()` (nếu `self.redo_stack` không rỗng), cần lấy phần tử từ `redo_stack`, đưa lại vào `parts` và **đẩy lại vào `undo_stack`**:

