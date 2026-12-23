# Operations Request Tracker — مشروع أتمتة شخصي

## الفكرة
أداة صغيرة بلغة Python تأتمت متابعة طلبات العملاء والعمليات اليومية.
بدل فحص جدول يدويًا كل صباح، تقرأ الأداة الطلبات من ملف CSV وتصنّفها
وتبرز ما يحتاج انتباهًا أولًا: الطلبات العاجلة والمتأخرة أكثر من يومين.

## ماذا تفعل؟
1. تقرأ الطلبات من `requests.csv` (العميل، القناة، الموضوع، التاريخ، الحالة، الأولوية).
2. تحسب عمر كل طلب مفتوح بالأيام.
3. تولّد تقريرًا يوميًا في `output/daily_report.txt` يتضمن:
   - إجمالي الطلبات والمفتوح والمغلق.
   - التوزيع حسب القناة (بريد / هاتف).
   - قائمة "يحتاج انتباهًا أولًا" مرتبة بالأولوية ثم الأقدمية.

## التشغيل
```bash
python3 tracker.py
```

## لماذا بنيته؟
من خبرتي في قيادة المراسلات الدولية والمكالمات الواردة: أكبر هدر للوقت
هو البحث اليدوي عن الطلبات العاجلة والمتأخرة بين مئات الرسائل.
هذه الأداة تختصر الفحص اليومي من دقائق من التمرير إلى تقرير واحد واضح.

## أفكار تطوير لاحقة
- إرسال التقرير تلقائيًا بالبريد كل صباح.
- تنبيه فوري عند وصول طلب عاجل.
- واجهة ويب بسيطة بدل ملف CSV.
- ربطه بنظام تذاكر فعلي عبر API.

## شرح المشروع في مقابلة (30 ثانية)
"I built a small Python automation that tracks customer and operations
requests. It reads requests from a CSV file, calculates how long each
open request has been waiting, and generates a daily report that flags
urgent and overdue items first. I built it because, from my experience
leading international correspondence and inbound calls, manually scanning
for urgent items wastes time every day. Next I would add automatic email
alerts and connect it to a real ticketing system."
