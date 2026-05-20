
print("-----Khởi tạo & Phân luồng Bệnh án Số-----")

# nhập thông tin
name = input("Nhập họ và tên bệnh nhân: ").strip()
age = input("Nhập tuổi: ")

age = int(age)
# check điều kiện rỗng và tuổi
if name == "":
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!") 
elif age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!") 
# check điều kiện -> phân luồng
else: 
    if age < 6:
        class_people = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif age >= 80:
        class_people = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:    
        class_people = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

# in phiếu
    print("-----Phiếu khám bệnh điện tử-----")
    print(f"Tên bệnh nhân: {name}")
    print(f"Tuổi: {age}")
    print(class_people)
