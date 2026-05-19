print(" --- EMERGENCY TRIAGE SYSTEM --- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")

#(1) Phân tích lỗi 
# Khi nhập vào 135 thì điều kiện đúng nên sẽ thực thi và in ra "Priority: YELLOW - Abnormal. Monitor closely."
# luồng code sẽ chạy từ trên xuống dưới và khi điều kiện đúng thì sẽ bắt đầu thực thi khối lệnh tiếp
# Chỉ ra nguyên nhân tại sao khối lệnh RED bị bỏ qua.
# heart_rate = 135 thì thỏa mãn nên chương trình thực thi khối lệnh bên trong 

# (2) Sửa lỗi

print(" --- EMERGENCY TRIAGE SYSTEM --- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")