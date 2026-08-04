#!/usr/bin/env python3
"""
SAINT PARK DISPLAY v2 — Impact-inspired heavy condensed display face.
Glyphs authored as overlapping positive/negative parts, flattened to clean
single outlines via Skia pathops (union positives, subtract negatives).
"""
import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen

UPM  = 1000
CAP  = 700
OVR  = 10
DESC = -150
STEM = 150
HBAR = 118
SB   = 14
CW   = 452
RW   = 486
R    = 165

# ---------------- part builders (all just filled shapes) ----------------
def P_rect(x0, y0, x1, y1):
    p = pathops.Path()
    p.moveTo(x0, y0); p.lineTo(x1, y0); p.lineTo(x1, y1); p.lineTo(x0, y1); p.close()
    return p

def P_poly(*pts):
    p = pathops.Path()
    p.moveTo(*pts[0])
    for pt in pts[1:]: p.lineTo(*pt)
    p.close()
    return p

def P_rrect(x0, y0, x1, y1, rTL=0, rTR=0, rBR=0, rBL=0):
    """rounded rect using quadratic corners (2 quads per corner for fuller shoulders)"""
    p = pathops.Path()
    k = 0.55  # shoulder fullness
    p.moveTo(x0 + rBL, y0)
    p.lineTo(x1 - rBR, y0)
    if rBR:
        p.quadTo(x1 - rBR*(1-k), y0, x1 - rBR*0.29, y0 + rBR*0.29)
        p.quadTo(x1, y0 + rBR*(1-k), x1, y0 + rBR)
    p.lineTo(x1, y1 - rTR)
    if rTR:
        p.quadTo(x1, y1 - rTR*(1-k), x1 - rTR*0.29, y1 - rTR*0.29)
        p.quadTo(x1 - rTR*(1-k), y1, x1 - rTR, y1)
    p.lineTo(x0 + rTL, y1)
    if rTL:
        p.quadTo(x0 + rTL*(1-k), y1, x0 + rTL*0.29, y1 - rTL*0.29)
        p.quadTo(x0, y1 - rTL*(1-k), x0, y1 - rTL)
    p.lineTo(x0, y0 + rBL)
    if rBL:
        p.quadTo(x0, y0 + rBL*(1-k), x0 + rBL*0.29, y0 + rBL*0.29)
        p.quadTo(x0 + rBL*(1-k), y0, x0 + rBL, y0)
    p.close()
    return p

GLYPHS = {}
def G(name, adv, pos, neg=()):
    GLYPHS[name] = (adv, list(pos), list(neg))

x0, x1 = SB, CW - SB
rx0, rx1 = SB, RW - SB
MID = (CAP - HBAR) / 2  # middle bar bottom

# ---------------- straight caps ----------------
G('I', STEM + 2*SB, [P_rect(SB, 0, SB + STEM, CAP)])
G('E', CW, [P_rect(x0, 0, x0 + STEM, CAP),
            P_rect(x0, CAP - HBAR, x1, CAP),
            P_rect(x0, MID, x1 - 16, MID + HBAR),
            P_rect(x0, 0, x1, HBAR)])
G('F', CW, [P_rect(x0, 0, x0 + STEM, CAP),
            P_rect(x0, CAP - HBAR, x1, CAP),
            P_rect(x0, MID, x1 - 16, MID + HBAR)])
G('L', CW - 20, [P_rect(x0, 0, x0 + STEM, CAP),
                 P_rect(x0, 0, CW - 20 - SB, HBAR)])
G('H', CW, [P_rect(x0, 0, x0 + STEM, CAP),
            P_rect(x1 - STEM, 0, x1, CAP),
            P_rect(x0, MID, x1, MID + HBAR)])
G('T', CW, [P_rect(x0, CAP - HBAR, x1, CAP),
            P_rect((CW - STEM)/2, 0, (CW + STEM)/2, CAP)])

