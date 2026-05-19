print("-- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN --")
name_patient = input("Nhập tên bệnh nhân: ")
weight = float(input("Nhập cân nặng bệnh nhân (kg): "))
print("\n-- KIỂM TRA DỮ LIỆU LƯU TRỮ --")
print("Bệnh nhân:", name_patient)
print("Cân nặng đã nhập:", weight, "kg")
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là:", type(weight))


# Lỗi do input() mặc định trả về kiểu str.
# Cân nặng cần lưu dưới dạng số nên phải dùng float().
# Nếu không chuyển kiểu dữ liệu sẽ gây sai khi tính toán y khoa.