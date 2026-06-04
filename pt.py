from datetime import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient_by_id(records, input_id):
    for index, patient in enumerate(records):
        info = patient.split('-')
        if info[0] == input_id:
            return index
    return -1

def display_records(records):
    if records:
        print('--- DANH SÁCH BỆNH NHÂN --------------------------------------------------')
        for index , patient in enumerate(records):
            info = patient.split('-')
            print(f'{index + 1}. [{info[0]:<5}] {info[1]:<15} | Năm sinh: {info[2]:<4} | Chẩn đoán: {info[3]}')
        print('--------------------------------------------------------------------------')
    else:
        print('Hệ thống hiện chưa có hồ sơ nào.')

def add_patient(records):
    print('--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---')
    while True:
        new_id = input('Nhập mã bệnh nhân: ').strip().upper()
        if new_id == '':
            print('Mã bệnh nhân không được để trống!')
        elif find_patient_by_id(records, new_id) != -1:
            print('Mã bệnh nhân đã tồn tại!')
        else:
            break
    while True:
        new_name = input('Nhập tên bệnh nhân: ').strip().replace('-', ' ').title()
        if new_name == '':
            print('Tên bệnh nhân không được để trống!')
        else:
            break
    while True:
        new_birth = input('Nhập năm sinh: ')
        if not new_birth.isdigit():
            print('Năm sinh không hợp lệ, vui lòng nhập lại!')
        else:
            new_birth = int(new_birth)
            if new_birth < 1900:
                print('Năm sinh không hợp lệ, vui lòng nhập lại!')
            else:
                break
    while True:
        new_sick = input('Nhập chẩn đoán: ').strip().replace('-', ' ')
        if new_sick == '':
            print('Chẩn đoán không được để trống!')
        else:
            new_sick = new_sick[0].upper() + new_sick[1 - len(new_sick):].lower()
            break
    records.append(f'{new_id}-{new_name}-{new_birth}-{new_sick}')
    print('Thêm hồ sơ bệnh nhân thành công!')

def update_diagnosis(records):
    print('--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---')
    while True:
        find_id = input('Nhập mã bệnh nhân: ').strip().upper()
        if find_id == '':
            print('Mã bệnh nhân không được để trống!')
        else:
            break
    find_index = find_patient_by_id(records, find_id)
    if find_index == -1:
        print(f'Không tìm thấy bệnh nhân mang mã {find_id}!')
        return
    info = records[find_index].split('-')
    print(f'Tìm thấy bệnh nhân: {info[1]}')
    print(f'Chẩn đoán hiện tại: {info[3]}')
    while True:
        new_sick = input('Nhập chẩn đoán mới: ').strip().replace('-', ' ')
        if new_sick == '':
            print('Chẩn đoán không được để trống!')
        else:
            new_sick = new_sick[0].upper() + new_sick[1 - len(new_sick):].lower()
            break
    records[find_index] = f'{info[0]}-{info[1]}-{info[2]}-{new_sick}'
    print('Cập nhật chẩn đoán thành công!')

def generate_age_report(records):
    count_child = 0
    count_adult = 0
    count_elder = 0
    for patient in records:
        info = patient.split('-')
        age = datetime.now().year - int(info[2])
        if age < 16:
            count_child += 1
        elif age > 60:
            count_elder += 1
        else:
            count_adult += 1
    print('--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---')
    print(f'Trẻ em: {count_child} bệnh nhân')
    print(f'Trưởng thành: {count_adult} bệnh nhân')
    print(f'Người cao tuổi: {count_elder} bệnh nhân')
    print('--------------------------------------')

def main():
    while True:
        print()
        choice = input('''===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
================================================== 
Chọn chức năng (1-5): ''')
        match choice:
            case '1':
                display_records(patient_records)
            case '2':
                add_patient(patient_records)
            case '3':
                update_diagnosis(patient_records)
            case '4':
                generate_age_report(patient_records)
            case '5':
                print('Cảm ơn bác sĩ đã sử dụng hệ thống!')
                break
            case _:
                print('Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!')

main()