# ---------------- round caps ----------------
def ring(xa, xb, yb, yt, r_out, r_in):
    return (P_rrect(xa, yb, xb, yt, r_out, r_out, r_out, r_out),
            P_rrect(xa + STEM, yb + HBAR, xb - STEM, yt - HBAR, r_in, r_in, r_in, r_in))

o_out, o_in = ring(rx0, rx1, -OVR, CAP + OVR, R, 70)
G('O', RW, [o_out], [o_in])
G('Q', RW, [o_out, P_poly((rx1 - 200, 150), (rx1 - 96, 150), (rx1 + 4, -60), (rx1 - 100, -60))],
           [o_in])
G('C', RW, [o_out], [o_in, P_rect(rx1 - STEM - 10, 200, rx1 + 12, CAP - 200)])
G('G', RW, [o_out, P_rect(rx1 - STEM, 220, rx1, 220 + HBAR + 40),
            P_rect(rx1 - STEM - 70, 220, rx1, 220 + HBAR)],
           [o_in.__copy__() if hasattr(o_in,'__copy__') else o_in,
            P_rect(rx1 - STEM - 10, 220 + HBAR + 40, rx1 + 12, CAP - 200)])
G('D', RW, [P_rrect(rx0, 0, rx1, CAP, 0, R + 30, R + 30, 0)],
           [P_rrect(rx0 + STEM, HBAR, rx1 - STEM, CAP - HBAR, 0, 80, 80, 0)])
G('U', RW, [P_rrect(rx0, -OVR, rx1, CAP, 0, 0, R, R)],
           [P_rrect(rx0 + STEM, HBAR - OVR, rx1 - STEM, CAP + 2, 0, 0, 70, 70)])
JW = 400
G('J', JW, [P_rrect(JW - SB - 348, -OVR, JW - SB, CAP, 0, 0, R - 40, R - 40),],
           [P_rrect(JW - SB - 348 + STEM, HBAR - OVR, JW - SB - STEM, CAP + 2, 0, 0, 60, 60),
            P_rect(JW - SB - 350, HBAR + 160, JW - SB - STEM, CAP + 2)])
BW = CW + 14
G('B', BW, [P_rrect(x0, 0, BW - SB, CAP, 0, R - 40, R - 40, 0)],
           [P_rrect(x0 + STEM, HBAR, BW - SB - STEM, MID, 0, 60, 60, 0),
            P_rrect(x0 + STEM, MID + HBAR, BW - SB - STEM, CAP - HBAR, 0, 60, 60, 0)])
G('P', BW, [P_rect(x0, 0, x0 + STEM, CAP),
            P_rrect(x0, CAP - 390, BW - SB, CAP, 0, R - 40, R - 40, 0)],
           [P_rrect(x0 + STEM, CAP - 390 + HBAR, BW - SB - STEM, CAP - HBAR, 0, 60, 60, 0)])
G('R', BW, [P_rrect(x0, CAP - 400, BW - SB, CAP, 0, R - 40, R - 40, 0),
            P_rect(x0, 0, x0 + STEM, CAP),
            P_poly((BW/2 - 88, CAP - 400 + 60), (BW/2 + 66, CAP - 400 + 60),
                   (BW - SB, 0), (BW - SB - 160, 0))],
           [P_rrect(x0 + STEM, CAP - 400 + HBAR, BW - SB - STEM, CAP - HBAR, 0, 60, 60, 0)])
G('S', CW, [P_rrect(x0, 322, x1, CAP + OVR, R - 25, R - 25, 60, 60),
            P_rrect(x0, -OVR, x1, 378, 60, 60, R - 25, R - 25)],
           [P_rrect(x0 + STEM, 322 + 96, x1 - STEM, CAP + OVR - HBAR, 60, 60, 30, 30),
            P_rrect(x0 + STEM, HBAR - OVR, x1 - STEM, 378 - 96, 30, 30, 60, 60),
            P_poly((x1 + 6, 432), (x1 + 6, 552), (x1 - STEM - 26, 505), (x1 - STEM - 26, 400)),
            P_poly((x0 - 6, 268), (x0 - 6, 148), (x0 + STEM + 26, 195), (x0 + STEM + 26, 300))])

