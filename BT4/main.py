
try:
    name = input("Nhập tên bệnh nhân: ")
    age = int(input("Nhập tuổi bệnh nhân: "))
    systolic_blood_pressure = int(input("Nhập huyết áp tâm thu (mmHg): "))
    blood_sugar = float(input("Nhập đường huyết (mg/dL): "))

    if age < 0 or systolic_blood_pressure < 0 or blood_sugar < 0:
        print("Dữ liệu nhập vào không hợp lệ")
    else:
            if age < 75 and 90 <= systolic_blood_pressure <= 140 and blood_sugar < 150:
                print(f"Bệnh nhân {name} Đủ Điều Kiện Phẩu Thuật!!")
            else:
                print(f"Từ Chối Phẩu Thuật cho Bệnh Nhân {name} !!! ")
except ValueError:
    print("Lỗi: Vui lòng nhập đúng định dạng số.")



