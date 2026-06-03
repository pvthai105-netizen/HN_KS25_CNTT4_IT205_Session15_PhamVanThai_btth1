inventory_stock  = 100
total_revenue = 0.0
def add_stock(amount):
    """
    Thêm sản phẩm vào kho.

    Args:
        amount (int): Số lượng sản phẩm cần nhập thêm.

    Returns:
        None
    """
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    """
    Kiểm tra tồn kho trước khi bán hàng.

    Args:
        quantity (int): Số lượng sản phẩm khách muốn mua.

    Returns:
        bool:
            True nếu tồn kho đủ.
            False nếu tồn kho không đủ.
    """
    if quantity > inventory_stock:
        print("Lỗi số lượng tồn kho không đủ")
        print(f"Tồn kho hiện tại chỉ còn {inventory_stock}")
        return False 
    return True

def calculate_final_price(quantity, price):
    """
    Tính tổng tiền thanh toán cuối cùng cho đơn hàng.

    Quy tắc:
    - Giảm giá 10% nếu tổng tiền >= 1000.
    - Cộng thêm 8% VAT sau khi giảm giá.

    Args:
        quantity (int): Số lượng sản phẩm mua.
        price (float): Đơn giá của một sản phẩm.

    Returns:
        float: Tổng số tiền khách cần thanh toán.
    """
    total_price = quantity * price
    print("-> Hóa đơn chi tiết")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${total_price}")
    discount = 0
    if total_price >= 1000:
        discount = total_price * 0.1
        print(f"Giảm giá (10%): ${discount} ") 
    subtotal = total_price - discount
    vat = subtotal * 0.08
    final_total =  subtotal + vat
    print(f"Thue VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")
    print("Đã bán thành công!")
    return final_total

def complete_sale(quantity, final_total):
    """
    Hoàn tất giao dịch bán hàng.

    Cập nhật:
    - Giảm tồn kho.
    - Tăng tổng doanh thu.

    Args:
        quantity (int): Số lượng đã bán.
        final_total (float): Tổng tiền thanh toán cuối cùng.

    Returns:
        None
    """
    global inventory_stock
    global total_revenue
    inventory_stock -= quantity
    total_revenue += final_total

def print_report():
    """
    Hiển thị báo cáo tổng quan của hệ thống.
    Hiển thị:
    - Số lượng sản phẩm còn lại trong kho.
    - Tổng doanh thu đã ghi nhận.
    Returns:
        None
    """
    print(f"Tồn kho hiện tại: {inventory_stock}")
    print(f"Tổng doanh thu: ${total_revenue:,.2f}")

def main():
    while True:
        choice = input("""========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4):""")
        match choice:
            case "1":
                print("--- NHẬP HÀNG ---")
                while True:
                    try:
                        product_input = int(input("Nhập số lượng sản phẩm muốn thêm:").strip())
                        if product_input <= 0:
                            print("Vui lòng nhập số lượng đơn hàng > 0")
                            continue
                        break
                    except ValueError:
                        print("Vui lòng nhập số")
                add_stock(product_input)
            case "2":
                print("--- BÁN HÀNG ---")
                while True:
                    try:
                        purchase_quantity = int(input("Nhập số lượng mua:").strip())
                        price_input = float(input("Nhập đơn giá ($):").strip())
                        if purchase_quantity <= 0 or price_input <= 0:
                            print("Số lượng hoặc giá trị sản phẩm phải lớn hơn 0")
                            continue
                        break
                    except ValueError:
                        print("Vui lòng nhập giá trị hợp lệ")
                status = process_sale(purchase_quantity)
                if not status:
                    continue
                final_total = calculate_final_price(purchase_quantity, price_input)
                complete_sale(purchase_quantity, final_total)
            case "3":
                print_report()
            case "4":
                print("Thoát chương trình")
                break
            case _:
                print("Không có lựa chọn này")

main()