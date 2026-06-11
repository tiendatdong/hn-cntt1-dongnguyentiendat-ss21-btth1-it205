import logging
increase_money = 0
def get_money():
    print("---- NẠP TIỀN VÀO VÍ ----")
    try:
        money = input("Nhập số tiền cần nạp: ")
        if int(money) <= 0:
            raise ValueError("Số tiền phải lớn hơn 0")
        elif not money.isdigit():
            raise ValueError("Lỗi, số tiền không hợp lệ")
        global increase_money
        increase_money += int(money)
        print(f"Đã nạp {money} VND vào ví")
        print(f"Số dư hiện tại: {increase_money} VND")
        logging.info(f"Người dùng đã nạp {money} VND vào ví")
        logging.info(f"số dư hiện tại: {increase_money} VND")
    except ValueError:
        logging.error("Lỗi, số tiền giao dịch phải lớn hơn 0")
def check_phone_number(phone):
    if not phone.isdigit() or len(phone) != 10 or not phone.startswith('0'):
        logging.error("Lỗi, số điện thoại không hợp lệ")
        return False
    return phone
def transfer_money():
    print("---- CHUYỂN TIỀN ----")
    phone = input("Nhập số điện thoại người nhận: ")
    if not check_phone_number(phone):
        print("Lỗi, số điện thoại không hợp lệ")
        return        
    try:
        money = input("Nhập số tiền cần giao dịch: ")
        if int(money) <= 0:
            raise ValueError("Số tiền phải lớn hơn 0")
        elif not money.isdigit():
            raise ValueError("Lỗi, số tiền không hợp lệ")
        global increase_money
        if int(money) > increase_money:
            logging.warning("Lỗi, số dư không đủ để giao dịch")
            print("Lỗi, số dư không đủ để giao dịch")
            return
        increase_money -= int(money)
        print(f"Đã chuyển {money} VND vào số điện thoại {phone}")
        print(f"Số dư hiện tại: {increase_money} VND")
        logging.info(f"Đã chuyển {money} VND vào số điện thoại {phone}")
        logging.info(f"Đã chuyển {money} VND vào số điện thoại {phone}")
    except ValueError:
        logging.error("Số tiền phải lớn hơn 0")
def show_history():
    print("---- LỊCH SỬ HỆ THỐNG ----")
    with open("momo_log.log", "r") as f:
        history = f.read()
    print(history)
def show_balance():
    print("---- SỐ DƯ TÀI KHOẢN ----")
    global increase_money
    print(f"Số dư hiện tại: {increase_money} VND")
    logging.info(f"Số dư tài khoản: {increase_money} VND")
while True:
    print("========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình ")
    print("=====================================")
    try:
        choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    except ValueError:
        print("Lỗi, lựa chọn không hợp lệ")
        continue
    if choice == 1:
        get_money()
    elif choice == 2:
        transfer_money()
    elif choice == 3:
        show_history()
    elif choice == 4:
        show_balance()
    elif choice == 5:
        print("Thoát chương trình...")
        logging.info("Người dùng đã thoát khỏi chương trình")
        break