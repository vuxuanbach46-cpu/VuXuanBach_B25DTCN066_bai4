# input : medical_code(str) , temperature(float) , heart_rate(int)

# cách 1: để ép kiểu dữ liệu thì có thể ép khi nhập hoặc cách 2 : ép sau khi đã nhập vào biến .

#             | Số lượng bộ nhớ cần dùng | độ ngắn gọn của code | khả năng dễ debug
# cách 1      | it hơn                   | ngắn gọn hơn         | khó debug hơn
# cách 2      | nhiều hơn                | dài hơn              | dễ debug hơn

medical_code = input("Nhập mã bệnh án: ")
temperature = float(input("Nhập nhiệt độ cơ thể: "))
heart_rate = int(input("Nhập nhịp tim: "))

print("---- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ----")
print("Mã bệnh án: " + medical_code)
print("Nhiệt độ cơ thể: " + str(temperature) + " độ C")
print("=> kiểu dữ liệu hệ thống ghi nhận", type(temperature))
print("Nhịp tim: " + str(heart_rate) + " nhịp/phút")
print("=> kiểu dữ liệu hệ thống ghi nhận", type(heart_rate))
print("----------------------------------")
print("Thông báo dữ liệu hợp lệ . Màn hình Monitor đã sẵn sàng kết nối!")
