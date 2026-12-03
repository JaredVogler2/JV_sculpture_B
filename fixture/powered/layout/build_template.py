"""Generate board coordinates and two overlapping US Letter drilling sheets."""
from csv import writer
from pathlib import Path

from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas


HERE = Path(__file__).resolve().parent
DECK_REFERENCE_X = -33.89
JOIN_X = -72.5
HOLES = [
    *((group, x0 + dx, y, 4.5)
      for group, x0, ys in (
          ("LED posts", -286.0, (-38.0, 38.0)),
          ("Lens posts", -142.0, (-68.0, 68.0)),
          ("Screen posts", 95.3, (-57.0, 57.0)),
      ) for y in ys for dx in (-10., 10.)),
    *(("Tilt-stand feet", DECK_REFERENCE_X + x, y, 4.5)
      for x in (-41., 41.) for y in (-35., 86.)),
]


def csv_table():
    with (HERE / "board-coordinates.csv").open("w", newline="") as file:
        table = writer(file, lineterminator="\n")
        table.writerow(["Part", "X_mm", "Y_mm", "Mount_clearance_diameter_mm"])
        for part, x, y, diameter in HOLES:
            table.writerow([part, f"{x:.2f}", f"{y:.2f}", f"{diameter:.2f}"])


def drilling_sheets():
    doc = canvas.Canvas(str(HERE / "drill-template-letter.pdf"),
                        pagesize=landscape(letter), pageCompression=1, invariant=1)
    for page, low_x in enumerate((-315., -80.), start=1):
        high_x = low_x + 250
        ox, oy = 13*mm, 104*mm

        def point(x, y):
            return ox+(x-low_x)*mm, oy+y*mm

        def cross(x, y, half_size=2):
            px, py = point(x, y)
            arm = half_size * mm
            doc.line(px-arm,py,px+arm,py)
            doc.line(px,py-arm,px,py+arm)

        doc.setLineWidth(.4)
        doc.setFont("Helvetica-Bold",11)
        doc.drawString(13*mm,207*mm,
                       f"JV SCULPTURE B  /  POWERED FIXTURE DRILL TEMPLATE  /  {page} OF 2")
        doc.setFont("Helvetica",7)
        doc.drawString(13*mm,201*mm,
            "Print at Actual Size (100%). Check the 50 mm bar. Overlay the three + marks at the join.")
        doc.drawString(13*mm,196*mm,
            "Crosshairs locate board fasteners. Choose pilot drill size for your substrate and screws.")
        doc.setDash(3,2)
        doc.setStrokeGray(.53)
        doc.line(*point(low_x,0),*point(high_x,0))
        doc.line(*point(JOIN_X,-89),*point(JOIN_X,89))
        doc.setDash()
        doc.setStrokeGray(0)
        for y in (-79.,0.,79.):
            cross(JOIN_X,y,3)
        for part, x, y, diameter in HOLES:
            if not low_x < x < high_x:
                continue
            px,py=point(x,y)
            doc.setLineWidth(.55)
            doc.circle(px,py,diameter*mm/2)
            cross(x,y,3.1)
            doc.setFont("Helvetica",6)
            label_y = py-5.8*mm if y > 79 else py+3.7*mm
            doc.drawCentredString(px,label_y,f"X {x:.2f}")
        for label, xpos, ypos in (
            ("LED posts",-286,-55), ("Lens posts",-142,-84),
            ("Tilt stand",-35,-57), ("Screen posts",95.3,-73),
        ):
            if low_x+15 < xpos < high_x-15:
                doc.setFont("Helvetica-Bold",7)
                doc.drawCentredString(*point(xpos,ypos),label)
        if low_x < 0 < high_x:
            cross(0,0,4.0)
            doc.setFont("Helvetica-Bold",7)
            doc.drawString(*point(3,3.5),"OPTICAL DATUM (0,0)")
            cross(DECK_REFERENCE_X,0,3)
            doc.setFont("Helvetica",7)
            doc.drawString(*point(DECK_REFERENCE_X-13,-5), "Stand reference")
        doc.setLineWidth(.85)
        bar_x, bar_y = 14*mm, 7*mm
        doc.line(bar_x,bar_y,bar_x+50*mm,bar_y)
        for x in (bar_x,bar_x+50*mm):
            doc.line(x,bar_y-2*mm,x,bar_y+2*mm)
        doc.setFont("Helvetica",7)
        doc.drawString(bar_x+54*mm,bar_y-1,"50 mm")
        doc.drawRightString(263*mm, bar_y-1, "X toward screen · Y positive to the left viewed from LED")
        doc.showPage()
    doc.save()


if __name__ == "__main__":
    csv_table()
    drilling_sheets()
