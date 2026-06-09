"""

phan tich va thiet ke giai phap: he thong quan ly benh nhan noi tru rikkei


MO TAI BAI TOAN:
Xay dung he thong quan ly benh nhan noi tru voi cac chuc nang:
 Them benh nhan moi (Ma, Ten, So tuoi, Gioi tinh, Chan doan, Ngay vao vien).
 Hien thi danh sach benh nhan.
 Tim kiem benh nhan theo ma hoac ten.
 Cap nhat thong tin benh nhan.
 Xoa benh nhan khoi he thong.
 Thong ke so luong benh nhan theo gioi tinh hoac theo chuan doan.
 Sap xep danh sach theo tuoi hoac ten.

1. CAU TRUC DU LIEU (DATA STRUCTURE)

 Du lieu chinh: patient_list (List of Lists)
   Moi phan tu la mot list: [Ma_BN, Ten_BN, So_Tuoi, Gioi_Tinh, Chan_Doan, Ngay_Vao_Vien]
   Vi du: ["BN001", "Nguyen Van A", 45, "Nam", "Viem Phoi", "10/06/2026"]

2. YEU CAU CHUC NANG (FUNCTIONAL REQUIREMENTS)

 Input/Output:
   Nhap du lieu tu ban phim voi kiem tra loi (so tuoi la so, gioi tinh la Nam/Nu, ngay thang dung dinh dang).
   Hien thi du lieu du dang bang (table) de doc de dung.
 Xu ly du lieu:
   Tim kiem: Khong phan biet hoa thuong.
   Thong ke: Dem so luong benh nhan theo tieu chuan.
   Sap xep: Su dung ham sorted() hoac list.sort() voi key de sap xep.
 Quyen han:
   Ma benh nhan la duy nhat (check trung ma khi them).

3. PHAN TICH CHUC NANG CHI TIET (FUNCTION SPECIFICATION)


A. HAM HELPER: validate_date(date_str: str) > bool
    Input: Chuoi ngay thang (DD/MM/YYYY).
    Logic: Kiem tra dinh dang va gia tri hop le (ngay < 31, thang < 12).
    Output: True/False.

B. CHUC NANG: add_patient(patient_list) > None
    Input: Danh sach benh nhan.
    Logic:
     1. Nhap Ma, Ten, So tuoi, Gioi tinh, Chan doan, Ngay vao vien.
     2. Kiem tra trung Ma.
     3. Kiem tra so tuoi > 0, gioi tinh hop le, ngay hop le.
     4. Chuan hoa du lieu (Ten title, Gioi tinh capitalize).
     5. Them vao list.

C. CHUC NANG: display_all_patients(patient_list) > None
    Input: Danh sach benh nhan.
    Logic: In bang voi cac cot: Ma, Ten, Tuoi, GT, Benh, Ngay.
    Output: In ra man hinh.

D. CHUC NANG: search_patient(patient_list) > None
    Input: Danh sach benh nhan.
    Logic:
     1. Nhap tu khoa (ma hoac ten).
     2. Lap qua danh sach, kiem tra neu tu khoa nam trong ma hoac ten (lower).
     3. In ket qua tim thay.

E. CHUC NANG: update_patient(patient_list) > None
    Input: Danh sach benh nhan.
    Logic:
     1. Nhap Ma benh nhan can sua.
     2. Tim benh nhan.
     3. Neu ton tai: cho phep sua Ten, Tuoi, GT, Benh, Ngay.
     4. Cap nhat lai danh sach.

F. CHUC NANG: delete_patient(patient_list) > None
    Input: Danh sach benh nhan.
    Logic:
     1. Nhap Ma benh nhan can xoa.
     2. Tim va xoa bang .remove() hoac pop().

G. CHUC NANG: statistics(patient_list) > None
    Input: Danh sach benh nhan.
    Logic:
     1. Dem so luong Nam/Nu.
     2. Dem so luong benh nhan theo tng loai benh (sua dung).
     3. In ket qua thong ke.

H. CHUC NANG: sort_patients(patient_list) > None
    Input: Danh sach benh nhan.
    Logic:
     1. Chon tieu chuan sap xep (Ten hoac Tuoi).
     2. Su dung sorted() voi key de sap xep.
     3. In ket qua sap xep.

4. XU LY CAC TRUONG HOP BIEN (EDGE CASES)

 Danh sach trong: Hien thong bao "Khong co du lieu".
 Nhap sai dinh dang: Vong lap while de nhap lai cho den khi dung.
 Ma khong ton tai: Bao loi va khong lam loi he thong.
 Ten benh nhan co dau '' hoac khoang trang: Chuan hoa bang .title() va .strip().

"""

