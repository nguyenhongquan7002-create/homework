5
a = int(input("Nhập số a: "))
b = int(input("Nhập số b: "))
if a % b == 0:
    result = a // b
else:
    result = a // b + 1
print("Kết quả làm tròn lên:", result)