# ---------------- diagonal caps ----------------
AW = CW + 46
G('A', AW, [P_poly((4, 0), (180, 0), (AW/2, CAP - 208), (AW - 180, 0), (AW - 4, 0),
                   (AW/2 + 106, CAP), (AW/2 - 106, CAP)),
            P_poly((AW/2 - 150, 118), (AW/2 + 150, 118), (AW/2 + 110, 236), (AW/2 - 110, 236))],
           [P_poly((AW/2 - 44, 354), (AW/2 + 44, 354), (AW/2, 470))])
GLYPHS['A'] = (AW, [P_poly((4, 0), (180, 0), (AW/2, CAP - 208), (AW - 180, 0), (AW - 4, 0),
                           (AW/2 + 106, CAP), (AW/2 - 106, CAP)),
                    P_poly((AW/2 - 160, 118), (AW/2 + 160, 118), (AW/2 + 116, 236), (AW/2 - 116, 236))],
                   [])
G('V', AW, [P_poly((4, CAP), (180, CAP), (AW/2, 208), (AW - 180, CAP), (AW - 4, CAP),
                   (AW/2 + 106, 0), (AW/2 - 106, 0))])
WW = 660
G('W', WW, [P_poly((4, CAP), (166, CAP), (WW*0.30, 196), (WW/2 - 10, CAP), (WW/2 + 10, CAP),
                   (WW*0.70, 196), (WW - 166, CAP), (WW - 4, CAP),
                   (WW*0.775, 0), (WW*0.625, 0), (WW/2, CAP - 250),
                   (WW*0.375, 0), (WW*0.225, 0))])
MW = 640
G('M', MW, [P_poly((SB, 0), (SB, CAP), (SB + STEM + 80, CAP), (MW/2, 240),
                   (MW - SB - STEM - 80, CAP), (MW - SB, CAP), (MW - SB, 0),
                   (MW - SB - STEM, 0), (MW - SB - STEM, CAP - 270),
                   (MW/2 + 70, 0), (MW/2 - 70, 0),
                   (SB + STEM, CAP - 270), (SB + STEM, 0))])
NW = CW + 44
G('N', NW, [P_poly((SB, 0), (SB, CAP), (SB + STEM + 18, CAP),
                   (NW - SB - STEM, 218), (NW - SB - STEM, CAP), (NW - SB, CAP),
                   (NW - SB, 0), (NW - SB - STEM - 18, 0),
                   (SB + STEM, CAP - 218), (SB + STEM, 0))])
KW = CW + 24
G('K', KW, [P_rect(SB, 0, SB + STEM, CAP),
            P_poly((SB + 40, 330), (SB + 40, 480), (KW - SB - 168, CAP), (KW - SB, CAP)),
            P_poly((SB + 40, 470), (SB + 40, 320), (KW - SB - 168, 0), (KW - SB, 0))])
XW = CW + 44
G('X', XW, [P_poly((SB, CAP), (SB + 184, CAP), (XW/2, CAP/2 + 100),
                   (XW - SB - 184, CAP), (XW - SB, CAP), (XW/2 + 100, CAP/2),
                   (XW - SB, 0), (XW - SB - 184, 0), (XW/2, CAP/2 - 100),
                   (SB + 184, 0), (SB, 0), (XW/2 - 100, CAP/2))])
YW = CW + 34
G('Y', YW, [P_poly((SB, CAP), (SB + 184, CAP), (YW/2, CAP - 258),
                   (YW - SB - 184, CAP), (YW - SB, CAP),
                   (YW/2 + STEM/2, CAP - 258 - 132), (YW/2 + STEM/2, 0),
                   (YW/2 - STEM/2, 0), (YW/2 - STEM/2, CAP - 258 - 132))])
G('Z', CW, [P_rect(x0, CAP - HBAR, x1, CAP),
            P_rect(x0, 0, x1, HBAR),
            P_poly((x0, HBAR), (x0 + 196, HBAR), (x1, CAP - HBAR), (x1 - 196, CAP - HBAR))])

