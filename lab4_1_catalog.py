products = [
    { "code": "P01", "name": "น้ำดิ้มบริสุทธิ์ 600ml", "price": 10.00 , "stock": 50},
    { "code": "P02", "name": "ขนมปังโฮลวีท", "price": 20.00 ,  "stock": 20},
    { "code": "P03", "name": "นมสดรสจืด 200ml", "price": 15.00, "stock": 35},
    { "code": "P04", "name": "บะหมี่กึ่งสำเร็จรูป", "price": 7.00, "stock": 100},
    { "code": "P05", "name": "กาแฟพร้อมดื่ม", "price": 20.00, "stock": 40}
]

print("="*40)
print(f"{'รหัสสินค้า':<10}{'ชื่อสินค้า':<10}{'ราคา (บาท)':<10}{'คงเหลือ'}")
print("="*40)

for product in products :
    print(f"{product['code']:<5}{product['name']:<15}{product['price']:<6.2f}{product['stock']} ชิ้น")

print("=" * 40)
print(f"รวมรายการสินค้าทั้งหมด: {len(products)} รายการ")