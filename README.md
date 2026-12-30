# Police cadet

เว็บทบทวนกฎหมายสำหรับสอบตำรวจ เปิด GitHub Pages จาก branch main โฟลเดอร์ /docs ได้โดยตรง ทุกไฟล์ใน docs เป็นข้อมูลสาธารณะ

## เพิ่มกฎหมาย

1. วาง PDF ใน uploads บน Mac แล้วแจ้งในแชตให้สรุป โฟลเดอร์นี้ไม่ถูกส่งไป GitHub ปุ่ม PDF ส่วนตัวเก็บไฟล์ในเบราว์เซอร์เท่านั้น
2. เมื่อพร้อมเผยแพร่ คัดลอก PDF ไป docs/pdf เช่น 04-ETA.pdf เพิ่ม key, name และ count (จำนวนหน้า) ใน catalog.json และเขียน ทบทวน/04-ETA.md ตามรูปแบบ 03-CYBER.md
3. รัน python3 build.py เพื่อสร้าง docs/data/laws.json และ Offline.html ตรวจผลด้วย Start.command หรือเปิด Offline.html
4. ตรวจรายการไฟล์ก่อน commit แล้ว push ไป main เพื่ออัปเดต Pages

การอ่านผ่าน GitHub Pages ไม่ต้องติดตั้ง Python และไม่มีการส่งข้อมูลไป AI
