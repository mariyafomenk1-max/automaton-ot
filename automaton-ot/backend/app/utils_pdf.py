from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os

def generate_pdf(request_obj, out_dir='generated_pdfs'):
    os.makedirs(out_dir, exist_ok=True)
    filename = f"request_{request_obj.id}.pdf"
    path = os.path.join(out_dir, filename)
    c = canvas.Canvas(path, pagesize=A4)
    c.setFont('Helvetica', 12)
    y = 800
    c.drawString(50, y, f"Заявка #{request_obj.id}")
    y -= 30
    c.drawString(50, y, f"ФИО: {request_obj.fullname}")
    y -= 20
    c.drawString(50, y, f"Организация: {request_obj.organization}")
    y -= 20
    c.drawString(50, y, f"Телефон: {request_obj.phone or '-'}")
    y -= 20
    c.drawString(50, y, f"Email: {request_obj.email or '-'}")
    y -= 20
    c.drawString(50, y, f"Курс: {request_obj.course}")
    y -= 20
    c.drawString(50, y, f"Комментарий: {request_obj.comment or '-'}")
    c.showPage()
    c.save()
    return path
