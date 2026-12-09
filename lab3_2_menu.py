
To=219
to=109
Fo=39
Mo=0.10
Vo=0.07
def ask_yes_no(text):
    while True:
        ans = input(text).strip().lower()
        if ans in ("y", "n"):
            return ans == "y"
        print("กรุณากรอก y หรือ n เท่านั้น")


while True:
    print("===============================")
    print("  ระบบคิดเงินเคาเตอร์ สุกี้ตี้น้อย(POS)")
    print("===============================")

    print("[1] เช็คบิลโต๊ะลูกค้า [0]ปิดร้าน")
    menu = input("กรุณาเลือกเมนู: ")
    if menu == "1":
        print("\n--------กรอกข้อมูลลูกค้า--------")
        tot=int(input("หมายเลขโตะลูกค้า:"))
        T=int(input("จำนวนผู้ใหญ่:"))
        t=int(input("จำนวนเด็ก:"))
        F=ask_yes_no("รับน้ำฟิลหรือไม่ (y/n):")
        M=ask_yes_no("เป็นสมาชิกหรือไม่ (y/n):")
        ToTol= T*To+t*to
        if F:
            ToTol+=T*Fo+t*Fo

        dis=ToTol*Mo if M else 0
        After=ToTol-dis
        Vat=After*Vo
        Net=After+Vat

        F_text="Yes" if F else "No"

        print("\n-------------ใบเสร็จรับเงิน-------------")
        print(f"โต๊ะหมายเลข : {tot}")
        print(f"ผู้ใหญ่ {T} คน | เด็ก {t} คน (รับน้ำรีฟิล: {F_text})")
        print(f"ยอดรวมค่าอาหารและเครื่องดื่ม : {ToTol:.2f} บาท")
        print(f"ส่วนลดสมาชิก (10%)      : -{dis:.2f}บาท")
        print(f"ภาษีมูลค่าเพิ่ม (VAT 7%) : {Vat:.2f} บาท")
        print(f"ยอดสุทธิที่ต้องชำระ : {Net:.2f} บาท")
        print("-"*40)
        print("เช็คบิลเรียบร้อย! พร้อมให้บริการโต๊ะถัดไป...\n")

    elif menu == "0":
        print("ปิดระบบคิดเงินเรียบร้อย ขอบคุณที่ให้บริการครับ!")
        break

    else:
        print("กรุณาเลือกเมนู 1 หรือ 0 เท่านั้น\n")
        

        
        
