# Printed case, bottom shell.  Dimensions live in case_common.py.
# Run: QT_QPA_PLATFORM=offscreen freecad mech/case_bottom.py
import os, sys, json, traceback
HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else os.environ.get('GHOSTKNOB_MECH', os.getcwd())
PART = 'case_bottom'
COLOR = (0.55, 0.57, 0.60)          # grey PLA
log = open(os.path.join(HERE, PART + '.log'), 'w')
try:
    exec(open(os.path.join(HERE, 'case_common.py')).read())
    bottom, top = build()
    shape = bottom if PART == 'case_bottom' else top
    log.write('valid %s solids %d\n' % (shape.isValid(), len(shape.Solids)))
    log.write(json.dumps(measure(shape)) + '\n')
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
