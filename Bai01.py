def main ():
    #Code cũ chưa gán, nên dù khi chạy hai dòng kia thì đã tạo ra những dòng code đẹp rồi, nhưng chưa gán thì biến đầu không có thay đổi
    student_name = "  nguYEn vAn a  "
    student_code = "  rk-001-python  "
    email = "  student01@gmail.com  "
    student_name = student_name.strip().title()
    print (f"Họ tên: {student_name}")
    student_code = student_code.strip().upper()
    print(f"Mã học viên: {student_code}")
    print (f"Email: {email.strip().lower()}") # để kiểm tra việc gán và không gán khác nhau thế nào thì ở đây em cho in luôn cái này, nhưng khi print lại email thì nó lại xấu xí quắc à
    
if __name__ == "__main__":
    main()
