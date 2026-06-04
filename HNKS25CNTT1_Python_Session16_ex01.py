"""
Tại sao raw_diagnosis.strip() và raw_diagnosis.title() không làm thay đổi giá trị của raw_diagnosis?
        Trong Python, String là kiểu dữ liệu bất biến (Immutable). 
        Điều này có nghĩa là sau khi một chuỗi được tạo ra, 
        nội dung của nó không thể bị thay đổi trực tiếp.
extend() hoạt động như thế nào với String?
        extend() nhận vào một iterable (đối tượng có thể duyệt từng phần tử).

"""
patient_diagnoses = ["Sốt Xuất Huyết"]
def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    current_list.append(raw_diagnosis)
    return current_list
new_diagnosis = "  viEm phE QUan  "
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)