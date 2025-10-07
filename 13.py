13
a = int(input("Nhập số kWh: "))
if a <= 50:
    tien = a * 1500
elif a <= 100:
    tien = 50 * 1500 + (a - 50) * 2000
else:
    tien = 50 * 1500 + 50 * 2000 + (a - 100) * 3000
print("Phí điện:", tien)