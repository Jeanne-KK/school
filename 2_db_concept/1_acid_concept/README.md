## Question
![](/assets/q_acid.png)
## Response Section
    1.
        A: Atomicity = transaction ต้องสำเร็จทั้งหมดหรือไม่ก็ต้อง rollback เช่น transaction นั้นมี 4 คำสั่งถ้าอันไหนไม่สำเร็จก็ต้อง rollback ทั้งหมดจะผ่านก็ต่อเมื่อผ่านทุกคำสั่ง
        C: Consistency = ข้อมูลต้องถูกต้องตามที่กำหนด เช่น เงินในบัญชีต้องไม่ติดลบ
        I: Isolation = เวลาทำ 2 transaction พร้อมกันต้องไม่ให้กระทบต่อกัน
        D: Durability = ข้อมูลที่บันทึกแล้วจะต้องไม่หาย

    2.
        database:
            Atomicity: transaction ล้มเหลวต้องย้อนกลับไปเหมือนเดิม
            Isolation: ล็อคตารางหรือแถวที่กำลังถูกแก้ไข
            Durability: บันทึกข้อมูลลงฮาร์ดดิสก์
        application:
            Atomicity: รวม transaction ที่จะส่งไป database เป็นอันเดียวไม่แยก query ออกจากกัน
            Consistency: ตรวจสอบความถูกต้องของข้อมูลก่อนส่งไป database