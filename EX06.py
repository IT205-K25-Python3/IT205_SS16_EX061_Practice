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

def validate_date(date_str):
    """Kiểm tra định dạng ngày DD/MM/YYYY."""
    try:
        day, month, year = map(int, date_str.split('/'))
        if 1 <= month <= 12 and 1 <= day <= 31 and year >= 2026:
            return True
        return False
    except:
        return False

def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    p_id = input("Nhập mã túi máu mới: ").strip().upper()
    if not p_id:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    if any(p_id in bag for bag in inventory):
        print("Lỗi: Mã túi máu đã tồn tại!")
        return

    donor = input("Nhập tên người hiến: ").strip()
    if not donor:
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_group = input("Nhập nhóm máu: ").strip().upper()
    volume = input("Nhập thể tích (ml): ").strip()
    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    if not validate_date(expiry):
        print("Lỗi: Ngày không hợp lệ!")
        return

    # Lưu dưới dạng chuỗi nối nhau
    new_bag = f"{p_id}|{donor}|{blood_group}|{volume}|{expiry}"
    inventory.append(new_bag)
    print(f"Thành công: Đã nhập túi máu {p_id} vào kho!")

def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    p_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if not p_id:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for i, bag in enumerate(inventory):
        if bag.startswith(p_id + "|"):
            new_date = input("Nhập ngày hết hạn mới: ").strip()
            if validate_date(new_date):
                parts = bag.split('|')
                parts[4] = new_date
                inventory[i] = "|".join(parts)
                print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {p_id}!")
                return
            else:
                print("Lỗi: Ngày mới không hợp lệ!")
                return
    print(f"Lỗi: Không tìm thấy túi máu {p_id} trong kho!")

def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    p_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if not p_id:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for i, bag in enumerate(inventory):
        if bag.startswith(p_id + "|"):
            inventory.pop(i)
            print(f"Thành công: Đã xuất túi máu {p_id} khỏi kho!")
            return
    print(f"Lỗi: Không tìm thấy túi máu {p_id} trong kho!")

def main():
    # Danh sách các chuỗi (theo yêu cầu)
    inventory = ["BL001|Nguyen Van A|O+|250|10/06/2026", "BL002|Tran Thi B|A+|300|12/06/2026"]
    
    while True:
        print("\n===== QUẢN LÝ KHO MÁU =====")
        print("1. Hiển thị kho máu")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == '1':
            print("\n--- DANH SÁCH TÚI MÁU ---")
            for bag in inventory: print(bag.replace('|', ' | '))
        elif choice == '2': add_blood_bag(inventory)
        elif choice == '3': update_expiry(inventory)
        elif choice == '4': remove_blood_bag(inventory)
        elif choice == '5':
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    main()