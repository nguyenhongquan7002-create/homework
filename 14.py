14
a = float(input("Nhập hệ số a: "))
b = float(input("Nhập hệ số b: "))
if a == 0 and b == 0:
    print("Vô số nghiệm")
elif a == 0 and b != 0:
    print("Vô nghiệm")
else:
    x = -b / a
    print("Nghiệm x =", format(x, ".2f"))