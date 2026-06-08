orders_list = [
    {
        "id": "HD01",
        "name": "Dai ly Hoang Long",
        "price": 45000000,
        "status": "Paid"
    },
    {
        "id": "HD02",
        "name": "Tap hoa Minh Thu",
        "price": 15000000,
        "status": "Unpaid"
    }
]

def show_orders(orders):
    """Hiển thị danh sách đơn hàng."""

    print("\n--- DANH SÁCH ĐƠN HÀNG ---")

    if len(orders) == 0:
        print("Chưa có đơn hàng nào.")
        return

    print(f"{'MÃ ĐƠN':<10} {'TÊN ĐẠI LÝ':<25} {'GIÁ TRỊ':>15} {'TRẠNG THÁI':<10}")
    print("-" * 70)

    for order in orders:
        print(
            f"{order['id']:<10} "
            f"{order['name']:<25} "
            f"{order['price']:>15,} "
            f"{order['status']:<10}"
        )

def create_order(orders):
    """Thêm đơn hàng mới"""

    print("\n--- TẠO ĐƠN HÀNG ---")

    order_id = input("Nhập mã đơn hàng: ").strip().upper()

    if order_id == "":
        print("Mã đơn hàng không được để trống!")
        return

    for order in orders:
        if order["id"] == order_id:
            print("Mã đơn hàng đã tồn tại! (ERR-01)")
            return

    name = input("Nhập tên đại lý: ").strip()

    if name == "":
        print("Tên đại lý không được để trống!")
        return

    try:
        price = int(input("Nhập giá trị đơn hàng: ").strip())

        if price <= 0:
            print("Giá trị đơn hàng phải lớn hơn 0! (ERR-02)")
            return

    except ValueError:
        print("Giá trị đơn hàng không hợp lệ! (ERR-02)")
        return

    new_order = {
        "id": order_id,
        "name": name,
        "price": price,
        "status": "Unpaid"
    }

    orders.append(new_order)

    print("Tạo đơn hàng thành công!")

def update_payment_status(orders):
    """Cập nhật trạng thái thanh toán"""

    print("\n--- CẬP NHẬT THANH TOÁN ---")

    if len(orders) == 0:
        print("Chưa có đơn hàng nào.")
        return

    order_id = input("Nhập mã đơn hàng: ").strip().upper()

    for order in orders:
        if order["id"] == order_id:

            if order["status"] == "Paid":
                print("Đơn hàng đã được thanh toán trước đó! (ERR-04)")
                return

            order["status"] = "Paid"

            print("Cập nhật thanh toán thành công!")
            return

    print("Không tìm thấy đơn hàng! (ERR-03)")

def calculate_financials(orders):
    """Tính doanh thu và chiết khấu"""

    total_revenue = 0

    for order in orders:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    if total_revenue >= 100000000:
        discount_rate = 5
        discount_amount = int(total_revenue * 0.05)
    else:
        discount_rate = 0
        discount_amount = 0

    return total_revenue, discount_rate, discount_amount

def main():
    """Hàm chạy chương trình"""

    while True:

        print("""
===== QUẢN LÝ ĐƠN HÀNG AGENT ORDER =====
1. Xem danh sách đơn hàng hiện có
2. Tạo mới đơn hàng đại lý
3. Cập nhật trạng thái thanh toán
4. Tính tổng doanh thu & Chiết khấu
5. Thoát chương trình
========================================
""")

        choice = input("Mời chọn chức năng (1-5): ").strip()

        try:
            choice = int(choice)

            if choice == 1:
                show_orders(orders_list)

            elif choice == 2:
                create_order(orders_list)

            elif choice == 3:
                update_payment_status(orders_list)

            elif choice == 4:

                revenue, rate, discount = calculate_financials(orders_list)

                print("\n--- BÁO CÁO TÀI CHÍNH ---")
                print(f"Tổng doanh thu: {revenue:,} VND")
                print(f"Tỷ lệ chiết khấu: {rate}%")
                print(f"Số tiền chiết khấu: {discount:,} VND")

            elif choice == 5:
                print("Cảm ơn bạn đã sử dụng chương trình!")
                break

            else:
                print("Lựa chọn không hợp lệ! (ERR-05)")

        except ValueError:
            print("Lựa chọn không hợp lệ! (ERR-05)")

if __name__ == "__main__":
    main()