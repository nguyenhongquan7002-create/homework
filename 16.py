16
a = float(input("Nhập số thực: "))
xuong = int(a // 1)
if a == xuong:
    len = xuong
else:
    len = xuong + 1
if a - xuong < 0.5:
    nguyen = xuong
else:
    nguyen = xuong + 1
print("Xuống:", xuong)
print("Lên:", len)
print("Nguyên:", nguyen)