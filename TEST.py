students = [
    {"id": "SV001", "name": "Nguyen Van A", "Toán": 8.5, "Lý": 7.0, "Hóa": 9.0, "GPA": 8.17, "Xếp hạng": "Giỏi"},
    {"id": "SV002", "name": "Tran Thi B", "Toán": 6.5, "Lý": 5.5, "Hóa": 7.0, "GPA": 6.33, "Xếp hạng": "Trung bình"},
    {"id": "SV003", "name": "Le Van C", "Toán": 4.0, "Lý": 4.5, "Hóa": 3.5, "GPA": 4.00, "Xếp hạng": "Yếu"}
]

def show_students(students_list):
    if not students_list:
        print("\n[Thông báo]: Hệ thống dữ liệu sinh viên hiện tại trống.")
        return
        
    print("\n" + "="*95)
    print(f"{'MÃ SV':<10}{'HỌ VÀ TÊN':<25}{'TOÁN':>8}{'LÝ':>8}{'HÓA':>8}{'ĐIỂM TB':>12}{'XẾP LOẠI':>14}")
    print("="*95)
    for sv in students_list:
        print(f"{sv['id']:<10}{sv['name']:<25}{sv['Toán']:>8.1f}{sv['Lý']:>8.1f}{sv['Hóa']:>8.1f}{sv['GPA']:>12.2f}{sv['Xếp hạng']:>14}")
    print("="*95)
def check_rank(GPA):
   if GPA < 5.0:
        return "Yếu"
   elif GPA < 7.0:
        return "Trung bình"
   elif GPA < 8.0:
        return "Khá"
   else:
        return "Giỏi"
def delete_student(students_list):
    print("\n--- XÓA SINH VIÊN ---")
    if not students_list:
        print("Hệ thống trống, không có sinh viên để xóa.")
        return students_list
        
    search_id = input("Nhập mã sinh viên muốn xóa: ").strip()
    
    target_sv = None
    for sv in students_list:
        if sv["id"].upper() == search_id.upper():
            target_sv = sv
            break
            
    if target_sv is None:
        print("Không tìm thấy mã sinh viên cần xóa.")
        return students_list
        
    confirm = input(f"Bạn có chắc muốn xóa sinh viên {target_sv['name']}? (Y/N): ").strip().upper()
    if confirm == "Y":
        students_list.remove(target_sv)
        print(f"Đã xóa hoàn toàn sinh viên {search_id.upper()} khỏi hệ thống.")
    else:
        print("Đã hủy thao tác xóa.")
    return students_list
def create_student(students_list):
    print("\n--- TIẾP NHẬN SINH VIÊN MỚI ---")
    
    while True:
        sv_id = input("Nhập mã sinh viên: ").strip()
        if not sv_id:
            print("Mã sinh viên không được để trống!")
            continue
            
        duplicate = False
        for sv in students_list:
            if sv["id"].upper() == sv_id.upper():
                duplicate = True
                break
                
        if duplicate:
            print("Mã sinh viên này đã tồn tại trên hệ thống!")
            return students_list
        break
        
    while True:
        sv_name = input("Nhập họ và tên sinh viên: ").strip()
        if sv_name:
            break
        print("Họ và tên không được để trống!")
        
    while True:
        toan_in = input("Nhập điểm môn Toán (0-10): ").strip()
        try:
            d_toan = float(toan_in)
            if d_toan < 0 or d_toan > 10:
                print("Điểm số phải nằm trong khoảng từ 0 đến 10!")
                continue
            break
        except ValueError:
            print("Định dạng không hợp lệ! Điểm số phải là số.")
            
    while True:
        ly_in = input("Nhập điểm môn Lý (0-10): ").strip()
        try:
            d_ly = float(ly_in)
            if d_ly < 0 or d_ly > 10:
                print("Điểm số phải nằm trong khoảng từ 0 đến 10!")
                continue
            break
        except ValueError:
            print("Định dạng không hợp lệ! Điểm số phải là số.")
            
    while True:
        hoa_in = input("Nhập điểm môn Hóa (0-10): ").strip()
        try:
            d_hoa = float(hoa_in)
            if d_hoa < 0 or d_hoa > 10:
                print("Điểm số phải nằm trong khoảng từ 0 đến 10!")
                continue
            break
        except ValueError:
            print("Định dạng không hợp lệ! Điểm số phải là số.")
            
    d_gpa = (d_toan + d_ly + d_hoa) / 3
    d_rank = check_rank(d_gpa)
        
    new_student = {
        "id": sv_id.upper(),
        "name": sv_name,
        "Toán": d_toan,
        "Lý": d_ly,
        "Hóa": d_hoa,
        "GPA": d_gpa,
        "Xếp hạng": d_rank
    }
    students_list.append(new_student)
    print(f"Đã thêm sinh viên {sv_id.upper()} vào trong hệ thống.")
    return students_list
while True:
    choice=input('''
1.Hiển thị danh sách sinh viên
2.Tiếp nhận sinh viên
3.Cập nhật kết quả học tập
4.Xoá sinh viên
5.Tìm kiếm sinh viên
6.Thống kê điểm TB
7.Phân loại học lực
8.Thoát
Mời nhập lựa chọn(1 - 8):''')
    match choice:
        case '1':
          show_students(students)
        case '2':
          create_student(students)
        case '3':
          pass
        case '4':
          delete_student(students)
        case '5':
          pass
        case '6':
          pass
        case '7':
          pass
        case '8':
          print('Thoát chương trình')
          break
        case _:
          print('Lựa chọn không hợp lệ!Mời chọn lại(1 - 8)')
    
     