inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    global inventory_stock
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}")
        return
    else:
        return True

def calculate_final_price(quantity, price):
    total_price_temp = quantity * price
    discount = 0
    
    if total_price_temp >= 1000:
        discount = total_price_temp * 0.1
    else:
        discount = 0

    tax_vat = (total_price_temp - discount) * 0.08
    final_total = total_price_temp - discount + tax_vat


    return final_total, discount, tax_vat, total_price_temp

def print_report():
    global inventory_stock
    global total_revenue
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")

def main():
    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("     1. Nhập thêm hàng vào kho")
        print("     2. Bán hàng (Tính toán hóa đơn)")
        print("     3. Xem báo cáo tổng quan")
        print("     4. Thoát chương trình")
        print("=================================================")

        while True:
            try:
                user_choose = int(input("Chọn chức năng (1-4):"))
            except ValueError:
                print("Sai định dạng. Vui lòng nhập lại!")
                continue
            else:
                break

        match user_choose:
            case 1:
                print("---- NHẬP HÀNG ----")
                while True:
                    amount_str = input("Nhập số lượng hàng muốn thêm: ").strip()
                    if len(amount_str) == 0:
                        print("Số lượng không được để trống!")
                        continue
                    if not amount_str.isdigit():
                        print("Vui lòng chỉ nhập số!")
                        continue
                    if int(amount_str) < 0:
                        print("Số lượng không thể âm!")
                        continue
                    else:
                        amount = int(amount_str)
                        break
                add_stock(amount)

            case 2:
                print("---- BÁN HÀNG ----")
                while True:
                    try:
                        quantity_input = int(input("Nhập số lượng mua: "))
                    except ValueError:
                        print("Số lượng mua không hợp lệ. Vui lòng nhập lại")
                        continue
                    else:
                        if quantity_input < 0:
                            print("Số lượng không thể âm. Vui lòng nhập lại!")
                            continue
                        else:
                            break
                
                while True:
                    try:
                        price_input = int(input("Nhập đơn giá ($): "))
                    except ValueError:
                        print("Đơn giá không hợp lệ. Vui lòng nhập lại!")
                        continue
                    else:
                        if price_input < 0:
                            print("Đơn giá không thể âm. Vui lòng nhập lại!")
                            continue
                        else:
                            break
                
                if process_sale(quantity_input) is not None:
                    
                    bill = calculate_final_price(quantity_input, price_input)
                    final_total, discount, tax_vat, temp_total  = bill

                    print("--> Hóa Đơn Chi Tiết:")
                    print(f"Số lượng: {quantity_input} | Đơn giá: ${price_input:.1f}")
                    print(f"Tạm tính: ${temp_total:.1f}")
                    print(f"Giảm giá ({"0%" if discount == 0 else "10%"}): ${discount:.1f}")
                    print(f"Thuế VAT (8%): ${tax_vat:.1f}")
                    print(f"Tổng thanh toán: ${final_total}")
                    inventory_stock = inventory_stock - quantity_input 
                    total_revenue += final_total
                    print("Đã bán thành công!")

            case 3:
                print_report()

            case 4:
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn lại!")

if __name__ == "__main__":
    main()             
    




