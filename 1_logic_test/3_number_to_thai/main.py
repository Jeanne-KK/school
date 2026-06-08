"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    def number_to_thai(self, number: int) -> str:
        # ตรวจสอบว่าตัวเลขติดลบหรือไม่
        if number < 0:
            return "number can not less than 0"
        
        # แปลงตัวเลขเป็นคำอ่านภาษาไทย
        thai_digits = ["ศูนย์", "หนึ่ง", "สอง", "สาม", "สี่", "ห้า", "หก", "เจ็ด", "แปด", "เก้า"]
        thai_units = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน", "ล้าน"]
        
        # ตรวจสอบว่าตัวเลขเป็น 0 หรือไม่
        if number == 0:
            return thai_digits[0]
        
        result = ""
        num_str = str(number)
        length = len(num_str)
        
        for i in range(length):
            digit_int = int(num_str[i])
            position = length - i - 1
            
            # ถ้าตัวเลขเป็น 0 ให้ข้ามไป
            if digit_int == 0:
                continue

            # หลักหน่วย
            if position == 0:  
                if digit_int == 1 and length > 1:
                    result += "เอ็ด"
                else:
                    result += thai_digits[digit_int]

            # หลักสิบ
            elif position == 1:  
                if digit_int == 2:
                    result += "ยี่สิบ"
                elif digit_int == 1:
                    result += "สิบ"
                else:
                    result += thai_digits[digit_int] + thai_units[position]
            else:
                result += thai_digits[digit_int] + thai_units[position]
        
        return result