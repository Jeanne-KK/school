## Question
![](/assets/q_data_format.png)
## Response Section

    json
    {
        "id": 1,
        "name": "John Doe",
        "email": "john.doe@example.com"
    }
    
    Protocol Buffers
    message User {
        int32 id = 1;      
        string name = 2;   
    }

    ข้อดี  Json
    - อ่านง่าย
    - ใช้งานได้ง่าย

    ข้อเสีย  Json
    - ขนาดไฟล์ใหญ่
    - ช้ากว่า Protocol Buffers
    - ต้องแปลงข้อมูลให้เป็น JSON ก่อนส่ง


    ข้อดี  Protocol Buffers
    - ขนาดไฟล์เล็ก
    - ใช้งานได้เร็วกว่า JSON

    ข้อเสีย  Protocol Buffers
    - ต้องแปลงข้อมูลให้เป็น Protocol Buffers ก่อนส่ง
    - อ่านยากต้องใช้ tool ในการแปลง


    json ส่วนใหญ่ใช้ใน REST API ทั่วไป
    Protocol Buffers ส่วนใหญ่ใช้ใน microservices ที่ต้องการความเร็ว