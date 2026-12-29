"""Optional source for rebuilding the embedded project-issued certificate template."""
import argparse
import math
from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase.pdfmetrics import registerFont, stringWidth
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

parser = argparse.ArgumentParser(description="Rebuild the embedded certificate PDF template")
parser.add_argument("--font-dir", type=Path, required=True, help="Directory containing the six named font files")
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
for name, path in {
    "CertificateSerif": "PlayfairDisplay_400Regular.ttf",
    "CertificateSerifBold": "PlayfairDisplay_700Bold.ttf",
    "CertificateSerifItalic": "PlayfairDisplay_400Regular_Italic.ttf",
    "CertificateSerifBoldItalic": "PlayfairDisplay_700Bold_Italic.ttf",
    "CertificateSans": "OpenSans-Regular.ttf",
    "CertificateSansBold": "OpenSans-Semibold.ttf",
}.items():
    registerFont(TTFont(name, str(args.font_dir / path)))

W, H = landscape(A4)
CX = W / 2
NAVY = HexColor("#132C47")
GOLD = HexColor("#AA8640")
PALE = HexColor("#D5C49D")
INK = HexColor("#26374A")
GRAY = HexColor("#5E6872")
filename = args.output
c = canvas.Canvas(str(filename), pagesize=(W, H), pageCompression=0)
c.setTitle("HTTP Release Gate - Certificate of Appreciation")
c.setAuthor("HTTP Release Gate")
c.setSubject("Informal recognition of a merged open-source contribution")

def centered(txt, y, font, size, color=INK):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawCentredString(CX, y, txt, charSpace=0)

def centered_at(txt, x, y, font, size, color=INK):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawCentredString(x, y, txt, charSpace=0)

def spaced(txt, x, y, size=9.5, tracking=1.9, color=NAVY, font="CertificateSansBold"):
    width = stringWidth(txt, font, size) + max(0, len(txt)-1)*tracking
    c.saveState()
    t=c.beginText(x-width/2, y)
    t.setFont(font,size)
    t.setFillColor(color)
    t.setCharSpace(tracking)
    t.textLine(txt)
    c.drawText(t)
    c.restoreState()

def line(x1,y1,x2,y2,color=GOLD,width=.65):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x1,y1,x2,y2)

def diamond(x,y,r,fill=GOLD):
    c.setFillColor(fill)
    p=c.beginPath()
    p.moveTo(x,y+r)
    p.lineTo(x+r,y)
    p.lineTo(x,y-r)
    p.lineTo(x-r,y)
    p.close()
    c.drawPath(p,fill=1,stroke=0)

# White paper is deliberate; no ink-heavy background.
c.setFillColor(white)
c.rect(0,0,W,H,stroke=0,fill=1)
for margin,color,width in [(24,NAVY,1.65),(30,GOLD,.9),(35,PALE,.55)]:
    c.setLineWidth(width)
    c.setStrokeColor(color)
    c.rect(margin,margin,W-2*margin,H-2*margin,fill=0)

# Simple geometric corner ornaments, mirrored around the four corners.
for x0, y0, sx, sy in [(43,43,1,1),(W-43,43,-1,1),(43,H-43,1,-1),(W-43,H-43,-1,-1)]:
    def pt(x, y, x0=x0, y0=y0, sx=sx, sy=sy):
        return x0 + sx * x, y0 + sy * y
    # Double hairline corner and tiny diamond terminal.
    p=c.beginPath()
    p.moveTo(*pt(0,55))
    p.lineTo(*pt(0,0))
    p.lineTo(*pt(55,0))
    c.setStrokeColor(GOLD)
    c.setLineWidth(.8)
    c.drawPath(p)
    p=c.beginPath()
    p.moveTo(*pt(8,36))
    p.lineTo(*pt(8,8))
    p.lineTo(*pt(36,8))
    c.setStrokeColor(PALE)
    c.setLineWidth(.65)
    c.drawPath(p)
    diamond(*pt(8,8),2.8)

# Project wordmark and certificate typography.
spaced("HTTP RELEASE GATE",CX,531,size=12,tracking=3.1,color=NAVY)
spaced("OPEN-SOURCE PROJECT",CX,514,size=8,tracking=1.75,color=GRAY,font="CertificateSans")
centered("Certificate of Appreciation",459,"CertificateSerif",40,NAVY)
line(CX-112,442,CX-10,442,GOLD,.9)
diamond(CX,442,3.5)
line(CX+10,442,CX+112,442,GOLD,.9)
spaced("PROUDLY PRESENTED TO",CX,410,size=10,tracking=1.9,color=GRAY)

recipient="CERT_RECIPIENT_" + "X" * 110
name_size=43
centered(recipient,357,"CertificateSerifBoldItalic",name_size,NAVY)
line(CX-245,344,CX+245,344,PALE,.7)
centered("In recognition of your first successfully merged contribution to",311,"CertificateSans",14,INK)
centered("HTTP Release Gate and your support for our open-source community.",289,"CertificateSans",14,INK)
centered("Thank you for helping build a faster, safer and more reliable project.",263,"CertificateSerifItalic",13,GRAY)

# Small original project recognition emblem. No accreditation symbols or imitated official marks.
seal_x,seal_y=CX,178
c.setFillColor(HexColor("#FBF8F0"))
c.setStrokeColor(GOLD)
c.setLineWidth(1.25)
c.circle(seal_x,seal_y,46,fill=1,stroke=1)
c.setStrokeColor(PALE)
c.setLineWidth(.7)
c.circle(seal_x,seal_y,41,fill=0,stroke=1)
# The radial dotted ring is purely decorative.
c.setFillColor(GOLD)
for i in range(32):
    a=2*math.pi*i/32
    c.circle(seal_x+37.5*math.cos(a),seal_y+37.5*math.sin(a),.65,fill=1,stroke=0)
centered_at("HRG",seal_x,seal_y+2,"CertificateSerifBold",24,NAVY)
line(seal_x-17,seal_y-5,seal_x+17,seal_y-5,GOLD,.7)
spaced("CONTRIBUTOR",seal_x,seal_y-18,size=6.2,tracking=.65,color=NAVY)

# Issuer and verifiable contribution details; no facsimile handwritten signature.
left,right=197,W-197
line(left-90,194,left+90,194,GOLD,.9)
spaced("ISSUED BY",left,178,size=8,tracking=1.4,color=GRAY)
centered_at("Sudipta Patra",left,157,"CertificateSerifBold",19,NAVY)
centered_at("Maintainer, HTTP Release Gate",left,140,"CertificateSans",9.2,GRAY)

line(right-90,194,right+90,194,GOLD,.9)
spaced("MERGED CONTRIBUTION",right,178,size=8,tracking=1.05,color=GRAY)
centered_at("CERT_PR_NUMBER_" + "X" * 110,right,157,"CertificateSerifBold",15,NAVY)
centered_at("CERT_MERGE_DATE_" + "X" * 110,right,140,"CertificateSans",9.2,GRAY)

centered("CERT_VERIFY_LINK_" + "X" * 160,104,"CertificateSans",9.1,INK)
centered("Issued in recognition of an open-source contribution. This is not an accredited professional certification.",83,"CertificateSans",8.3,GRAY)
centered("Not a GitHub-issued award.",57,"CertificateSans",8.1,GRAY)

c.linkURL("https://github.com/ppsudipta/HTTP-Release-Gate/pull/CERT_LINK_" + "X" * 80, (140,97,W-140,115), relative=0, thickness=0)
c.showPage()
c.save()
print(filename)
