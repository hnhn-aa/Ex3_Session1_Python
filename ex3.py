print("=== HỆ THỐNG TIẾP NHẬN BỆNH NHÂN (CLI) ===")

# Tiếp nhận dữ liệu đầu vào và làm sạch khoảng trắng thừa bằng
patient_name = input("Nhập họ và tên bệnh nhân: ")
medical_id = input("Nhập mã bệnh án (Ví dụ: BN1024): ")
department = input("Nhập Khoa/Phòng khám chỉ định: ")

print("=== PHIẾU KHÁM BỆNH ĐIỆN TỬ ===")

# Định dạng đầu ra theo đúng khuôn mẫu chuẩn của phòng khám sử dụng
electronic_ticket = f"Bệnh nhân: [{patient_name}] - Mã BA: [{medical_id}] - Chuyển tới: [{department}]"

# Hiển thị phiếu khám
print(electronic_ticket)