import datetime

def validate_date(date_str):
    """
    Kiem tra dinh dang ngay thang DD/MM/YYYY va gia tri hop le.
    """
    try:
        day, month, year = map(int, date_str.split('/'))
        if day < 1 or day > 31 or month < 1 or month > 12 or year < 1900:
            return False
        # Kiem tra ngay hop le theo thang (don gian hoa)
        if month in [4, 6, 9, 11] and day > 30:
            return False
        if month == 2:
            if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                if day > 29: return False
            else:
                if day > 28: return False
        return True
    except:
        return False

def add_patient(patient_list):
    """
    Them benh nhan moi.
    """
    print("\n----- THEM BENH NHAN MOI -----")
    
    # Nhap Ma
    while True:
        p_id = input("Nhap ma benh nhan (VD: BN001): ").strip().upper()
        if not p_id:
            print("Ma khong duoc de trong!")
            continue
        # Kiem tra trung
        if any(p == p_id for p in patient_list):
            print("Ma da ton tai, vui long nhap lai!")
            continue
        break

    # Nhap Ten
    while True:
        p_name = input("Nhap ten benh nhan: ").strip()
        if not p_name:
            print("Ten khong duoc de trong!")
            continue
        p_name = p_name.title()
        break

    # Nhap So tuoi
    while True:
        age_str = input("Nhap so tuoi: ").strip()
        if not age_str.isdigit():
            print("So tuoi phai la so nguyen duong!")
            continue
        p_age = int(age_str)
        if p_age <= 0 or p_age > 150:
            print("So tuoi khong hop le!")
            continue
        break

    # Nhap Gioi tinh
    while True:
        p_gender = input("Nhap gioi tinh (Nam/Nu): ").strip()
        if p_gender.lower() not in ['nam', 'nu']:
            print("Gioi tinh phai la 'Nam' hoac 'Nu'!")
            continue
        p_gender = p_gender.capitalize()
        break

    # Nhap Chan doan
    while True:
        p_diag = input("Nhap chan doan: ").strip()
        if not p_diag:
            print("Chan doan khong duoc de trong!")
            continue
        p_diag = p_diag.capitalize()
        break

    # Nhap Ngay vao vien
    while True:
        p_date = input("Nhap ngay vao vien (DD/MM/YYYY): ").strip()
        if not validate_date(p_date):
            print("Ngay khong hop le, vui long nhap DD/MM/YYYY!")
            continue
        break

    # Them vao danh sach
    new_patient = [p_id, p_name, p_age, p_gender, p_diag, p_date]
    patient_list.append(new_patient)
    print(f"Da them thanh cong benh nhan {p_id}!")

def display_all_patients(patient_list):
    """
    Hien thi danh sach benh nhan du dang bang.
    """
    print("\n----- DANH SACH BENH NHAN NOI TRU -----")
    if not patient_list:
        print("Khong co benh nhan nao.")
        return
    
    # In header
    print(f"{'Ma':<10} {'Ten':<25} {'Tuoi':<6} {'GT':<6} {'Chan Doan':<20} {'Ngay Vao Vien':<15}")
    print("-" * 85)
    
    for p in patient_list:
        print(f"{p:<10} {p:<25} {p:<6} {p:<6} {p:<20} {p:<15}")

def search_patient(patient_list):
    """
    Tim kiem benh nhan theo ma hoac ten.
    """
    print("\n----- TIM KIEM BENH NHAN -----")
    keyword = input("Nhap Ma hoac Ten can tim: ").strip().lower()
    if not keyword:
        print("Khong duoc de trong!")
        return

    results = [p for p in patient_list if keyword in p.lower() or keyword in p.lower()]
    
    if not results:
        print("Khong tim thay benh nhan nao.")
    else:
        print(f"\nTim thay {len(results)} benh nhan:")
        for p in results:
            print(f"Ma: {p}, Ten: {p}, Chan doan: {p}")