# ---------------- digits ----------------
G('zero', RW, [o_out], [o_in])
G('one', 340, [P_poly((340 - SB - STEM, 0), (340 - SB - STEM, CAP - 330),
                      (340 - SB - STEM - 112, CAP - 330), (340 - SB - STEM - 112, CAP - 186),
                      (340 - SB - STEM, CAP), (340 - SB, CAP), (340 - SB, 0))])
G('two', CW, [P_rrect(x0, CAP - 356, x1, CAP + OVR, R - 40, R - 40, 60, 0),
              P_poly((x0, HBAR), (x0 + 180, HBAR), (x1, CAP - 356 + 60), (x1 - STEM - 20, CAP - 356 + 30)),
              P_rect(x0, 0, x1, HBAR)],
             [P_rrect(x0 + STEM, CAP - 356 + 96, x1 - STEM, CAP + OVR - HBAR, 40, 40, 30, 0),
              P_rect(x0 - 4, CAP - 356 - 4, x0 + STEM - 44, CAP - 356 + 128)])
G('three', CW, [P_rrect(x0, CAP - 360, x1, CAP + OVR, 70, R - 40, R - 40, 0),
                P_rrect(x0, -OVR, x1, 360, 0, R - 40, R - 40, 70)],
               [P_rrect(x0 + STEM - 40, CAP - 360 + 92, x1 - STEM, CAP + OVR - HBAR, 40, 50, 50, 0),
                P_rect(x0 - 4, CAP - 360 - 4, x0 + STEM - 52, CAP - 360 + 120),
                P_rrect(x0 + STEM - 40, HBAR, x1 - STEM, 360 - 92, 0, 50, 50, 40),
                P_rect(x0 - 4, 240, x0 + STEM - 52, 360 + 4)])
FW = CW + 22
G('four', FW, [P_poly((SB + 168, CAP), (SB + 344, CAP), (SB + 152, 306), (FW - SB, 306),
                      (FW - SB, 188), (SB, 188), (SB, 306)),
               P_rect(FW - SB - STEM - 34, 0, FW - SB - 34, CAP)])
GLYPHS['four'] = (FW, [P_poly((SB, 188), (FW - SB, 188), (FW - SB, 306), (SB, 306)),
                       P_poly((SB, 306), (SB + 168, CAP), (SB + 344, CAP), (SB + 176, 306)),
                       P_rect(FW - SB - STEM - 34, 0, FW - SB - 34, CAP)], [])
G('five', CW, [P_rrect(x0, CAP - HBAR, x1 - 12, CAP, 40, 0, 0, 0),
               P_rect(x0, CAP - 330, x0 + STEM, CAP),
               P_rect(x0, CAP - 330, x1, CAP - 330 + HBAR + 16),
               P_rrect(x1 - STEM, 60, x1, CAP - 330 + HBAR, 0, 0, 100, 0),
               P_rrect(x0, -OVR, x1, HBAR + 40, 0, 0, 110, 110)])
G('six', RW, [o_out],
             [P_rrect(rx0 + STEM, HBAR - OVR, rx1 - STEM, 396, 40, 40, 70, 70),
              P_rrect(rx0 + STEM, 396 + 100, rx1 - STEM + 14, CAP + OVR - HBAR, 40, 0, 50, 40),
              P_rect(rx1 - STEM + 6, 396 + 100, rx1 + 12, CAP - 240)])
G('seven', CW - 6, [P_rect(x0, CAP - HBAR, CW - 6 - SB, CAP),
                    P_poly((x0 + 66, 0), (x0 + 250, 0), (CW - 6 - SB, CAP - HBAR),
                           (CW - 6 - SB - 184, CAP - HBAR))])
G('eight', RW, [P_rrect(rx0, -OVR, rx1, CAP + OVR, R - 20, R - 20, R - 20, R - 20)],
               [P_rrect(rx0 + STEM, CAP/2 + 44, rx1 - STEM, CAP + OVR - HBAR, 50, 50, 40, 40),
                P_rrect(rx0 + STEM, HBAR - OVR, rx1 - STEM, CAP/2 - 44, 40, 40, 50, 50)])
