total=0.0

while True:
    print("****เมนูร้านค้า****")
    print("1. บันทึกยอดขาย")
    print("2. แสดงยอดขายสะสม")
    print("3. ออกจากโปรแกรม")
    print("กรุณาเลือกเมนู 1/2/0")
    print("******************")


    choice = input("กรุณาเลือกเมนู:")
    if choice == "1":
        m=float(input("ราคา:"))
        q=int(input("จำนวน:"))
        t=m*q
        total+=t
        print(f"ยอดขาย: {t:.2f} บาท")
    elif choice == "2":
        print(f"ยอดขายสะสม: {total:.2f} บาท")
    elif choice == "0":
        print("ขอบคุณที่ใช้บริการ")
        break
    else:
        print("กรุณาเลือกเมนูใหม่")