total_revenue = 0
total_bill = 0
large_bill = 0

while True:
    total_bill += 1

    bill = int(input(f"Khách hàng {total_bill} - Nhập giá trị hóa đơn: "))

    total_revenue += bill

    if bill >= 1000000:
        large_bill += 1

    choose = input("Có muốn nhập tiếp không? (C/K): ")

    if choose == "K" or choose == "k":
        break

print("\n--- BAO CAO DOANH THU CUỐI NGAY RIKKEI STORE ---")

print(f"Tổng số hóa đơn đã xử lý: {total_bill} hóa đơn.")

print(f"Tổng doanh thu ngày hôm nay: {total_revenue:,} VND.")

print(f"Số hóa đơn lớn (≥ 1,000,000 VND): {large_bill} hóa đơn.")

if total_bill > 0:
    percent = (large_bill / total_bill) * 100
else:
    percent = 0

print(f"Tỷ lệ hóa đơn lớn đạt: {percent}% trên tổng số đơn hàng.")