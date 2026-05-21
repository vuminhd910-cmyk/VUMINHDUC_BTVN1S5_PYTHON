branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

full_report = ""
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        full_report += f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"

print(" DANH SÁCH BÁO CÁO ")

print(full_report) 

# lỗi ở đây là khi để vòng lặp đầu tiên là duyệt tháng , sửa lại bằng cách đổi vị trí 2 vòng lặp 