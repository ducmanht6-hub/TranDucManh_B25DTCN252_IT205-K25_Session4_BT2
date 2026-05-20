total_revenue = 0
target_day = 0

for days in range(1, 8):
    revenue = int(input(f"Nhập doanh thu Ngày {days}: "))

    total_revenue += revenue

    if revenue >= 5000000:
        target_day += 1

# Tính doanh thu trung bình
avg_revenue = total_revenue / 7

# In kết quả
print("\n--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày: {avg_revenue} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {target_day} ngày")