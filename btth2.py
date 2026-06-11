import logging
import tempfile

log_path = f"{tempfile.gettempdir()}/highlands_log.log"

logging.basicConfig(
    filename=log_path,
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []


def view_menu():
    """Hiển thị thực đơn."""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, item in DRINK_MENU.items():
        print(f"[{code}] - {item['name']} - {item['price']:,} VNĐ")


def add_to_order():
    """Thêm món vào giỏ hàng."""
    print("\n--- THÊM MÓN VÀO GIỎ ---")

    drink_code = input("Nhập mã đồ uống: ").strip().upper()

    if drink_code not in DRINK_MENU:
        logging.warning(f"ItemNotFoundError - Code: {drink_code}")
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
        return

    try:
        quantity = int(input("Nhập số lượng: ").strip())

        if quantity <= 0:
            logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
            print("Số lượng phải lớn hơn 0!")
            return

        current_order.append({
            "code": drink_code,
            "quantity": quantity
        })

        logging.info(f"Added {quantity} of {drink_code} to order")
        print(f"Đã thêm {quantity} x {DRINK_MENU[drink_code]['name']} vào giỏ hàng.")

    except ValueError:
        logging.error("ValueError - Invalid quantity input")
        print("Vui lòng nhập số lượng là một số nguyên!")


def calculate_total(order):
    """Tính tổng tiền đơn hàng."""
    total = 0

    for item in order:
        price = DRINK_MENU[item["code"]]["price"]

        total += (price * item["quantity"])

    return total


def view_order():
    """Hiển thị giỏ hàng."""
    if not current_order:
        print("\nGiỏ hàng trống, vui lòng chọn món ")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print("Mã SP | Tên đồ uống | Đơn giá | Số lượng | Thành tiền")
    print("-" * 65)

    for item in current_order:
        code = item["code"]
        quantity = item["quantity"]

        name = DRINK_MENU[code]["name"]
        price = DRINK_MENU[code]["price"]

        subtotal = (
            price * quantity
        )

        print(f"{code:<5} | {name:<18} | {price:>7,} | {quantity:^8} | {subtotal:>8,} VNĐ")

    print("-" * 65)

    total = calculate_total(current_order)

    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")


def checkout():
    """Thanh toán."""
    if not current_order:
        print("\nGiỏ hàng trống, vui lòng chọn món")
        return

    total = calculate_total(current_order)

    print("\n--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").strip().lower()

    if confirm == "y":
        current_order.clear()

        logging.info("Checkout successful")
        print("Thanh toán thành công.")
        print("Giỏ hàng đã được làm trống.")

    elif confirm == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")

    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def main():
    while True:
        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ")
        print("3. Xem giỏ hàng & Tính tổng tiền")
        print("4. Thanh toán & Xóa giỏ hàng")
        print("5. Thoát ca làm việc")
        print("=========================================")
    
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu()
            
        elif choice == "2":
            add_to_order()
            
        elif choice == "3":
            view_order()
            
        elif choice == "4":
            checkout()
            
        elif choice == "5":
            logging.info("System shutdown")
            print("\nĐã thoát ca làm việc. ""Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")


if __name__ == "__main__":
    main()