MENU = {
    "T01": {"name": "ชานมไต้หวันไข่มุก", "price": 45},
    "T02": {"name": "ชาเขียวองุ่นเคียวโฮ", "price": 55},
    "T03": {"name": "มัทฉะลาเต้", "price": 65},
    "T04": {"name": "ชานมบราวน์ชูการ์", "price": 60}
}


def take_order(menu_db):
    """ฟังก์ชันรับออเดอร์เครื่องดื่มใน 1 บิล คืนค่าเป็น List ของรายการสั่งซื้อ"""
    current_order = []
    print("\n--- New Order ---")
    
    while True:
        code = input("Enter Drink Code (T01-T04) or 'DONE': ").strip().upper()
        
        if code == "DONE":
            break
            
        if code in menu_db:
            item_info = menu_db[code]
            
            sweet = input("Sweetness level (100/50/25/0): ").strip()
            if sweet not in ["100", "50", "25", "0"]:
                sweet = "100" 
                
            topping_ans = input("Add Topping +10 THB? (y/n): ").strip().lower()
            has_topping = (topping_ans == "y")
            
            final_price = item_info["price"] + (10 if has_topping else 0)
            
            order_item = {
                "name": item_info["name"],
                "sweet": f"{sweet}%",
                "topping": has_topping,
                "price": final_price
            }
            current_order.append(order_item)
            
            print(f">> Added: {order_item['name']} (หวาน {order_item['sweet']}) - {final_price:.2f} Baht\n")
        else:
            print("[!] Invalid menu code. Please try again. (ไม่พบรหัสเมนูนี้ กรุณากรอกใหม่)\n")
            
    return current_order


def print_receipt(order_list):
    """ฟังก์ชันพิมพ์ใบเสร็จรับเงิน และคืนค่ายอดรวมสุทธิของบิลนี้"""
    print("\n========== RECEIPT ==========")
    total_price = 0
    
    for idx, item in enumerate(order_list, start=1):
        topping_text = " + Topping" if item["topping"] else ""
        print(f"{idx}. {item['name']} (หวาน {item['sweet']}{topping_text}) : {item['price']:.2f}")
        total_price += item["price"]
        
    print("-----------------------------")
    print(f"Total Items: {len(order_list)} cups")
    print(f"Total Price: {total_price:.2f} Baht")
    print("=============================\n")
    
    return total_price


def show_daily_summary(sales_list):
    """ฟังก์ชันคำนวณและแสดงสรุปยอดขายทั้งวันจาก List daily_sales"""
    print("\n--- Daily Sales Summary ---")
    
    if len(sales_list) == 0:
        print("[!] ยังไม่มีข้อมูลยอดขายในวันนี้\n")
        return
        
    total_bills = len(sales_list)
    total_revenue = sum(sales_list)
    average_per_bill = total_revenue / total_bills
    
    print(f"Total Bills      : {total_bills} bill(s)")
    print(f"Total Revenue    : {total_revenue:.2f} Baht")
    print(f"Average per Bill : {average_per_bill:.2f} Baht\n")


def main():
    """ฟังก์ชันหลักสำหรับควบคุมการทำงานของหน้าเคาน์เตอร์ POS"""
    daily_sales = [] 
    
    while True:
        print("=== TIGER TEA POS SYSTEM ===")
        print("1. New Order (เปิดบิลใหม่)")
        print("2. Daily Sales Summary (สรุปยอดขายวันนี้)")
        print("0. Exit (ปิดระบบ)")
        
        choice = input("Select menu: ").strip()
        
        if choice == "1":
            order = take_order(MENU)
            if len(order) > 0:
                bill_total = print_receipt(order)
                daily_sales.append(bill_total)
            else:
                print(">> ยกเลิกบิล (ไม่มีรายการสั่งซื้อ)\n")
                
        elif choice == "2":
            show_daily_summary(daily_sales)
            
        elif choice == "0":
            print("\nClosing TIGER TEA POS SYSTEM... Goodbye!")
            break
            
        else:
            print("\n[!] กรุณาเลือกเมนู 1, 2 หรือ 0 เท่านั้น\n")

if __name__ == "__main__":
    main()