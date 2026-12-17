def calculate_parking_fee(vehicle_type, hours, shopping_amount):
    """คำนวณและส่งคืนค่าจอดรถสุทธิ"""

    fee = 0.0

    if vehicle_type == "C":

        if hours > 2:
            fee += min(hours - 2, 2) * 20

        if hours > 4:
            fee += (hours - 4) * 30

    elif vehicle_type == "M":
     
        if hours > 2:
            fee += (hours - 2) * 10

  
    if shopping_amount >= 500:
        fee -= 20

    return max(fee, 0.0)


parking_logs = []

print("=== ระบบคิดค่าจอดรถ Smart Parking ===")

while True:
    print("1. คิดค่าจอดรถ | 0. ปิดกะและสรุปรายงาน")
    menu = input("เลือกเมนู: ").strip()

    if menu == "1":
        plate = input("ทะเบียนรถ: ").strip()
        vehicle_type = input(
            "ประเภทรถ (C=รถยนต์, M=มอเตอร์ไซค์): "
        ).strip().upper()

        # ตรวจสอบประเภทรถ
        if vehicle_type not in ("C", "M"):
            print("ข้อมูลไม่ถูกต้อง: ประเภทรถต้องเป็น C หรือ M เท่านั้น")
            continue

        try:
            hours = float(input("จำนวนชั่วโมงที่จอด: "))
            shopping_amount = float(
                input("ยอดซื้อสินค้าในห้าง (บาท): ")
            )
        except ValueError:
            print("ข้อมูลไม่ถูกต้อง: กรุณากรอกชั่วโมงและยอดซื้อเป็นตัวเลข")
            continue

        if hours <= 0:
            print("ข้อมูลไม่ถูกต้อง: จำนวนชั่วโมงต้องมากกว่า 0")
            continue

        if shopping_amount < 0:
            print("ข้อมูลไม่ถูกต้อง: ยอดซื้อสินค้าต้องไม่ติดลบ")
            continue

        fee = calculate_parking_fee(
            vehicle_type,
            hours,
            shopping_amount
        )

        parking_logs.append({
            "plate": plate,
            "type": vehicle_type,
            "hours": hours,
            "fee": fee
        })

        print(
            f">> ทะเบียน {plate} | "
            f"ค่าบริการสุทธิ: {fee:.2f} บาท"
        )

    elif menu == "0":
        print("\n========= สรุปรายงานประจำกะ =========")

        car_count = 0
        motorcycle_count = 0
        total_income = 0.0

        for number, log in enumerate(parking_logs, start=1):
            if log["type"] == "C":
                vehicle_name = "รถยนต์"
                car_count += 1
            else:
                vehicle_name = "มอเตอร์ไซค์"
                motorcycle_count += 1

            total_income += log["fee"]

            print(
                f"{number}. [{vehicle_name}] "
                f"ทะเบียน {log['plate']} "
                f"({log['hours']:g} ชม.) : "
                f"{log['fee']:.2f} บาท"
            )

        print("-------------------------------------")
        print(
            f"จำนวนรถทั้งหมด : {len(parking_logs)} คัน "
            f"(รถยนต์ {car_count} คัน | "
            f"มอเตอร์ไซค์ {motorcycle_count} คัน)"
        )
        print(f"รายได้รวมทั้งหมด : {total_income:.2f} บาท")
        print("=====================================")
        break

    else:
        print("เมนูไม่ถูกต้อง: กรุณาเลือก 1 หรือ 0")
