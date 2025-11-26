# -*- coding: utf-8 -*-

print(7 + 10)
print("Hello world")  # in ra dòng hello world

# Các phép toán
print(5 ** 5)
print(5 + 5)
print(3 - 2)
print(17 % 2)
print(1000 * 1.1 ** 15)

# Gán giá trị cho biến
x = 5
print(x)
y = x + 55
print(y)

# Tiếp
savings = 1000
factor = 1.1
res = savings * factor ** 15
print(res)

# Kiểu dữ liệu
desc = "Data science"
profitable = True
print(type(savings))
print(type(factor))
print(type(desc))
print(type(profitable))

# Chuyển đổi kiểu dữ liệu
pi = "3.1415926"
float_pi = float(pi)

ketqua = float_pi * res

print("Tiền gửi ngân hàng: " + str(ketqua) + " tuyệt vời")
