students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def validate_score(score_input):
    try:
        score = float(score_input)
        if 0.0 <= score <= 10.0:
            return True
        return False
    except ValueError:
        return False

def find_student_by_id(student_list, student_id):
    for i in range(len(student_list)):
        if student_list[i]["student_id"] == student_id:
            return i
    return -1

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def display_students(student_list):
    print("\n--- DANH SÁCH HỌC VIÊN ---")
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
    else:
        for i in range(len(student_list)):
            student = student_list[i]
            print(f"{i + 1}. Mã: {student['student_id']} | Tên: {student['name']:<15} | "
                  f"Toán: {student['math_score']:<4} | Anh: {student['english_score']}")

def add_student(student_list):
    print("\n--- THÊM HỌC VIÊN MỚI ---")
    raw_id = input("Nhập mã học viên: ")
    clean_id = raw_id.strip().upper()
    
    if not clean_id:
        if find_student_by_id(student_list, clean_id) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
            return

    while True:
        name_input = input("Nhập tên học viên: ").strip()
        if not name_input:
            print("Lỗi: Tên học viên không được để trống!")
        else:
            name_title = name_input.title()
            break

    while True:
        math_input = input("Nhập điểm Toán (0 - 10): ").strip()
        if validate_score(math_input):
            math_score = float(math_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        english_input = input("Nhập điểm Tiếng Anh (0 - 10): ").strip()
        if validate_score(english_input):
            english_score = float(english_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    new_student = {
        "student_id": clean_id,
        "name": name_title,
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(new_student)
    print("Thêm học viên thành công!")

def update_score(student_list):
    print("\n--- CẬP NHẬT ĐIỂM THI THEO MÃ HỌC VIÊN ---")
    raw_id = input("Nhập mã học viên cần cập nhật: ")
    clean_id = raw_id.strip().upper()

    index = find_student_by_id(student_list, clean_id)
    if index == -1:
        print(f"Không tìm thấy học viên mang mã [{clean_id}]!")
        return

    student = student_list[index]
    print(f"Tìm thấy học viên: {student['name']}")

    while True:
        math_input = input("Nhập điểm Toán mới (0 - 10): ").strip()
        if validate_score(math_input):
            student["math_score"] = float(math_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        english_input = input("Nhập điểm Tiếng Anh mới (0 - 10): ").strip()
        if validate_score(english_input):
            student["english_score"] = float(english_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    print(f"Cập nhật điểm thành công cho học viên [{clean_id}]!")

def evaluate_students(student_list):
    print("\n--- ĐÁNH GIÁ HỌC LỰC ---")
    if len(student_list) == 0:
        print("Danh sách học viên trống, không thể đánh giá.")
    else:
        for i in range(len(student_list)):
            student = student_list[i]
            average_score = (student["math_score"] + student["english_score"]) / 2
            rank = get_rank(average_score)
            print(f"Mã: {student['student_id']} | Tên: {student['name']:<15} | "
                  f"ĐTB: {average_score:<5} | Xếp loại: {rank}")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    print("====================================================")

    user_choice = input("> Nhập lựa chọn của bạn (1-5): ").strip()

    if user_choice == "1":
        display_students(students)
    elif user_choice == "2":
        add_student(students)
    elif user_choice == "3":
        update_score(students)
    elif user_choice == "4":
        evaluate_students(students)
    elif user_choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")