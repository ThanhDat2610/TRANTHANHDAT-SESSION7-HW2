# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chọn menu | Chuỗi lựa chọn (`str`, hợp lệ `"1"`–`"5"`) | Chạy chức năng tương ứng; chọn `"5"` in `Cảm ơn quý khách đã sử dụng MB Bank!` rồi thoát | Nhập ngoài `1`–`5` (chữ, rỗng, số khác): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Xem sao kê gần nhất | Số lượng `k` (`str` chuyển thành `int` dương) | In tối đa `k` giao dịch mới nhất trước dạng `<mã> \| <nội dung> \| <+/-tiền>` | `k > len(txs)`: in toàn bộ lịch sử; lịch sử rỗng: không in dòng giao dịch nào; `k` không phải số nguyên dương: `Lỗi: Số giao dịch phải là số nguyên dương` |
| 2. Ghi giao dịch | `nội dung` (`str`), `số tiền` (`str` số nguyên khác 0, có thể có `+`/`-`) | Thêm giao dịch với mã `MB<STT >= 3 chữ số>` vào cuối lịch sử và in `Đã ghi <mã>: <+/-tiền>.` | Nội dung trống/chỉ có khoảng trắng: `Lỗi: Nội dung không được để trống`; số tiền là `0`, `-0`, `1.5`, chữ, rỗng, chỉ có dấu `+`/`-`: `Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)` (lịch sử giữ nguyên) |
| 3. Quan sát dung lượng list | `n` (`str` chuyển thành `int` trong đoạn `1`–`100`) | Bảng `số phần tử \| getsizeof (byte)` tại mốc `0` và mỗi lần `sys.getsizeof` thay đổi khi thêm `n` phần tử | `n` ngoài `1`–`100` hoặc không phải số nguyên: `Lỗi: Số phần tử phải là số nguyên từ 1 đến 100` |
| 4. Đo bản cũ và bản mới | Không cần nhập thêm (dùng `SIZES = (20000, 40000, 80000)`) | Bảng `n \| insert(0) (ms) \| đọc từ cuối (ms)` cho từng kích thước | Không có bẫy nhập liệu; chạy bằng `timeit` trực tiếp trên `make_big_txs(n)` |
| 5. Thoát | Chọn `"5"` | `Cảm ơn quý khách đã sử dụng MB Bank!` và kết thúc chương trình | Không có |

## 2. Luồng chương trình

```text
1. Khởi tạo lịch sử giao dịch txs = make_txs() (5 giao dịch mẫu).
2. Lặp vô hạn:
   a. In menu chính (show_menu()).
   b. Đọc choice từ người dùng (strip khoảng trắng).
   c. Nếu choice == "1":
      - Đọc k; nếu không phải số nguyên dương -> in lỗi.
      - Ngược lại gọi latest_first(txs, k) (duyệt chỉ số từ cuối về đầu, append vào kết quả) và in từng giao dịch.
   d. Nếu choice == "2":
      - Đọc nội dung và chuỗi số tiền.
      - Gọi add_tx(txs, nội_dung, chuỗi_số_tiền).
      - Nếu thành công -> in "Đã ghi <mã>: <số tiền>.".
      - Nếu ném ValueError -> in "Lỗi: <thông báo>", không thoát vòng lặp.
   e. Nếu choice == "3":
      - Đọc n; nếu không thuộc 1..100 -> in "Lỗi: Số phần tử phải là số nguyên từ 1 đến 100".
      - Ngược lại gọi capacity_steps(n) và in bảng các mốc đổi dung lượng.
   f. Nếu choice == "4":
      - Gọi benchmark(SIZES, number=1) và in bảng thời gian ms của hai cách.
   g. Nếu choice == "5":
      - In "Cảm ơn quý khách đã sử dụng MB Bank!" và break khỏi vòng lặp.
   h. Các trường hợp khác:
      - In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. insert(0) và đọc từ cuối

- **Số phần tử bị dịch của `statement_slow`:** Khi chèn giao dịch thứ $i$ ($i = 0, 1, \dots, n - 1$) vào vị trí `0`, list đang có $i$ phần tử nên phải dịch toàn bộ $i$ phần tử đó sang phải 1 ô. Tổng số lần dịch chuyển là:
  $$0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}$$
- **Độ phức tạp (Big-O):**
  - `statement_slow`: $O(n^2)$ về thời gian do tổng số phép dịch tỉ lệ với $n^2$.
  - `latest_first`: $O(k)$ với $k \le n$ (và $O(n)$ khi lấy toàn bộ $n$ giao dịch), vì mỗi lần truy cập `txs[idx]` theo chỉ số tốn $O(1)$ và `append` vào cuối list tốn $O(1)$ trung bình.

Phiên bản Python, máy đo: Python 3.11.0 trên Windows (`Windows-10-10.0.26200-SP0`), đo bằng `benchmark((20000, 40000, 80000), number=1)`.

| n | insert(0) (ms) | Đọc từ cuối (ms) | Tỉ lệ tăng `insert(0)` | Tỉ lệ tăng đọc từ cuối |
|---|---|---|---|---|
| 20.000 | 189.7 | 0.90 | — | — |
| 40.000 | 764.5 | 2.10 | ~4.03 lần | ~2.33 lần |
| 80.000 | 2981.2 | 5.45 | ~3.90 lần | ~2.60 lần |

Khi `n` tăng gấp đôi, `insert(0)` chậm đi xấp xỉ 4 lần (đúng quy luật bậc hai $2^2 = 4$), còn đọc từ cuối chỉ tăng xấp xỉ 2–2.6 lần (tuyến tính $O(n)$).

## 4. Mốc dung lượng list (n = 40)

Kết quả chạy `capacity_steps(40)` trên Python 3.11.0 (64-bit):

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---|---|---|
| 0 | 56 | — |
| 1 | 88 | +32 byte (4 ô con trỏ) |
| 5 | 120 | +32 byte (4 ô con trỏ) |
| 9 | 184 | +64 byte (8 ô con trỏ) |
| 17 | 248 | +64 byte (8 ô con trỏ) |
| 25 | 312 | +64 byte (8 ô con trỏ) |
| 33 | 376 | +64 byte (8 ô con trỏ) |

**Vì sao `append` tính trung bình vẫn nhanh ($O(1)$ amortized):**
Khi mảng bên trong đầy, CPython không chỉ xin thêm đúng 1 ô nhớ mà **cấp phát dư (over-allocation)** theo tỉ lệ kích thước hiện tại (mỗi ô 8 byte trên hệ thống 64-bit, bước nhảy tăng dần từ 4 lên 8 ô rồi tỉ lệ thuận với độ dài list). Nhờ có vùng đệm trống ở cuối, phần lớn các lần `append` chỉ việc ghi thẳng con trỏ vào ô trống kế tiếp trong $O(1)$ mà không cần cấp phát lại. Chỉ rất ít lần đầy hẳn mới phải xin vùng nhớ mới và sao chép danh sách con trỏ hiện có; khi chia đều chi phí sao chép ít ỏi đó cho toàn bộ chuỗi `append`, chi phí trung bình mỗi lần `append` vẫn là hằng số $O(1)$.
