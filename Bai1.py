print("---Phần mềm tính tổng quỹ lương---")

total_bubget =0;

for employee_number in range(1,4):
    print("Xử lý nhân viên số", employee_number);
    salary = int(input("Nhập lương:"));
    total_bubget = total_bubget + salary ;

print("Tổng ngân sách cần chuẩn bị là:", total_bubget,"VNĐ");