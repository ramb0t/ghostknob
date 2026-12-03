# Fit-check assembly with the OLED top shell variant.
# Board export: see case_assembly.py.
# Run: QT_QPA_PLATFORM=offscreen freecad mech/case_assembly_oled.py
import os, traceback
HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else os.environ.get('GHOSTKNOB_MECH', os.getcwd())

import FreeCAD as App

log = open(os.path.join(HERE, 'case_assembly_oled.log'), 'w')
try:
    import ImportGui
    App.ParamGet("User parameter:BaseApp/Preferences/Mod/Import").SetInt("ImportMode", 0)
    doc = App.newDocument('case_assembly_oled')
    for f in ('board.step', 'case_bottom.step', 'case_top_oled.step', 'oled_096.step'):
        ImportGui.insert(os.path.join(HERE, f), doc.Name)
    doc.recompute()
    objs = list(doc.RootObjects)
    doc.saveAs(os.path.join(HERE, 'case_assembly_oled.FCStd'))
    ImportGui.export(objs, os.path.join(HERE, 'case_assembly_oled.step'))
    log.write('ok %d objects\n' % len(objs))
except Exception:
    log.write(traceback.format_exc())
log.close()
os._exit(0)
