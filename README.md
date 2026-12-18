# LearnPython

Kho lưu trữ quá trình học **Python** bài bản (đối chiếu từ tư duy **C++ / Java**), hướng tới giải quyết bài toán thuật toán (**LeetCode**) và **Machine Learning**.

---

## Cấu trúc dự án

```text
LearnPython/
├── document/          # Tài liệu & giáo trình PDF tham khảo
├── src/
│   ├── GD01/          # Giai đoạn 1: Cú pháp, Biến, Bộ nhớ, Rẽ nhánh, Vòng lặp, Chuỗi & Bài tập
│   └── GD02/          # Giai đoạn 2: Cấu trúc dữ liệu (List, Set, Tuple, Dict)
├── tests/             # Kiểm thử
├── pyproject.toml     # Cấu hình dự án Python
└── README.md
```

---

## Lộ trình & Tiến độ

| Giai đoạn | Chủ đề chính | Trạng thái |
| :--- | :--- | :--- |
| **Giai đoạn 1** | Cú pháp, Biến, Mô hình Bộ nhớ, Rẽ nhánh, Vòng lặp & Chuỗi | Đang thực hành bài tập |
| **Giai đoạn 2** | `list`, `tuple`, `set`, `dict` & Comprehension | Chưa bắt đầu |
| **Giai đoạn 3** | Hàm, Module, Exception & Thư viện chuẩn | Chưa bắt đầu |
| **Giai đoạn 4** | OOP kiểu Python, Dunder Methods & Generator | Chưa bắt đầu |
| **Giai đoạn 5** | Vectorization (NumPy, Pandas) & ML cơ bản | Chưa bắt đầu |

---

## Nhật ký học tập thực tế

### Ngày 17/12/2026 — Giai đoạn 1: Biến, Bộ nhớ & Cú pháp cơ bản

| File | Chủ đề | Nội dung đã thực hành |
| :--- | :--- | :--- |
| [`src/GD01/g1_01_variables.py`](src/GD01/g1_01_variables.py) | Biến & Mô hình Bộ nhớ (`PyObject`) | - Kiểm tra kiểu (`type()`), địa chỉ vùng nhớ (`id()`, `hex(id())`) và số lượng tham chiếu (`sys.getrefcount()`).<br>- Đo kích thước object trên Heap bằng `sys.getsizeof()` (`int`, `float`, `str`, `list`).<br>- So sánh cơ chế lưu trữ: `int` có `ob_size` nên tự giãn rộng khi lưu số lớn (vd: `2_000_000_000`), còn `float` cố định `24 bytes`, có ngưỡng `sys.float_info.max` (vượt ngưỡng thành `inf`) và sai số dấu phẩy động (`0.1 + 0.2`). |
| [`src/GD01/g1_02_input_ouput.py`](src/GD01/g1_02_input_ouput.py) | Nhập & Xuất dữ liệu | - **Xuất:** Dùng `print()` với `sep`, `end`; dùng `f-string` để định dạng số thập phân (`:.2f`), ngăn cách hàng nghìn (`:,`), chuyển hệ nhị phân/thập lục phân (`:b`, `:x`), và debug nhanh (`f"{a=}"`).<br>- **Nhập:** `input()` luôn trả về `str`; ép kiểu `int()`, `float()`; nhập nhiều giá trị cùng lúc trên một dòng bằng `map(int, input().split())`. |
| [`src/GD01/g1_03_if_else.py`](src/GD01/g1_03_if_else.py) | Câu lệnh rẽ nhánh | - `if / elif / else`, toán tử logic (`and`, `or`, `not`) và so sánh bắc cầu (`8.5 <= score <= 10.0`).<br>- Quy tắc Truthy/Falsy (`""`, `0`, `0.0`, `None`, `[]`, `{}`, `set()`) kết hợp `.strip()`.<br>- Toán tử 3 ngôi (`a if cond else b`) và `match - case` (Python 3.10+, gộp nhánh bằng `|`, mặc định `case _:`). |
| [`src/GD01/g1_04_for_while.py`](src/GD01/g1_04_for_while.py) | Vòng lặp | - Vòng `for` kiểu `for-each`, duyệt theo chỉ số với `range(start, stop, step)` (gồm cả bước âm), và `enumerate()` để lấy đồng thời `index`, `value`.<br>- Vòng `while` kết hợp `break` (thay thế `do...while`) và cấu trúc `while ... else` (khối `else` chỉ chạy khi vòng lặp kết thúc bình thường, không bị ngắt bởi `break`). |

