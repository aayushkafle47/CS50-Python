from fpdf import FPDF

class PDF(FPDF):
    def __init__(self,name):
        self._pdf = FPDF()
        self._pdf.add_page()
        self._pdf.set_font("helvetica", style="B", size=50)
        self._pdf.cell(0,70,'CS50 Shirtificate',align='C')
        self._pdf.image('shirtificate.png', x=0, y=70, w=210)
        self._pdf.set_font("Times", size=36)
        self._pdf.set_text_color(255, 255, 255)
        self._pdf.text(40, 150, f'{name} took CS50')


name=input('Name:')
pdf = PDF(name)
pdf._pdf.output('shirtificate.pdf')