G('nine', RW, [o_out],
              [P_rrect(rx0 + STEM, CAP - 396, rx1 - STEM, CAP + OVR - HBAR, 70, 70, 40, 40),
               P_rrect(rx0 + STEM - 14, HBAR - OVR, rx1 - STEM, CAP - 396 - 100, 40, 50, 40, 0),
               P_rect(rx0 - 12, 240, rx0 + STEM - 6, CAP - 396 - 100)])

# ---------------- punctuation ----------------
DOT = 158
G('period', DOT + 2*SB, [P_rect(SB, 0, SB + DOT, DOT)])
G('comma', DOT + 2*SB, [P_poly((SB, 200), (SB + DOT, 200), (SB + 100, -108), (SB, -108))])
GLYPHS['comma'] = (DOT + 2*SB, [P_poly((SB, 0), (SB, 200), (SB + DOT, 200), (SB + DOT, 60),
                                       (SB + 66, -110), (SB, -110))], [])
G('colon', DOT + 2*SB, [P_rect(SB, 0, SB + DOT, DOT), P_rect(SB, 300, SB + DOT, 300 + DOT)])
G('semicolon', DOT + 2*SB, [P_rect(SB, 300, SB + DOT, 300 + DOT),
                            P_poly((SB, 0), (SB, 200), (SB + DOT, 200), (SB + DOT, 60),
                                   (SB + 66, -110), (SB, -110))])
G('exclam', DOT + 2*SB, [P_rect(SB, 0, SB + DOT, DOT),
                         P_poly((SB + 8, DOT + 96), (SB + DOT - 8, DOT + 96), (SB + DOT, CAP), (SB, CAP))])
QW = CW - 30
G('question', QW, [P_rrect(SB, CAP - HBAR - 40, QW - SB - 4, CAP + OVR, 110, 110, 0, 0),
                   P_rrect(SB, CAP - 250, SB + STEM - 20, CAP, 90, 0, 0, 0),
                   P_rrect(QW - SB - STEM, CAP - 340, QW - SB, CAP, 0, 90, 0, 0),
                   P_poly((QW - SB - STEM, CAP - 340), (QW - SB, CAP - 340),
                          (QW/2 + STEM/2 + 10, DOT + 96), (QW/2 - STEM/2 + 10, DOT + 96)),
                   P_rect(QW/2 - DOT/2, 0, QW/2 + DOT/2, DOT)])
G('hyphen', 330, [P_rect(SB, CAP/2 - HBAR/2, 330 - SB, CAP/2 + HBAR/2)])
G('endash', 450, [P_rect(SB, CAP/2 - HBAR/2, 450 - SB, CAP/2 + HBAR/2)])
G('emdash', 640, [P_rect(SB, CAP/2 - HBAR/2, 640 - SB, CAP/2 + HBAR/2)])
G('quotesingle', 140 + 2*SB, [P_poly((SB, CAP - 240), (SB + 100, CAP - 240), (SB + 140, CAP), (SB, CAP))])
G('quotedbl', 320 + 2*SB, [P_poly((SB, CAP - 240), (SB + 100, CAP - 240), (SB + 140, CAP), (SB, CAP)),
                           P_poly((SB + 180, CAP - 240), (SB + 280, CAP - 240), (SB + 320, CAP), (SB + 180, CAP))])
G('parenleft', 336, [P_rrect(SB, DESC + 24, 336 - SB, CAP + 24, 150, 0, 0, 150)],
                    [P_rrect(SB + STEM - 26, DESC + 24 + 94, 336 - SB + 8, CAP + 24 - 94, 90, 0, 0, 90)])
G('parenright', 336, [P_rrect(SB, DESC + 24, 336 - SB, CAP + 24, 0, 150, 150, 0)],
                     [P_rrect(SB - 8, DESC + 24 + 94, 336 - SB - STEM + 26, CAP + 24 - 94, 0, 90, 90, 0)])
