"""
เขียบนโปรแกรมหาจำนวนเลข 0 ที่ออยู่ติดกันหลังสุดของค่า factorial โดยห้ามใช้ function from math

[Input]
number: as an integer

[Output]
count: count of tailing zero as an integer

[Example 1]
input = 7
output = 1

[Example 2]
input = -10
output = number can not be negative
"""

class Solution:

    def find_tailing_zeroes(self, number: int) -> int | str:
        # กรณีจำนวนติดลบ
        if number < 0:
            return "number can not be negative"
        
        factorial = 1
        for i in range(2, number + 1):
            factorial *= i
        
        # แปลงตัวเลขเป็น string และนับเลข 0 ที่อยู่ท้าย
        str_factorial = str(factorial)
        count = 0
        for char in reversed(str_factorial):
            if char == '0':
                count += 1
            else:
                break
        
        return count