def update_patient(patient_list):
    """
    Cap nhat thong tin benh nhan.
    """
    print("\n----- CAP NHAT BENH NHAN -----")
    p_id = input("Nhap Ma benh nhan can cap nhat: ").strip().upper()
    
    index = -1
    for i, p in enumerate(patient_list):
        if p == p_id:
            index = i
            break
    
    if index == -1:
        print("Khong tim thay benh nhan!")
        return

    print(f"Thong tin hien tai: {patient_list[index]}")
    print("Nhap 'X' de giu nguoi cu, hoac nhap gia tri moi.")

    # Nhap Ten
    name = input("Ten moi (hoac 'X'): ").strip()
    if name.lower() != 'x':
        patient_list[index] = name.title()

    # Nhap Tuoi
    age = input("So tuoi moi (hoac 'X'): ").strip()
    if age.lower() != 'x':
        if age.isdigit():
            patient_list[index] = int(age)

    # Nhap Gioi tinh
    gender = input("Gioi tinh moi (hoac 'X'): ").strip()
    if gender.lower() != 'x':
        if gender.lower() in ['nam', 'nu']:
            patient_list[index] = gender.capitalize()

    # Nhap Chan doan
    diag = input("Chan doan moi (hoac 'X'): ").strip()
    if diag.lower() != 'x':
        patient_list[index] = diag.capitalize()

    # Nhap Ngay
    date = input("Ngay moi (hoac 'X'): ").strip()
    if date.lower() != 'x':
        if validate_date(date):
            patient_list[index] = date
        else:
            print("Ngay khong hop le, khong cap nhat ngay.")

    print("Cap nhat thanh cong!")

def delete_patient(patient_list):
    """
    Xoa benh nhan.
    """
    print("\n----- XOA BENH NHAN -----")
    p_id = input("Nhap Ma benh nhan can xoa: ").strip().upper()
    
    index = -1
    for i, p in enumerate(patient_list):
        if p == p_id:
            index = i
            break
    
    if index == -1:
        print("Khong tim thay benh nhan!")
        return

    confirm = input(f"Ban co chac chan xoa benh nhan {p_id}? (C/K): ").strip().lower()
    if confirm == 'c':
        patient_list.pop(index)
        print("Da xoa benh nhan.")
    else:
        print("Huy thao tac.")

def statistics(patient_list):
    """
    Thong ke benh nhan theo gioi tinh va chan doan.
    """
    print("\n----- THONG KE BENH NHAN -----")
    if not patient_list:
        print("Khong co du lieu.")
        return

    # Thong ke Gioi tinh
    nam = sum(1 for p in patient_list if p == 'Nam')
    nu = sum(1 for p in patient_list if p == 'Nu')
    print(f"So benh nhan Nam: {nam}")
    print(f"So benh nhan Nu: {nu}")

    # Thong ke Chan doan
    diag_count = {}
    for p in patient_list:
        diag = p
        diag_count[diag] = diag_count.get(diag, 0) + 1
    
    print("\nThong ke theo Chan doan:")
    for diag, count in sorted(diag_count.items()):
        print(f"- {diag}: {count} benh nhan")

def sort_patients(patient_list):
    """
    Sap xep danh sach benh nhan.
    """
    print("\n----- SAP XEP BENH NHAN -----")
    print("1. Sap xep theo Ten")
    print("2. Sap xep theo So tuoi")
    choice = input("Chon phuong phap sap xep (1-2): ").strip()
    
    if choice == '1':
        # Sap xep theo Ten (index 1)
        sorted_list = sorted(patient_list, key=lambda x: x)
        print("\nDanh sach sap xep theo Ten:")
    elif choice == '2':
        # Sap xep theo Tuoi (index 2)
        sorted_list = sorted(patient_list, key=lambda x: x)
        print("\nDanh sach sap xep theo So tuoi:")
    else:
        print("Lua chon khong hop le.")
        return

    display_all_patients(sorted_list)

def main():
    """
    Ham chinh dieu khien he thong.
    """
    # Du lieu mau
    patients = [
        ["BN001", "Nguyen Van A", 45, "Nam", "Viem Phoi", "10/06/2026"],
        ["BN002", "Tran Thi B", 32, "Nu", "Sot Xuat Huyet", "11/06/2026"],
        ["BN003", "Le Van C", 60, "Nam", "Dau Da Day", "12/06/2026"]
    ]

    while True:
        print("\n===== HE THONG QUAN LY BENH NHAN NOI TRU RIKKEI =====")
        print("1. Them benh nhan moi")
        print("2. Hien thi danh sach benh nhan")
        print("3. Tim kiem benh nhan")
        print("4. Cap nhat thong tin benh nhan")
        print("5. Xoa benh nhan")
        print("6. Thong ke")
        print("7. Sap xep danh sach")
        print("8. Thoat")
        print("====================================================")
        
        choice = input("Nhap lua chon: ").strip()
        
        if choice == '1':
            add_patient(patients)
        elif choice == '2':
            display_all_patients(patients)
        elif choice == '3':
            search_patient(patients)
        elif choice == '4':
            update_patient(patients)
        elif choice == '5':
            delete_patient(patients)
        elif choice == '6':
            statistics(patients)
        elif choice == '7':
            sort_patients(patients)
        elif choice == '8':
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Tạm biệt!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng nhập lại.")

if __name__ == "__main__":
    main()