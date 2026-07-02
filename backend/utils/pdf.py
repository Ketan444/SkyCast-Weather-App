from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def build_history_pdf(rows) -> bytes:
    buf = BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    width, height = A4
    margin = 40
    y = height - margin

    c.setFont("Helvetica-Bold", 16)
    c.drawString(margin, y, "Weather Search History")
    y -= 24
    c.setFont("Helvetica", 10)
    c.setFillGray(0.4)
    c.drawString(margin, y, f"{len(rows)} records")
    c.setFillGray(0)
    y -= 18

    for r in rows:
        if y < margin + 60:
            c.showPage()
            y = height - margin
        c.setFont("Helvetica-Bold", 11)
        star = "  *" if r.favorite else ""
        c.drawString(margin, y, f"{r.city}{star}")
        y -= 14
        c.setFont("Helvetica", 9)
        c.drawString(margin, y, f"Coords: {r.latitude:.3f}, {r.longitude:.3f}")
        y -= 12
        c.drawString(margin, y, f"Temp: {r.temperature}C  Humidity: {r.humidity}%  Wind: {r.wind_speed} km/h")
        y -= 12
        c.drawString(margin, y, f"Condition: {r.description}")
        y -= 12
        c.drawString(margin, y, f"Searched: {r.searched_at.isoformat()}")
        y -= 10
        c.setStrokeGray(0.85)
        c.line(margin, y, width - margin, y)
        y -= 12

    c.save()
    return buf.getvalue()
