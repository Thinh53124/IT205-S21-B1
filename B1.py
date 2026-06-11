import logging

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

account_balance = 0

def deposit_money():
    global account_balance
    print("--- NẠP TIỀN VÀO VÍ ---")
    while True:
        try:
            deposit_quantity = int(input("Nhập số tiền cần nạp: "))

            if deposit_quantity <= 0:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                logging.error(f"InvalidAmountError: Attempted to process {deposit_quantity} VND.")
                break

            else:
                account_balance += deposit_quantity
                print(f"\nNạp tiền thành công: +{deposit_quantity:,} VND")
                print(f"Số dư hiện tại: {account_balance:,} VND")
                logging.info(f"Deposit successful: +{deposit_quantity} VND. Current Balance: {account_balance}")
                break
        except:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error("ValueError: Invalid numeric input for deposit.")
            
def transfer_money():
    global account_balance
    print("--- CHUYỂN TIỀN ---")
    
    reciever_phone = input("Nhập số điện thoại người nhận: ")
    if len(reciever_phone) != 10 or not reciever_phone.startswith("0") or not reciever_phone.isdigit():
        print("Số điện thoại không đúng định dạng!")
        return
    try:
        transfer_quantity = int(input("Nhập số tiền cần chuyển: "))
        if transfer_quantity <= 0:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                logging.error(f"InvalidAmountError: Attempted to process {transfer_quantity} VND.")
        
        elif account_balance < transfer_quantity:
            print("Giao dịch thất bại: Số dư của bạn không đủ.")
            print(f"Số dư hiện tại: {account_balance:,} VND")
            logging.error(f"InsufficientBalanceError: Attempted to transfer {transfer_quantity} VND with balance {account_balance} VND.")
            

        elif transfer_quantity >= 10000000:
            account_balance -= transfer_quantity
            print(f"Chuyển tiền thành công tới số điện thoại {reciever_phone}.")
            print(f"\nSố tiền đã chuyển: -{transfer_quantity:,} VND")
            print(f"Số dư còn lại: {account_balance:,} VND")
            logging.warning(f"High value transaction detected: 10000000 VND to {reciever_phone}")
            logging.info(f"Transfer successful: -{transfer_quantity} VND. Current Balance: {account_balance}")
        
        else:
            account_balance -= transfer_quantity
            print(f"Chuyển tiền thành công tới số điện thoại {reciever_phone}.")
            print(f"\nSố tiền đã chuyển: +{transfer_quantity:,} VND")
            print(f"Số dư còn lại: {account_balance:,} VND")
            logging.info(f"Transfer successful: -{transfer_quantity} VND. Current Balance: {account_balance}")
    except ValueError:
        print("Vui lòng nhập số!")
        logging.error("ValueError: Invalid numeric input for transfer.")

def read_logs():
    try:
        with open("momo_transactions.log", "r", encoding="utf-8") as file:
            logs = file.readlines()

        if not logs:
            print("Chưa có lịch sử giao dịch nào trong hệ thống.")
            return

        print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")

        last_5_logs = logs[-5:]

        for i, log in enumerate(last_5_logs, start=1):
            print(f"{i}. {log.strip()}")

    except FileNotFoundError:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")

def main():
    while True:
        print("""
    ========== VÍ MOMO GIẢ LẬP ==========
    1. Nạp tiền vào ví
    2. Chuyển tiền
    3. Xem lịch sử hệ thống
    4. Xem số dư tài khoản
    5. Thoát chương trình 
    ===============================================
    Chọn chức năng (1-5):
    """)
        choose = input("Nhập lựa chọn của bạn (1-5): ")
        match choose:
            case "1":
                deposit_money()

            case "2":
                transfer_money()

            case "3":
                read_logs()

            case "4":
                print("--- SỐ DƯ VÍ MOMO ---")
                print(f"Số dư hiện tại: {account_balance:,} VND")

            case "5":
                print("Đang thoát chương trình")
                break
main()