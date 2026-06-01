print(" PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ")

total_budget = 0

for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)
    salary = int(input(" Nhập mức lương (VNĐ): "))

    total_budget = total_budget + salary

print(" KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")

"""
* Phân tích lỗi
- Giải thích rõ tại sao biến total_budget không cộng dồn được mà chỉ giữ lại giá trị của lần nhập cuối cùng.
    + vì biến total_budget được khai báo trong vòng for
    -> việc này làm cho mỗi lần vòng lặp duyệt sang vòng lặp mới thì biến này lại được set về 0
* Luồng thực thi
    - B1: hiển thị phần mềm tính tổng quỹ lương
    - B2: dùng vòng lặp for chạy từ 1 đến 3 để duyệt qua các nhân viên
    - B3: nhập mức lương từng nhân viên
    - B4: tạo biến total_budget = 0 ở ngoài vòng for
    - B5: mỗi vòng lặp cộng dồn lương của từng nhân viên lại
    - B6: hiển thị kết quả 
"""