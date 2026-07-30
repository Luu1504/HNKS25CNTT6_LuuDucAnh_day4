raw_registers = [
    {"name": "  Nguyen Van An  ", "email": "an.nguyen@gmail.com", "phone": "0987654321"},
    {"name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"name": "Le Hoang Cuong", "email": "cuong@rikkei.edu.vn", "phone": "0123456789"},
    {"name": "  Pham Minh Dung ", "email": "dung@gmail.com  ", "phone": "0355667788"}
]

def validate_registration_input(name, email, phone):
    clean_name = name.strip()
    clean_email = email.strip().lower()
    clean_phone = phone.strip()
    
    valid_prefixes = ("03", "05", "07", "08", "09")
    
    if "@" not in clean_email:
        return clean_name, clean_email, clean_phone, False, "Thiếu '@'"
        
    if len(clean_phone) != 10 or not clean_phone.isdigit():
        return clean_name, clean_email, clean_phone, False, "SĐT không hợp lệ"
        
    if not clean_phone.startswith(valid_prefixes):
        return clean_name, clean_email, clean_phone, False, "Sai đầu số VN"
        
    return clean_name, clean_email, clean_phone, True, ""

print("BÁO CÁO CHUẨN HÓA & VALIDATE THÔNG TIN ĐĂNG KÝ\n")

for idx, student in enumerate(raw_registers, 1):
    c_name, c_email, c_phone, is_valid, reason = validate_registration_input(
        student["name"], student["email"], student["phone"]
    )
    
    if is_valid:
        print(f"[{idx}] {c_name} | Email: {c_email} | SĐT: {c_phone} -> Trạng thái: HỢP LỆ")
    else:
        print(f"[{idx}] {c_name} | Email: {c_email} | SĐT: {c_phone} -> Trạng thái: KHÔNG HỢP LỆ ({reason})")