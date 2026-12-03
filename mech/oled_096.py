# 0.96" 128x64 SSD1306 I2C OLED module (FPC UT-0206-P05), header removed, placed where case_top_oled holds it.
# Reference model for the fit check only: dimensions from the module drawing, positions from case_common.py.
# Run: QT_QPA_PLATFORM=offscreen freecad mech/oled_096.py
import os, traceback
HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else os.environ.get('GHOSTKNOB_MECH', os.getcwd())
PART = 'oled_096'
PCB_W, PCB_H = 27.5, 27.8
PAD_PITCH, PAD_D, PAD_FROM_TOP = 2.54, 1.7, 2.0     # 4 header holes in line with the mounting holes
log = open(os.path.join(HERE, PART + '.log'), 'w')
try:
    exec(open(os.path.join(HERE, 'case_common.py')).read())
    gx0, gx1, gy0, gy1 = oled_glass_box()
    glass_top, pcb_face, pcb_back = oled_z()
    cy = (gy0 + gy1) / 2
    pcb = rbox(OLED_X - PCB_W / 2, OLED_X + PCB_W / 2, cy - PCB_H / 2, cy + PCB_H / 2, pcb_back, pcb_face)
    for (x, y) in oled_holes():
        pcb = pcb.cut(Part.makeCylinder(OLED_HOLE_D / 2, 5, V(x, ky(y), pcb_back - 1)))
    py = cy - PCB_H / 2 + PAD_FROM_TOP          # header edge faces the nose (small KiCad y)
    for i in range(4):
        x = OLED_X + (i - 1.5) * PAD_PITCH
        pcb = pcb.cut(Part.makeCylinder(0.5, 5, V(x, ky(py), pcb_back - 1)))
    glass = rbox(gx0, gx1, gy0, gy1, pcb_face + OLED_TAPE, glass_top)
    wy0 = gy0 + OLED_VA_FROM_HEADER
    active = rbox(OLED_X - 21.744 / 2, OLED_X + 21.744 / 2, wy0 + 1.0, wy0 + 1.0 + 10.864, glass_top, glass_top + 0.01)
    doc = App.newDocument(PART)
    objs = []
    for name, shp, col in (('oled_pcb', pcb, (0.05, 0.25, 0.65)), ('oled_glass', glass, (0.05, 0.05, 0.06)),
                           ('oled_active', active, (0.30, 0.55, 0.95))):
        o = doc.addObject('Part::Feature', name)
        o.Shape = shp
        objs.append(o)
    doc.recompute()
    for o, (_, _, col) in zip(objs, (('', '', (0.05, 0.25, 0.65)), ('', '', (0.05, 0.05, 0.06)), ('', '', (0.30, 0.55, 0.95)))):
        o.ViewObject.ShapeColor = col
    log.write('valid %s %s\n' % (pcb.isValid(), glass.isValid()))
    doc.saveAs(os.path.join(HERE, PART + '.FCStd'))
    import ImportGui
    ImportGui.export(objs, os.path.join(HERE, PART + '.step'))
    log.write('ok\n')
except Exception:
    log.write(traceback.format_exc())
log.close()
os._exit(0)
