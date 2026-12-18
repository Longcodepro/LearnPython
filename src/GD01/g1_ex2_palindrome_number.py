# SỐ ĐỐI XỨNG
"""
Đề: Nhập số nguyên x (có thể âm, có số 0 ở cuối như 120, hoặc rất lớn). 
Kiểm tra x có phải số đối xứng (Palindrome) không, in True hoặc False.

Ràng buộc: Không chuyển x sang str.
Thử thách thêm: Chỉ đảo ngược một nửa số x (dùng % 10 và // 10) thay vì đảo cả số. 
(Nhớ xử lý bẫy số âm và số kết thúc bằng 0 như 10!).
"""

x=int(input("Nhập vào số nguyên x: "))
isPalindrome=True
if x%10==0 or (x<0 and x!=0):
    isPalindrome=False

if isPalindrome:
    halfx=0
    while x>halfx:
        print(f"{x=} | {halfx=}")
        halfx = halfx*10 + (x%10)
        x//=10
        print(f"{x=} | {halfx=}")

    isPalindrome= (x == halfx) or (x == halfx//10)

print(f"{isPalindrome}")