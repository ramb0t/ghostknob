# Printed case, top shell variant with a window for a 0.96" 128x64 OLED held on four heat-stake posts under the roof.  Dimensions live in case_common.py.
# Run: QT_QPA_PLATFORM=offscreen freecad mech/case_top_oled.py
import os, sys, json, traceback
HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else os.environ.get('GHOSTKNOB_MECH', os.getcwd())
PART = 'case_top_oled'
COLOR = (0.55, 0.57, 0.60)          # grey PLA
log = open(os.path.join(HERE, PART + '.log'), 'w')
try:
    exec(open(os.path.join(HERE, 'case_common.py')).read())
    bottom, top = build(oled=True)
    shape = bottom if PART == 'case_bottom' else top
    log.write('valid %s solids %d\n' % (shape.isValid(), len(shape.Solids)))
    log.write(json.dumps(measure(shape)) + '\n')
    # fit check: the worst-case module envelope must not touch the shells or any board part
    glass, pcb = oled_module_envelope()
    env = glass.fuse(pcb)
    log.write('envelope x %.1f..%.1f  KiCad y %.1f..%.1f  z %.2f..%.2f\n' % (
        env.BoundBox.XMin, env.BoundBox.XMax, -env.BoundBox.YMax, -env.BoundBox.YMin, env.BoundBox.ZMin, env.BoundBox.ZMax))
    log.write('envelope overlap with top shell %.4f mm3, bottom shell %.4f mm3\n' % (
        env.common(top).Volume, env.common(bottom).Volume))
    brd = Part.Shape()
    brd.read(os.path.join(HERE, 'board.step'))
    worst = None
    for so in brd.Solids:
        if so.BoundBox.ZMax < BOARD_TOP + 0.05:
            continue
        d = pcb.distToShape(so)[0]
        if worst is None or d < worst[0]:
            bb = so.BoundBox
            worst = (d, bb.XMin, bb.XMax, -bb.YMax, -bb.YMin, bb.ZMax)
    top_hits = sum(top.common(so).Volume for so in brd.Solids if so.BoundBox.ZMax > BOARD_TOP + 0.05)
    log.write('top shell overlap with board parts %.4f mm3\n' % top_hits)
    log.write('OLED holes (KiCad): %s\n' % ', '.join('(%.2f, %.2f)' % h for h in oled_holes()))
    log.write('OLED glass face z %.2f, PCB face %.2f, PCB back %.2f\n' % oled_z())
    log.write('closest board part to the envelope: %.2f mm (x %.1f..%.1f, KiCad y %.1f..%.1f, top z %.2f)\n' % worst)
    doc = App.newDocument(PART)
    obj = doc.addObject('Part::Feature', PART)
    obj.Shape = shape
    doc.recompute()
    try:
        obj.ViewObject.ShapeColor = COLOR
    except Exception:
        pass
    doc.saveAs(os.path.join(HERE, PART + '.FCStd'))
    try:
        import ImportGui
        ImportGui.export([obj], os.path.join(HERE, PART + '.step'))
    except Exception:
        import Import
        Import.export([obj], os.path.join(HERE, PART + '.step'))
    log.write('ok\n')
except Exception:
    log.write(traceback.format_exc())
log.close()
os._exit(0)
