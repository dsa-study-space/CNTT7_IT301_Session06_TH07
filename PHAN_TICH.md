# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ghi lượt tham gia | Chuỗi mã người dùng (`str`), chuyển thành `int` trong `[0, 999999]` (cho phép khoảng trắng hai đầu, gõ đủ 6 chữ số hoặc ít hơn, vd `0`, `000999`, `999999`) | `Đã ghi lượt của <mã 6 chữ số>. Tổng <k> lượt.` | Mã âm (`-5`), vượt `999999` (`1000000`), có chữ (`12a`), hoặc trống (`""`): `Lỗi: Mã người dùng phải là số từ 0 đến 999999` |
| 2. Danh sách người chơi | Lựa chọn menu phụ (`str`: `"1"` hoặc `"2"`) | `<k> người chơi: <tối đa 10 mã đầu, mỗi mã 6 chữ số>` (nếu `turns` rỗng: `0 người chơi: `) | Nhập khác `"1"`, `"2"`: `Lựa chọn không hợp lệ.` |
| 3. Số lượt của một người | Chuỗi mã người dùng (`str`), chuyển thành `int` trong `[0, 999999]` | `<mã 6 chữ số> đã lắc <số lượt> lượt.` | Mã không hợp lệ (âm, > 999999, có chữ, trống): `Lỗi: Mã người dùng phải là số từ 0 đến 999999` |
| 4. Đo so sánh hai giải pháp | Không cần nhập thêm (dùng `SIZES = (2000, 4000, 8000)`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` và 3 dòng kết quả làm tròn 1 chữ số thập phân | Không có bẫy nhập liệu |
| 5. Thoát | Lựa chọn `"5"` | `Đã khóa minigame. Tạm biệt!` và kết thúc vòng lặp | Menu chính nhập sai (khác `1..5`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `turns = make_turns()` (8 lượt mẫu ban đầu).
2. Lặp vô hạn:
   - Gọi `show_menu()` in menu chính (1–5).
   - Đọc lựa chọn `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: đọc mã, gọi `add_turn(turns, raw_id)`. Nếu hợp lệ in xác nhận; nếu `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "2"`: in menu phụ, đọc `sub_choice`. Nếu `"1"` gọi `unique_v1(turns)`, nếu `"2"` gọi `unique_v2(turns)`, ngược lại in `Lựa chọn không hợp lệ.` và quay lại menu. In `<k> người chơi: ...` với tối đa 10 mã đầu định dạng 6 chữ số.
   - Nếu `choice == "3"`: đọc mã, kiểm tra hợp lệ `0..999999` (sai thì in `Lỗi: ...`), gọi `count_turns(turns, user)` và in kết quả.
   - Nếu `choice == "4"`: gọi `benchmark((2000, 4000, 8000))` và in bảng kết quả.
   - Nếu `choice == "5"`: in `Đã khóa minigame. Tạm biệt!` và thoát vòng lặp.
   - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Hai giải pháp

### Giải pháp 1 (`unique_v1`)
- **Ý tưởng**: Duyệt từng mã `user` trong `turns`. Với mỗi mã, kiểm tra xem `user` đã có trong danh sách kết quả `result` chưa (`user not in result`). Nếu chưa có thì thêm vào cuối `result`.
- **Minh họa trên 8 lượt mẫu** `[100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]`:
  - `100245`: chưa có -> `result = [100245]`
  - `532001`: chưa có -> `result = [100245, 532001]`
  - `100245`: đã có -> bỏ qua
  - `777777`: chưa có -> `result = [100245, 532001, 777777]`
  - `532001`: đã có -> bỏ qua
  - `100245`: đã có -> bỏ qua
  - `3`: chưa có -> `result = [100245, 532001, 777777, 3]`
  - `888120`: chưa có -> `result = [100245, 532001, 777777, 3, 888120]`
- **Mã giả**:
  ```text
  result <- []
  for user in turns:
      if user not in result:
          result.append(user)
  return result
  ```
- **Trường hợp xấu nhất**: Khi tất cả $n$ lượt đều là người chơi khác nhau, phần tử thứ $i$ phải dò qua $i - 1$ phần tử đã có trong `result`. Tổng số phần tử phải xét là $0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2} = O(n^2)$.

### Giải pháp 2 (`unique_v2`)
- **Ý tưởng**: Dựa vào tính chất **mã người dùng là số nguyên nằm trong miền giá trị nhỏ và cố định từ `0` đến `999999`**, ta dùng một mảng đánh dấu trực tiếp `seen` gồm `1.000.000` phần tử `False`. Khi duyệt `turns`, kiểm tra `seen[user]` trong thời gian $O(1)$; nếu `False` thì đặt `seen[user] = True` và thêm `user` vào `result`.
- **Minh họa trên 8 lượt mẫu**:
  - `100245`: `seen[100245]` là `False` -> đặt `True`, `result = [100245]`
  - `532001`: `seen[532001]` là `False` -> đặt `True`, `result = [100245, 532001]`
  - `100245`: `seen[100245]` là `True` -> bỏ qua
  - `777777`: `seen[777777]` là `False` -> đặt `True`, `result = [100245, 532001, 777777]`
  - `532001`, `100245`: `seen[...]` là `True` -> bỏ qua
  - `3`: `seen[3]` là `False` -> đặt `True`, `result = [100245, 532001, 777777, 3]`
  - `888120`: `seen[888120]` là `False` -> đặt `True`, `result = [100245, 532001, 777777, 3, 888120]`
- **Mã giả**:
  ```text
  seen <- [False] * (MAX_ID + 1)
  result <- []
  for user in turns:
      if not seen[user]:
          seen[user] <- True
          result.append(user)
  return result
  ```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n^2)$ trong trường hợp xấu nhất; tăng bậc hai theo $n$ (83.4 ms ở $n=8000$) | $O(n + M)$ với $M = 1.000.000$; tăng tuyến tính theo $n$ (5.3 ms ở $n=8000$, 300.000 lượt < 1s) |
| Bộ nhớ phụ (getsizeof) | $O(k)$ chỉ lưu danh sách kết quả (`result`), không tốn mảng phụ | $O(M)$ cho mảng `seen` (`sys.getsizeof([False] * 1000000)` $\approx$ **8.000.056 bytes** $\approx$ 7.63 MB) + `result` |
| Độ dễ đọc | Rất ngắn gọn, trực quan | Ngắn gọn, dễ hiểu với người nắm kỹ thuật mảng đánh dấu |
| Dễ bảo trì | Dễ, không phụ thuộc miền giá trị mã | Phụ thuộc `MAX_ID`; nếu mã tăng lên hàng tỷ thì không dùng mảng trực tiếp được |
| Phù hợp đợt 12.12 | Không phù hợp (300.000 lượt sẽ mất hàng chục giây đến hàng phút) | Rất phù hợp (xử lý 300.000 lượt dưới 1 giây, không dùng `dict`/`set`) |

Phiên bản Python, máy đo: Python 3.11.9 (Windows).

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 2.000 | 5.9 | 3.0 |
| 4.000 | 19.7 | 3.1 |
| 8.000 | 83.4 | 5.3 |

Lựa chọn và lý do: Chọn **Giải pháp 2 (`unique_v2`)** cho đợt 12.12 vì đạt thời gian tuyến tính $O(n)$, xử lý 300.000 lượt trong dưới 1 giây mà không cần `dict` hay `set`, trong khi bộ nhớ phụ ~7.63 MB là rất nhỏ so với RAM máy tính hiện đại.