**Kiến thức Git đã thực hành (17/12):**
- Quản lý file bỏ qua qua `.gitignore` (bỏ theo dõi `/notes` khi đẩy lên GitHub).
- Xem lịch sử commit (`git log`), chỉnh sửa commit message ở local (`git commit --amend`, `git rebase -i`) và phân biệt trạng thái nhánh local với `origin` trên GitHub.

---

### Ngày 18/12/2026 — Giai đoạn 1: Chuỗi (`str`) & Bài tập tư duy thuật toán

| File | Chủ đề | Nội dung đã thực hành |
| :--- | :--- | :--- |
| [`src/GD01/g1_05_string.py`](src/GD01/g1_05_string.py) | Xử lý chuỗi (`str`) | - Kiểm chứng tính **bất biến (*immutable*)** của `str` qua địa chỉ `hex(id())`: `.upper()`, `.replace()` tạo object mới trên Heap.<br>- Chỉ số âm & **Slicing** `s[start:stop:step]` (bước dương/âm, đảo ngược chuỗi `s[::-1]`).<br>- Các nhóm hàm thông dụng: làm sạch/tách/nối (`.strip()`, `.split()`, `.join()`), tìm kiếm/đếm/thay thế (`in`, `.find()`, `.count()`, `.replace()`, `.startswith()`, `.endswith()`), biến đổi hoa/thường (`.lower()`, `.upper()`, `.title()`, `.capitalize()`), kiểm tra ký tự (`.isdigit()`, `.isalpha()`, `.isalnum()`, `.isspace()`, `.islower()`, `.isupper()`) và đổi mã ASCII (`ord()`, `chr()`). |
| [`src/GD01/g1_ex1_word_count.py`](src/GD01/g1_ex1_word_count.py) | Bài tập 1: Đếm từ (State Machine) | - Đếm số từ trong chuỗi có nhiều khoảng trắng thừa ở đầu/cuối/giữa **không dùng** `.split()`, `.strip()`, `len()`.<br>- Duyệt từng ký tự bằng `for` kết hợp biến cờ trạng thái `flag` và xử lý từ cuối cùng sau vòng lặp. |
| [`src/GD01/g1_ex2_palindrome_number.py`](src/GD01/g1_ex2_palindrome_number.py) | Bài tập 2: Số đối xứng (LeetCode #9) | - Kiểm tra số nguyên đối xứng **không chuyển sang `str`**, dùng `% 10` và `// 10` đảo ngược **một nửa** số (`while x > halfx:`).<br>- Đối chiếu cả trường hợp số chữ số chẵn (`x == halfx`) và lẻ (`x == halfx // 10`), kèm kiểm tra số âm và số tận cùng `0`. |

**Kiến thức Git đã thực hành (18/12):**
- Bỏ staged file với `git restore --staged` / `git reset`.
- Xử lý merge conflict trên `README.md` và đồng bộ 2 nhánh `GD01` $\leftrightarrow$ `main`.

---

## Cách chạy file thực hành

Chạy trực tiếp từng bài bằng Python 3.10+ (cần `3.10+` cho cú pháp `match - case`):

```bash
python src/GD01/g1_01_variables.py
python src/GD01/g1_02_input_ouput.py
python src/GD01/g1_03_if_else.py
python src/GD01/g1_04_for_while.py
python src/GD01/g1_05_string.py
python src/GD01/g1_ex1_word_count.py
python src/GD01/g1_ex2_palindrome_number.py
```
