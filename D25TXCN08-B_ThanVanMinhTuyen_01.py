student_list = [
    {
        "id": "SV001",
        "name": "Nguyen Van A",
        "math_score": 8.5,
        "physics_score": 7.0,
        "chemistry_score": 9.0,
        "average_score": 8.17,
        "academic_rank": "Gioi"
    }
]

while True:
    print("\n====== STUDENT MANAGEMENT SYSTEM ======")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm mới sinh viên")
    print("3. Cập nhật thông tin sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách sinh viên")
    print("7. Thống kê điểm TB (Số lượng Giỏi/Khá/TB/Yếu)")
    print("8. Liệt kế sinh viên có điểm TB Cao nhất / Thấp nhất")
    print("9. Phân loại học lực sinh viên")
    print("10. Thoát chương trình")
    print("=======================================")
    
    choice_input = input("Mời bạn chọn chức năng (1-10): ").strip()
    
    if not choice_input.isdigit():
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 10!")
        continue
        
    choice = int(choice_input)
    if choice < 1 or choice > 10:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 10!")
        continue
        
    if choice == 1:
        if len(student_list) == 0:
            print("\nDanh sách phát hiện đang trống!")
        else:
            print("\n" + "="*80)
            print(f"{'DANH SÁCH SINH VIÊN HIỆN TẠI':^80}")
            print("="*80)
            print(f"{'STT':<4} | {'MÃ SV':<7} | {'HỌ VÀ TÊN':<20} | {'TOÁN':<5} | {'LÝ':<5} | {'HÓA':<5} | {'ĐIỂM TB':<7} | {'XẾP LOẠI'}")
            print("-"*80)
            
            for index, student in enumerate(student_list, start=1):
                print(f"{index:<4} | {student['id']:<7} | {student['name']:<20} | {student['math_score']:<5} | {student['physics_score']:<5} | {student['chemistry_score']:<5} | {student['average_score']:<7.2f} | {student['academic_rank']}")
            print("="*80)
            
    elif choice == 2:
        print("\n--- THÊM MỚI SINH VIÊN ---")
        input_id = input("Nhập mã sinh viên (Mã SV): ").strip().upper()
        if input_id == "":
            print("[Lỗi] Mã sinh viên không được để trống!")
            continue
            
        is_duplicate = False
        for student in student_list:
            if student["id"] == input_id:
                is_duplicate = True
                break
        if is_duplicate:
            print("[Lỗi] Mã sinh viên đã tồn tại trong hệ thống! Không thể thêm trùng.")
            continue
            
        input_name = input("Nhập họ và tên sinh viên: ").strip()
        student_name = " ".join(input_name.split()).title()
        
        math_str = input("Nhập điểm môn Toán: ").strip()
        physics_str = input("Nhập điểm môn Lý: ").strip()
        chemistry_str = input("Nhập điểm môn Hóa: ").strip()
        
        math_clean = math_str.replace(".", "", 1)
        physics_clean = physics_str.replace(".", "", 1)
        chemistry_clean = chemistry_str.replace(".", "", 1)
        
        if (not math_clean.isdigit()) or (not physics_clean.isdigit()) or (not chemistry_clean.isdigit()):
            print("[Lỗi] Điểm số phải là số và nằm trong khoảng từ 0 đến 10!")
            continue
            
        math_score = float(math_str)
        physics_score = float(physics_str)
        chemistry_score = float(chemistry_str)
        
        if (math_score < 0 or math_score > 10) or (physics_score < 0 or physics_score > 10) or (chemistry_score < 0 or chemistry_score > 10):
            print("[Lỗi] Điểm số phải nằm trong khoảng từ 0 đến 10!")
            continue
            
        average_score = (math_score + physics_score + chemistry_score) / 3
        
        if average_score < 5.0:
            academic_rank = "Yeu"
        elif average_score < 7.0:
            academic_rank = "TB"
        elif average_score < 8.0:
            academic_rank = "Kha"
        else:
            academic_rank = "Gioi"
            
        new_student = {
            "id": input_id,
            "name": student_name,
            "math_score": math_score,
            "physics_score": physics_score,
            "chemistry_score": chemistry_score,
            "average_score": round(average_score, 2),
            "academic_rank": academic_rank
        }
        
        student_list = student_list + [new_student]
        print(f"Thêm thành công sinh viên {student_name} vào hệ thống!")
        
    elif choice == 3:
        if len(student_list) == 0:
            print("\nDanh sách trống, không có sinh viên để cập nhật!")
            continue
            
        search_id = input("Nhập mã SV cần sửa thông tin: ").strip().upper()
        
        is_found = False
        found_index = -1
        for i in range(len(student_list)):
            if student_list[i]["id"] == search_id:
                is_found = True
                found_index = i
                break
                
        if not is_found:
            print("[Thông báo] Không tìm thấy mã sinh viên cần sửa.")
        else:
            print(f"-> Đang sửa thông tin cho sinh viên: {student_list[found_index]['name']}")
            new_name = input("Nhập tên mới (Bấm Enter để giữ nguyên): ").strip()
            math_str = input("Nhập điểm Toán mới: ").strip()
            physics_str = input("Nhập điểm Lý mới: ").strip()
            chemistry_str = input("Nhập điểm Hóa mới: ").strip()
            
            math_clean = math_str.replace(".", "", 1)
            physics_clean = physics_str.replace(".", "", 1)
            chemistry_clean = chemistry_str.replace(".", "", 1)
            
            if (not math_clean.isdigit()) or (not physics_clean.isdigit()) or (not chemistry_clean.isdigit()):
                print("[Lỗi] Điểm số nhập vào không hợp lệ! Hủy bỏ cập nhật.")
                continue
                
            math_score = float(math_str)
            physics_score = float(physics_str)
            chemistry_score = float(chemistry_str)
            
            if (math_score < 0 or math_score > 10) or (physics_score < 0 or physics_score > 10) or (chemistry_score < 0 or chemistry_score > 10):
                print("[Lỗi] Điểm số phải nằm trong khoảng từ 0 đến 10! Hủy bỏ cập nhật.")
                continue
                
            if new_name != "":
                student_list[found_index]["name"] = " ".join(new_name.split()).title()
                
            student_list[found_index]["math_score"] = math_score
            student_list[found_index]["physics_score"] = physics_score
            student_list[found_index]["chemistry_score"] = chemistry_score
            
            average_score = (math_score + physics_score + chemistry_score) / 3
            student_list[found_index]["average_score"] = round(average_score, 2)
            
            if average_score < 5.0:
                student_list[found_index]["academic_rank"] = "Yeu"
            elif average_score < 7.0:
                student_list[found_index]["academic_rank"] = "TB"
            elif average_score < 8.0:
                student_list[found_index]["academic_rank"] = "Kha"
            else:
                student_list[found_index]["academic_rank"] = "Gioi"
                
            print("Cập nhật thông tin và tính lại xếp loại học lực thành công!")
            
    elif choice == 4:
        if len(student_list) == 0:
            print("\nDanh sách trống, không có dữ liệu để xóa!")
            continue
            
        delete_id = input("Nhập mã SV muốn xóa: ").strip().upper()
        
        is_found = False
        found_index = -1
        for i in range(len(student_list)):
            if student_list[i]["id"] == delete_id:
                is_found = True
                found_index = i
                break
                
        if not is_found:
            print("[Thông báo] Không tìm thấy mã sinh viên cần xóa.")
        else:
            confirm = input(f"Bạn có chắc chắn muốn xóa sinh viên '{student_list[found_index]['name']}' không? (Y/N): ").strip().upper()
            if confirm == "Y":
                updated_list = []
                for i in range(len(student_list)):
                    if i != found_index:
                        updated_list = updated_list + [student_list[i]]
                student_list = updated_list
                print("Đã xóa sinh viên ra khỏi danh sách thành công.")
            else:
                print("Hủy bỏ thao tác xóa.")
                
    elif choice == 5:
        if len(student_list) == 0:
            print("\nDanh sách trống, không có dữ liệu để tìm kiếm!")
            continue
            
        keyword = input("Nhập Mã SV hoặc Tên sinh viên cần tìm: ").strip().lower()
        print("\n--- KẾT QUẢ TÌM KIẾM ---")
        match_count = 0
        
        for student in student_list:
            if (keyword in student["id"].lower()) or (keyword in student["name"].lower()):
                match_count = match_count + 1
                print(f"[{match_count}] Mã SV: {student['id']} | Tên: {student['name']} | Điểm TB: {student['average_score']:.2f} | Học lực: {student['academic_rank']}")
                
        if match_count == 0:
            print("Không tìm thấy sinh viên nào trùng khớp với từ khóa.")
            
    elif choice == 6:
        if len(student_list) == 0:
            print("\nDanh sách trống, không thể sắp xếp!")
            continue
            
        print("1. Sắp xếp theo Điểm TB giảm dần")
        print("2. Sắp xếp theo Tên tăng dần từ A-Z")
        sort_type = input("Nhập lựa chọn sắp xếp (1-2): ").strip()
        
        list_length = len(student_list)
        if sort_type == "1":
            for i in range(list_length):
                for j in range(0, list_length - i - 1):
                    if student_list[j]["average_score"] < student_list[j + 1]["average_score"]:
                        temp = student_list[j]
                        student_list[j] = student_list[j + 1]
                        student_list[j + 1] = temp
            print("Đã sắp xếp danh sách theo điểm trung bình giảm dần thành công. Chọn Chức năng 1 để xem bảng.")
        elif sort_type == "2":
            for i in range(list_length):
                for j in range(0, list_length - i - 1):
                    if student_list[j]["name"] > student_list[j + 1]["name"]:
                        temp = student_list[j]
                        student_list[j] = student_list[j + 1]
                        student_list[j + 1] = temp
            print("Đã sắp xếp danh sách theo tên tăng dần từ A-Z thành công. Chọn Chức năng 1 để xem bảng.")
        else:
            print("Lựa chọn kiểu sắp xếp không hợp lệ!")
            
    elif choice == 7:
        excellent_count = 0
        good_count = 0
        average_count = 0
        weak_count = 0
        
        for student in student_list:
            if student["academic_rank"] == "Gioi":
                excellent_count = excellent_count + 1
            elif student["academic_rank"] == "Kha":
                good_count = good_count + 1
            elif student["academic_rank"] == "TB":
                average_count = average_count + 1
            elif student["academic_rank"] == "Yeu":
                weak_count = weak_count + 1
                
        print("\n--- THỐNG KÊ HỌC LỰC CỦA TOÀN BỘ DANH SÁCH ---")
        print(f"- Số lượng sinh viên Giỏi : {excellent_count}")
        print(f"- Số lượng sinh viên Khá  : {good_count}")
        print(f"- Số lượng sinh viên TB   : {average_count}")
        print(f"- Số lượng sinh viên Yếu  : {weak_count}")
        print(f"Tổng số sinh viên trong hệ thống: {len(student_list)}")
        
    elif choice == 8:
        if len(student_list) == 0:
            print("\nDanh sách trống, không thể thống kê!")
            continue
            
        highest_score = student_list[0]["average_score"]
        lowest_score = student_list[0]["average_score"]
        
        for student in student_list:
            if student["average_score"] > highest_score:
                highest_score = student["average_score"]
            if student["average_score"] < lowest_score:
                lowest_score = student["average_score"]
                
        print("\n--- SINH VIÊN CÓ ĐIỂM SỐ NỔI BẬT ---")
        print(f"* Danh sách sinh viên có điểm trung bình CAO NHẤT ({highest_score:.2f}):")
        for student in student_list:
            if student["average_score"] == highest_score:
                print(f"  - Mã SV: {student['id']} | Họ và tên: {student['name']}")
                
        print(f"\n* Danh sách sinh viên có điểm trung bình THẤP NHẤT ({lowest_score:.2f}):")
        for student in student_list:
            if student["average_score"] == lowest_score:
                print(f"  - Mã SV: {student['id']} | Họ và tên: {student['name']}")
                
    elif choice == 9:
        if len(student_list) == 0:
            print("\nDanh sách trống, không thể phân loại!")
            continue
            
        print("\n--- BÁO CÁO PHÂN LOẠI HỌC LỰC CHI TIẾT ---")
        for index, student in enumerate(student_list, start=1):
            print(f"{index}. Sinh viên: {student['name']} | Mã SV: {student['id']} -> Điểm TB: {student['average_score']:.2f} -> Xếp loại học lực: {student['academic_rank']}")
            
    elif choice == 10:
        print("\nĐã lưu lại toàn bộ trạng thái dữ liệu. Chương trình kết thúc.")
        break