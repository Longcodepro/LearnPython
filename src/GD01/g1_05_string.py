# String
print("Trong python chuỗi là bất biến, không thể sửa trực tiếp từng kí tự trong chuỗi được")
a="Hello world"
# a[1]="a" => báo lỗi 
print(f"Index a: {hex(id(a))}")
print(a)

# 1. Các hàm như upper và replace khi trả về là một chuỗi mới
print("=====1=====")
a=a.upper()
print(f"Index a: {hex(id(a))}")
print(a)

a=a.replace("HELLO", "Hi")
print(f"Index a: {hex(id(a))}")
print(a)

"Có thể so sánh vi trí để thấy rằng không thể "
"sửa được các kí tự, các hàm trả về hẳn một giá trị"
"mới trên HEAP"

# 2. Chỉ số âm và cắt chuỗi (Slicing)
print("=====2=====")
"Cú pháp của Slicing là: s[start:stop:step]"
s="python"
print(f"Before: {s} -> After: s[::2] = {s[::2]}") # nhảy 2 bước => "pto"
print(f"Before: {s} -> After: s[2::] = {s[2::]}") # bắt đầu từ 2 đến hết => "thon"
print(f"Before: {s} -> After: s[:-2:] = {s[:-2:]}") # từ đầu đến vị trí thứ 2 từ dưới lên => "pyth"
print(f"Before: {s} -> After: s[::-1] = {s[::-1]}") # step âm sẽ nhảy ngược => "nohtyp"
print(f"Before: {s} -> After: s[::-2] = {s[::-2]}") # => "nhy"
print(f"Before: {s} -> After: s[:2] = {s[:2]}") # từ đầu đến index 1 => "py"

# 3. Các hàm thông dụng
# 3.1 Làm sạch, tách và nối chuỗi
print("=====3.1=====")

# 3.1.1. strip(): mặc định cắt khoảng trắng dư thừa ở hai đầu
print("=====3.1.1=====")
s="   python     "
print(f"Before: {s} -> After: s.strip()= {s.strip()}")

s="####python@@@@@"
print(f"Before: {s} -> After: s.strip(\"#\", \"@\")= {s.strip("#@")}")

# 3.1.2. split(): cắt chuỗi (mặc định sẽ cắt theo khoảng trắng)
print("=====3.1.2=====")
s="Sai Gon University"
print(f"Before: {s} -> After: s.plit() = {s.split()}")
s="Long, An, Thien"
print(f"Before: {s} -> After: s.plit(\",\") = {s.split(",")}")

# 3.1.3. join(): ghép chuỗi 
print("=====3.1.3=====")
s="SaiGonUniversity"
print(f"Before: {s} -> After: \"-\".join(s) = {"-".join(s)}")

# 3.2. Tìm kiếm, đếm và thay thế 
print("=====3.2=====")
text="python is not fun beacause python is not easy"

# 3.2.1. find(): tìm kiếm
print("=====3.2.1=====")
print(f"\"fun\" in text = {"fun1" in text}")
print(f"text.find(\"fun\") = {text.find("fun")} ") # trả về index đầu tiên (nếu không thấy thì trả về -1)

# 3.2.2. count(): đếm số lần xuất hiện
print("=====3.2.2=====")
print(f"text.count(\"fun\") = {text.count("fun")}")

# 3.2.3. replace(): thực hiện thay thế
print("=====3.2.3=====")
print(f"Before: {text} -> After: {text.replace("python", "java")}") # thay thế toàn bộ "python" thành "java"
text="python is not fun beacause python is not easy"
print(f"Before: {text} -> After: {text.replace("python", "java", 1)}") # thay thế  "python" thành "java" chỉ một lần

# 3.2.4. Kiểm tra đầu chuỗi với cuối chuỗi
print("=====3.2.4=====")
url="https://......"
print(f"Đây có phải là đường link có bảo mật không ? {url.startswith("https")}")

file="data.py"
print(f"Kiểm tra đây có phải là file csv không ? {file.endswith("csv")}")

# 4. Biến đổi hoa/ thường
print("=====4=====")
text="hello World"
print(f"Before: {text} -> After: text.lower() = {text.lower()}")
print(f"Before: {text} -> After: text.upper() = {text.upper()}")
print(f"Before: {text} -> After: text.title() = {text.title()}")
print(f"Before: {text} -> After: text.capitalize() = {text.capitalize()}")

# 5. Kiểm tra loại kí tự
print("=====5=====")
print(f"Kiểm tra toàn số, \"123\".isdigit() = {"123".isdigit()}")
print(f"Kiểm tra toàn chữ (không có khoảng trắng), \"abc\".isalpha() = {"abc".isalpha()}")
print(f"Kiểm tra toàn chữ hoặc số, \"123abc\".isalnum() = {"123abc".isalnum()}")
print(f"Kiểm tra toàn khỏang trắng, \"    \".isspace() = {"  ".isspace()}")
print(f"Kiểm tra toàn chữ thường, \"hello word\".islower() = {"hello world".islower()}")
print(f"Kiểm tra toàn chữ hoa, \"HELLO WORLD\".isupper() = {"HELLO WORLD".isupper()}")

# 6. Đổi qua lại giữa các kí tự với bảng mã ASCII
print("=====6=====")
print(ord("a"))
print(ord("a") - ord("c"))
print(chr(65))
print(chr(ord("a")+2))