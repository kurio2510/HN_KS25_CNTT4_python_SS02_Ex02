# Code cũ
print(" --- BLOOD DONOR SCREENING SYSTEM --- ") 
donor_age = int(input("Enter donor's age: ")) 
donor_weight = float(input("Enter donor's weight (kg): ")) 

# Hệ thống kiểm tra diều kiện hiến máu 
if donor_age >= 18 or donor_weight >= 50: 
    print("Result: ELIGIBLE. Please proceed to the blood donation room.") 
else: 
    print("Result: NOT ELIGIBLE. Thank you for your interest.")

# (1) Phân tích lỗi
# if donor_age > 18 or donor_weight > 50:
# sai vì đang dùng or

donor_age = 16
donor_weight = 55
# Hệ thống sẽ in ra ELIGIBLE vì sử dụng or dù tuổi không đủ

# Khác nhau giữa and và or
# and: tất cả điều kiện đều phải đúng
# or: chỉ cần một điều kiện đúng

# (2) Sửa lỗi
# Code mới
print(" --- BLOOD DONOR SCREENING SYSTEM --- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")

if donor_age < 18:
    print("Reason: Under 18 years old.")
if donor_weight < 50:
    print("Reason: Weight below 50kg.")