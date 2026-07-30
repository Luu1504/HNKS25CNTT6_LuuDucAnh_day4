orders = [
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True},
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False},
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False},
    {"id": "DH04", "total": "8500000", "discount_code": "VIP20", "is_vip": True}
]

def safe_process_invoice(order_id, raw_total, discount_code, is_vip):
    try:
        subtotal = float(raw_total)
        
        discount_rate = 0.0
        if is_vip and discount_code == "VIP10":
            discount_rate = 0.10
        elif is_vip and discount_code == "VIP20":
            discount_rate = 0.20
            
        discount_amount = subtotal * discount_rate
        subtotal_after_discount = subtotal - discount_amount
        
        vat_amount = subtotal_after_discount * 0.10
        final_total = subtotal_after_discount + vat_amount
        
        tier = "HÓA ĐƠN LỚN (VIP)" if final_total >= 10000000 else "HÓA ĐƠN THƯỜNG"
        
        return subtotal, discount_amount, vat_amount, final_total, tier
        
    except ValueError:
        print(f"Xử lý lỗi [{order_id}]: Số tiền '{raw_total}' không hợp lệ! Bỏ qua đơn hàng.")
        return None

print("BÁO CÁO XỬ LÝ HÓA ĐƠN AN TOÀN (TRY-EXCEPT & VAT)\n")

for order in orders:
    result = safe_process_invoice(
        order["id"], order["total"], order["discount_code"], order["is_vip"]
    )
    
    if result:
        sub, disc, vat, total, tier = result
        disc_label = f"CK ({order['discount_code']})" if disc > 0 else "CK"
        print(f"[{order['id']}] Tiền hàng: {sub:,.0f} | {disc_label}: {disc:,.0f} | VAT 10%: {vat:,.0f} -> Tổng: {total:,.0f} VNĐ [{tier}]")