G('slash', 410, [P_poly((SB, DESC), (SB + 154, DESC), (410 - SB, CAP), (410 - SB - 154, CAP))])
G('plus', CW, [P_rect(x0, CAP/2 - HBAR/2, x1, CAP/2 + HBAR/2),
               P_rect((CW - HBAR)/2, CAP/2 - 172, (CW + HBAR)/2, CAP/2 + 172)])
G('equal', CW, [P_rect(x0, CAP/2 + 42, x1, CAP/2 + 42 + HBAR),
                P_rect(x0, CAP/2 - 42 - HBAR, x1, CAP/2 - 42)])
G('space', 248, [])

# ---------------- flatten + build ----------------
def flatten(pos, neg):
    if not pos: return None
    u = pathops.Path()
    for p in pos:
        u = pathops.op(u, p, pathops.PathOp.UNION, fix_winding=True)
    for n in neg:
        u = pathops.op(u, n, pathops.PathOp.DIFFERENCE, fix_winding=True)
    u.simplify(fix_winding=True)
    return u

def build(path_ttf):
    glyph_order = ['.notdef'] + sorted(GLYPHS.keys())
    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder(glyph_order)

    AGL = {'zero':'0','one':'1','two':'2','three':'3','four':'4','five':'5','six':'6',
           'seven':'7','eight':'8','nine':'9','period':'.','comma':',','colon':':',
           'semicolon':';','exclam':'!','question':'?','hyphen':'-','endash':'–',
           'emdash':'—','quotesingle':"'",'quotedbl':'"','parenleft':'(',
           'parenright':')','slash':'/','plus':'+','equal':'=','space':' '}
    cmap = {}
    for name in GLYPHS:
        if len(name) == 1 and name.isalpha():
            cmap[ord(name)] = name
            cmap[ord(name.lower())] = name
        elif name in AGL:
            cmap[ord(AGL[name])] = name
    fb.setupCharacterMap(cmap)

    glyphs, metrics = {}, {}
    nd = flatten([P_rect(50, 0, 450, CAP)], [P_rect(120, 70, 380, CAP - 70)])
    pen = TTGlyphPen(None); nd.draw(Cu2QuPen(pen, 1.0))
    glyphs['.notdef'] = pen.glyph(); metrics['.notdef'] = (500, 50)

    for name, (adv, pos, neg) in GLYPHS.items():
        flat = flatten(pos, neg)
        pen = TTGlyphPen(None)
        if flat is not None:
            flat.draw(Cu2QuPen(pen, 1.0))
        g = pen.glyph()
        glyphs[name] = g
        lsb = 0
        if flat is not None:
            b = flat.bounds
            lsb = int(b[0]) if b else 0
        metrics[name] = (int(adv), lsb)

    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=CAP + 110, descent=DESC - 40)
    fb.setupOS2(sTypoAscender=CAP + 110, sTypoDescender=DESC - 40, sTypoLineGap=60,
                usWinAscent=CAP + 130, usWinDescent=abs(DESC) + 60,
                sxHeight=520, sCapHeight=CAP,
                achVendID='StPk', usWeightClass=900, usWidthClass=3)
    fb.setupNameTable({
        'familyName': 'Saint Park Display',
        'styleName': 'Heavy',
        'uniqueFontIdentifier': 'SaintParkDisplay-Heavy-0.2',
        'fullName': 'Saint Park Display Heavy',
        'psName': 'SaintParkDisplay-Heavy',
        'version': 'Version 0.200',
        'manufacturer': 'Saint Park',
        'designer': 'Saint Park',
        'copyright': '(c) 2026 Saint Park. All rights reserved.',
    })
    fb.setupPost()
    fb.save(path_ttf)
    print('saved', path_ttf, '| glyphs:', len(glyph_order))

if __name__ == '__main__':
    build('/root/sp-font/SaintParkDisplay-Heavy.ttf')
