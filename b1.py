# 1. Phân tích lỗi
# Chương trình bị sai vì lập trình viên hiểu nhầm cách hoạt động của string
# trong Python. String là kiểu dữ liệu bất biến (immutable), nghĩa là sau khi
# tạo ra thì không thể thay đổi trực tiếp nội dung bên trong. Các phương thức
# như .strip(), .title(), .upper(), .lower() không chỉnh sửa chuỗi gốc mà chỉ
# tạo ra một chuỗi mới đã được xử lý. Trong đoạn code hiện tại, lập trình viên
# chỉ gọi các phương thức nhưng không gán lại kết quả vào biến, nên dữ liệu ban
# đầu vẫn giữ nguyên. Vì vậy student_name vẫn còn khoảng trắng và chữ thường/chữ hoa 
# lộn xộn, student_code không chuyển thành in hoa, còn email cũng không chuyển thành chữ thường.
# Muốn các phương thức có hiệu lực thì phải gán lại kết quả sau khi xử lý vào 
# chính biến đó.

# String trong Python là immutable (bất biến).
# .strip(), .title(), .upper(), .lower() tạo chuỗi mới, không sửa chuỗi cũ.
# Muốn thay đổi phải gán lại vào biến.

# Ví dụ:
# student_name = student_name.strip().title()

# Code python
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

