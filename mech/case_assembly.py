# Fit-check assembly: board (mech/board.step, exported from KiCad with J1, SW1, U1, D7, J2 models
# embedded directly in the PCB footprints) plus both printed case shells.
# Coordinates are in the board's own frame (its top-left corner at 0, 0). The board sits centred on the A4 sheet,
# with its drill origin on that corner, so export the board with:
#   kicad-cli pcb export step --drill-origin --subst-models -o mech/board.step hardware/ghostknob.kicad_pcb
# Run: QT_QPA_PLATFORM=offscreen freecad mech/case_assembly.py
import os, traceback
HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else os.environ.get('GHOSTKNOB_MECH', os.getcwd())

import FreeCAD as App

log = open(os.path.join(HERE, 'case_assembly.log'), 'w')
try:
    import ImportGui
    App.ParamGet("User parameter:BaseApp/Preferences/Mod/Import").SetInt("ImportMode", 0)
    doc = App.newDocument('case_assembly')
    for f in ('board.step', 'case_bottom.step', 'case_top.step'):
        ImportGui.insert(os.path.join(HERE, f), doc.Name)
    doc.recompute()
    objs = list(doc.RootObjects)
    doc.saveAs(os.path.join(HERE, 'case_assembly.FCStd'))
    ImportGui.export(objs, os.path.join(HERE, 'case_assembly.step'))
    log.write('ok %d objects\n' % len(objs))
except Exception:
    log.write(traceback.format_exc())
log.close()
os._exit(0)
