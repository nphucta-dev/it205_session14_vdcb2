# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    global total_points
    total_points += points_earned
    print("Đã cộng thêm", points_earned, "điểm.")

# Khách mua hàng được thưởng 50 điểm
add_reward_points(50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)

# ===== PHÂN TÍCH LỖI =====

# 1. Biến total_points được khai báo ở dòng 2 là biến toàn cục (Global Variable)
# vì nó được khai báo bên ngoài tất cả các hàm trong chương trình.
# Mọi hàm đều có thể truy cập để đọc giá trị của biến này.

# 2. Giải thích lỗi:
# UnboundLocalError: local variable 'total_points' referenced before assignment
#
# Trong hàm add_reward_points(), Python thấy câu lệnh:
# total_points = total_points + points_earned
#
# Do có phép gán (=), Python mặc định xem total_points bên trong hàm
# là một biến cục bộ (local variable).
#
# Tuy nhiên ở vế phải của biểu thức:
# total_points + points_earned
# Python phải đọc giá trị của total_points trước.
#
# Vì biến cục bộ total_points chưa được gán giá trị nào nên Python
# phát sinh lỗi "referenced before assignment".

# 3. Nếu chỉ đọc (print) biến total_points bên trong hàm mà không thay đổi
# giá trị của nó thì chương trình sẽ không bị lỗi.
#
# Ví dụ:
# def show_points():
#     print(total_points)
#
# Vì Python được phép đọc biến toàn cục từ bên trong hàm.

# 4. Cách sửa 1:
# Sử dụng từ khóa global để thông báo cho Python rằng
# hãy sử dụng biến toàn cục thay vì tạo biến cục bộ mới.
#
# Ví dụ:
# def add_reward_points(points_earned):
#     global total_points
#     total_points = total_points + points_earned

# 5. Cách sửa 2 (Ưu tiên - Clean Code):
# Không nên chỉnh sửa trực tiếp biến toàn cục bên trong hàm.
# Thay vào đó, hàm nên nhận dữ liệu đầu vào thông qua tham số
# và sử dụng lệnh return để trả về kết quả mới.
#
# Ví dụ:
# def add_reward_points(current_points, points_earned):
#     return current_points + points_earned
#
# Cách này giúp code dễ đọc, dễ kiểm thử và hạn chế lỗi phát sinh
# do sử dụng biến toàn cục.