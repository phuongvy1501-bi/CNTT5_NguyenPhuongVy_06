import re
raw_phones = [ 
{"phone_code": "P301", "brand": "apple", "price": 25000000, "status": "available"}, 
{"phone_code": " p101 ", "brand": "samsung", "price": 12000000, "status": "available"}, 
{"phone_code": "P202", "brand": "xiaomi", "price": 8000000, "status": "sold"}, 
{"phone_code": "P102", "brand": "samsung", "price": 9500000, "status": "reserved"}, 
{"phone_code": "P302", "brand": "apple", "price": 28000000, "status": "available"} 
]
def clean_and_validate_phones(phones):
    valid_phones = []
    pattern = re.compile(r"^[Pp]\d{1}$")
    for p in phones:
        cleaned_code = p["phone_code"].strip().upper()
        if pattern.match(cleaned_code):
            p_copy = p.copy()
            p_copy["phone_code"] = cleaned_code
            valid_phones.append(p_copy)
    return valid_phones

