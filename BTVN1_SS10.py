cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n===== SHOPEE CART MANAGEMENT SYSTEM =====")
    print("[1] Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("[2] Thêm sản phẩm mới / Cộng dồn số lượng")
    print("[3] Cập nhật số lượng của một sản phẩm")
    print("[4] Xóa sản phẩm khỏi giỏ hàng")
    print("[5] Thoát chương trình")
    print("-----------------------------------------")
    
    menu_choice = input("Mời bạn chọn chức năng (1-5): ").strip()
    
    if menu_choice not in ["1", "2", "3", "4", "5"]:
        print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5!")
        continue

    match menu_choice:

        case "1":
            print("\n--- CHI TIẾT GIỎ HÀNG ---")
            if len(cart_items) == 0:
                print("Giỏ hàng hiện đang trống.")
            else:
                print(f"{'STT':<4} | {'Mã SP':<6} | {'Tên Sản Phẩm':<25} | {'SL':<4} | {'Đơn Giá':<12} | Thành Tiền")
                print("-" * 75)
                
                total_quantity = 0
                total_payment = 0
                
                for index, item in enumerate(cart_items, start=1):
                    p_id, p_name, qty, price = item
                    sub_total = qty * price  
                    
                    total_quantity += qty
                    total_payment += sub_total
                    
                    print(f"{index:<4} | {p_id:<6} | {p_name:<25} | {qty:<4} | {f'{price:,}đ':<12} | {sub_total:,}đ")
                
                print("-" * 75)
                print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
                print(f"=> TỔNG TIỀN THANH TOÁN: {total_payment:,}đ")


        case "2":
            print("\n--- THÊM SẢN PHẨM VÀO GIỎ HÀNG ---")
            raw_id = input("Nhập mã sản phẩm: ").strip()
            product_name = input("Nhập tên sản phẩm: ").strip()
            raw_qty = input("Nhập số lượng: ").strip()
            raw_price = input("Nhập đơn giá: ").strip()
            
            product_id = raw_id.upper()
            
            if not (raw_qty.isdigit() and raw_price.isdigit()):
                print("\n[Lỗi] Số lượng và đơn giá phải là ký tự số nguyên hợp lệ!")
                continue
                
            quantity = int(raw_qty)
            price = int(raw_price)
            
            if quantity <= 0 or price < 0:
                print("\n[Lỗi] Thao tác thất bại! Số lượng phải > 0 và Đơn giá phải >= 0.")
                continue
                
            is_exist = False
            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity
                    print(f"=> Hệ thống ghi nhận: Cộng dồn thành công {quantity} sản phẩm vào mã '{product_id}'.")
                    is_exist = True
                    break
            
            if not is_exist:
                new_item = [product_id, product_name, quantity, price]
                cart_items.append(new_item)
                print(f"=> Hệ thống ghi nhận: Đã thêm mới sản phẩm '{product_id}' vào giỏ hàng.")

        case "3":
            print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
            raw_id = input("Nhập mã sản phẩm cần sửa số lượng: ").strip()
            raw_qty = input("Nhập số lượng mới: ").strip()
            
            product_id = raw_id.upper()
            
            if not raw_qty.isdigit():
                print("\n[Lỗi] Số lượng mới nhập phải là ký tự số nguyên hợp lệ!")
                continue
                
            new_quantity = int(raw_qty)
            
            if new_quantity <= 0:
                print("\n[Lỗi] Thao tác thất bại! Số lượng cập nhật phải lớn hơn 0.")
                continue
                
            is_updated = False
            for item in cart_items:
                if item[0] == product_id:
                    item[2] = new_quantity  
                    print(f"=> Thành công: Đã cập nhật số lượng của sản phẩm '{product_id}' thành {new_quantity}.")
                    is_updated = True
                    break
                    
            if not is_updated:
                print("\n[Lỗi] Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "4":
            print("\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---")
            raw_id = input("Nhập mã sản phẩm cần xóa: ").strip()
            product_id = raw_id.upper()
            
            is_deleted = False
            for index in range(len(cart_items)):
                if cart_items[index][0] == product_id:
                    removed_item = cart_items.pop(index)
                    print(f"=> Thành công: Đã xóa hoàn toàn sản phẩm '{removed_item[1]}' ({product_id}) khỏi giỏ hàng.")
                    is_deleted = True
                    break
                    
            if not is_deleted:
                print("\n[Lỗi] Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "5":
            print("\nHệ thống ghi nhận trạng thái giỏ hàng hoàn tất. Tạm biệt!")
            break