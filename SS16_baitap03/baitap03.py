patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display_patients(patient_list):
    if not patients:
        print("\nHiện không có bệnh nhân nào đang điều trị.\n")
    else:
        for index, patient in enumerate(patient_list, start=1 ):
            print(f"{index}. Mã: {patient[0]} | Tên: {patient[1]:<20} | Giới tính: {patient[2]:<5} | Bệnh: {patient[3]:<5}")

def validate_gender(gender_input):
    gender_input = gender_input.strip().lower()

    if gender_input == "nam" or gender_input == "nu":
        return True

    return False
    
def add_patient(patient_list):
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
  
    if not patient_id:
        print("Mã bệnh nhân không được để trống!\n")
        return
    
    for patien in patient_list:
        if patien[0] == patient_id:
            print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!\n")
            return
    
    
    patient_name = input("Nhập tên bệnh nhân: ").strip().title()

    if not patient_name:
        print("Tên bệnh nhân không được để trống!\n")
        return
    
    patient_gender = input("Nhập giới tính Nam/Nu: ")
    while not validate_gender(patient_gender):
        print("\n /////// Không có bê đê nha mại /////// \n")
        patient_gender = input("Nhập giới tính Nam/Nu: ").lower().strip()
            
    patient_diagnosis = input("Nhập chẩn đoán bệnh: ").capitalize()
    if not patient_diagnosis:
        print("Chẩn đoán bệnh không được để trống!\n")
        return

    new_patient_list = [patient_id, patient_name, patient_gender, patient_diagnosis]
    patient_list.append(new_patient_list)
    print("\nTiếp nhận bệnh nhân thành công!\n")

def find_patient_index(patient_list, patient_id):
    patient_id = patient_id.strip().upper()
    for index, patient in enumerate(patient_list):
        if patient[0] == patient_id:
            return index

    return -1
    

def update_diagnosis(patient_list):
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if not patient_id:
        print("Mã bệnh nhân không được để trống!")
        return
    
    patient_index = find_patient_index(patient_list, patient_id)

    if patient_index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return
    
    patient = patient_list[patient_index]
    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")

    new_diagnosis = input("Nhập chẩn đoán mới: ").strip().capitalize()

    if not new_diagnosis:
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient[3] = new_diagnosis

    print("Cập nhật chẩn đoán bệnh thành công!")
    


def search_by_disease(patient_list):
    keyword = input("Nhập từ khóa tên bệnh: ").strip().lower()
   
    if not keyword:
        print("\nTừ khóa tìm kiếm không được để trống!")
        return
   
    count = 0

    for index, disease in enumerate(patient_list, start= 1):
        if keyword in disease[3].lower():
            count += 1
            print(f"{index}. Mã: {disease[0]} | Tên: {disease[1]:<20} | Giới tính: {disease[2]:<5} | Bệnh: {disease[3]:<5}")
        

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")


    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")
    

while True:
    header = "===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI ====="
    footer = "=" * len(header)
    print(header)
    print("""1 .Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình""")
    print(footer)
    user_choice = input("Nhập lựa chọn của bạn: ")
    match user_choice:
        case "1":
            print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
            display_patients(patients)
        case "2":
            print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
           
            add_patient(patients)
        case "3":
            print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
            update_diagnosis(patients)
        case "4":
            print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
            print("Kết quả tìm kiếm: ")
            search_by_disease(patients)
        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue
    