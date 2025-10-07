3
def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0
n = int(input("Nhập số nguyên n: "))
if is_power_of_two(n):
    print(n, "n là lũy thừa của 2")
else:
    print(n, "n không phải là lũy thừa của 2")