
patient_name = input("Nhập tên bệnh nhân: ")
birth_year = int(input("Nhập năm sinh (Ví dụ: 1995): "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
body_temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
base_fee = float(input("Nhập chi phí khám ban đầu (VNĐ): "))

current_year = 2026 

is_valid = True

if patient_name.strip() == "":
    print("\n Tên bệnh nhân không được để trống!")
    is_valid = False
elif birth_year < 1900 or birth_year > current_year:
    print(f"\n Năm sinh phải nằm trong khoảng từ 1900 đến {current_year}!")
    is_valid = False
elif sick_days < 0:
    print("\n Số ngày bị bệnh không được nhỏ hơn 0!")
    is_valid = False
elif body_temperature < 30.0 or body_temperature > 45.0:
    print("\n Nhiệt độ cơ thể không hợp lệ (Phải từ 30°C đến 45°C)!")
    is_valid = False
elif base_fee <= 0:
    print("\n Chi phí khám phải lớn hơn 0 VNĐ!")
    is_valid = False

if not is_valid:
    print("Hệ thống dừng xử lý do dữ liệu đầu vào không hợp lệ.")
    exit()


patient_age = current_year - birth_year
surcharge = base_fee * 0.10  
total_fee = base_fee + surcharge

if body_temperature > 38.0 and sick_days > 3:
    health_status = "Nguy hiểm"
elif body_temperature > 38.0:
    health_status = "Sốt cao"
elif body_temperature > 37.5:
    health_status = "Sốt nhẹ"
else:
    health_status = "Bình thường"


if health_status == "Nguy hiểm":
    if patient_age > 60:
        priority_level = "Cấp cứu"
    else:
        priority_level = "Ưu tiên cao"
else:
    priority_level = "Bình thường"

fee_rating = "Cao" if total_fee > 500000 else "Thấp"

print("          KẾT QUẢ          ")
print(f" Tên          : {patient_name}")
print(f" Tuổi         : {patient_age} tuổi (Năm sinh: {birth_year})")
print(f" Nhiệt độ     : {body_temperature}°C")
print(f" Số ngày bệnh : {sick_days} ngày")

print(f" TÌNH TRẠNG   : {health_status}")
print(f" MỨC ƯU TIÊN  : {priority_level}")

print(f" TỔNG CHI PHÍ : {total_fee:,.0f} VNĐ")
print(f" Đánh giá phí : [{fee_rating}]")