import random

ma_so_may_man = random.randint(1, 100)
doan_dung = False

for i in range(1, 6):
    du_doan = int(input(f"Lượt đoán {i} - Nhập số của bạn: "))
    
    if du_doan == ma_so_may_man:
        print("=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
        doan_dung = True
        break
    elif du_doan < ma_so_may_man:
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
    else:
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!")

if not doan_dung:
    print(f"=> Bạn đã hết lượt đoán. Mã số may mắn là: {ma_so_may_man}. Chúc bạn may mắn lần sau!")

print("--- TRÒ CHƠI KẾT THÚC ---")