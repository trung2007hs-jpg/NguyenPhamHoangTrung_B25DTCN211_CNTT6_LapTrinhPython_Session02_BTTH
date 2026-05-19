from datetime import datetime

patient_name = input("Nhập tên bệnh nhân: ")
try:
    birth_year = int(input("Nhập năm sinh: "))
    sick_days = int(input("Nhập số ngày bị bệnh: "))
    body_temperature = float(input("Nhập nhiệt độ cơ thể (): "))
    medical_fee = float(input("Nhập chi phí khám: "))
except:
    print("Dữ liệu nhập không hợp lệ")
    exit()

current_year = datetime.now().year

if patient_name == "":
    print("Tên không được để trống")
elif birth_year < 1900 or birth_year > current_year:
    print("Năm sinh không hợp lệ")
elif sick_days < 0:
    print("Số ngày bị bệnh không hợp lệ")
elif body_temperature < 30 or body_temperature > 45:
    print("Nhiệt độ không hợp lệ")
elif medical_fee <= 0:
    print("Chi phí khám không hợp lệ")
else:

    patient_age = current_year - birth_year

    extra_fee = medical_fee * 0.1

    total_fee = medical_fee + extra_fee

    if body_temperature > 38 and sick_days > 3:
        health_status = "Nguy hiểm"
    elif body_temperature > 38:
        health_status = "Sốt cao"
    elif body_temperature > 37.5:
        health_status = "Sốt nhẹ"

    else:
        health_status = "Bình thường"
    if health_status == "Nguy hiểm":
        if patient_age > 60:
            priority = "Cấp cứu"
        else:
            priority = "Ưu tiên cao"
    else:
        priority = "Bình thường"

    fee_level = "Cao" if total_fee > 500000 else "Thấp"


    print("\n--- KẾT QUẢ ---")
    print("Tên:", patient_name)
    print("Tuổi:", patient_age)
    print("Nhiệt độ:", body_temperature)
    print("Số ngày bệnh:", sick_days)

    print("Tình trạng:", health_status)
    print("Mức độ ưu tiên:", priority)

    print("Tổng chi phí:", total_fee)
    print("Mức chi phí:", fee_level)