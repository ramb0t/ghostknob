# Amphenol L717SDA15P: DA-15 plug (male), solder cups, straddling the board edge.
# Dimensions from Amphenol customer drawing L717SDXXXP rev 4 (flange thickness 0.80 from TE C-747908).
# Frame = KiCad footprint Connector_Dsub:DSUB-15_Pins_EdgeMount_P2.77mm as a 3D model:
#   X along the pin rows (pin 1 at -X), Y = -(footprint y), Z = 0 at the board top surface.
#   The insulator's rear face sits on the board edge (footprint y = +1.99).
# Run: QT_QPA_PLATFORM=offscreen freecad mech/da15_plug.py
import os, math, traceback

BOARD_T = 1.6
EDGE_Y = 1.99            # board edge, footprint y
ZC = -BOARD_T / 2        # connector centre plane = board mid-plane
FLANGE_W, FLANGE_H, FLANGE_T = 39.20, 12.55, 0.80
HOLE_D, HOLE_PITCH = 3.05, 33.30
SHELL_W_TOP, SHELL_H, SHELL_L, SHELL_ANGLE = 25.25, 8.36, 6.10, 10.0
SHELL_WALL = 0.4
BODY_W, BODY_H, BODY_L = 27.70, 10.72, 4.10   # BODY_L: flange front face to insulator rear face
CUP_D, CUP_L, CUP_WALL = 1.50, 3.35, 0.20
PITCH, ROW_GAP = 2.77, 2.84
PIN_D = 1.0

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else os.environ.get('GHOSTKNOB_MECH', os.getcwd())
log = open(os.path.join(HERE, 'da15_plug.log'), 'w')
try:
    import FreeCAD as App, Part
    V = App.Vector
    ky = lambda y: -y
    front = EDGE_Y + BODY_L                     # flange front face, footprint y
    fl_back = front - FLANGE_T

    def yblock(x0, x1, y0, y1, z0, z1):         # footprint-y range
        a, b = sorted((ky(y0), ky(y1)))
        return Part.makeBox(x1 - x0, b - a, z1 - z0, V(x0, a, z0))

    # insulator + back shell behind the flange
    body = yblock(-BODY_W / 2, BODY_W / 2, EDGE_Y, fl_back, ZC - BODY_H / 2, ZC + BODY_H / 2)
    # flange with clear holes
    flange = yblock(-FLANGE_W / 2, FLANGE_W / 2, fl_back, front, ZC - FLANGE_H / 2, ZC + FLANGE_H / 2)
    for sx in (-1, 1):
        flange = flange.cut(Part.makeCylinder(HOLE_D / 2, 3, V(sx * HOLE_PITCH / 2, ky(fl_back) + 1, ZC), V(0, -1, 0)))

    # D shell: wide side up (row of 8, pins 1-8 on the board top)
    def dprofile(inset):
        t = math.tan(math.radians(SHELL_ANGLE))
        wt = SHELL_W_TOP / 2 - inset
        wb = wt - (SHELL_H - 2 * inset) * t
        zt, zb = ZC + SHELL_H / 2 - inset, ZC - SHELL_H / 2 + inset
        y = ky(front)
        w = Part.makePolygon([V(-wt, y, zt), V(wt, y, zt), V(wb, y, zb), V(-wb, y, zb), V(-wt, y, zt)])
        f = Part.Face(w)
        return f
    shell = dprofile(0).extrude(V(0, -SHELL_L, 0))
    shell = shell.cut(dprofile(SHELL_WALL).extrude(V(0, -(SHELL_L + 0.1), 0)))
    try:
        shell = shell.makeFillet(0.8, [e for e in shell.Edges if abs(e.tangentAt(e.FirstParameter).y) > 0.99 and e.Length > SHELL_L - 0.01][:4])
    except Exception:
        pass
    # front insulator inside the shell, recessed 1.5 mm, with pins
    ins = dprofile(SHELL_WALL + 0.05).extrude(V(0, -(SHELL_L - 1.5), 0))
    pins = []
    rows = [(8, -PITCH * 3.5, ZC + ROW_GAP / 2), (7, -PITCH * 3.0, ZC - ROW_GAP / 2)]
    for n, x0, z in rows:
        for i in range(n):
            pins.append(Part.makeCylinder(PIN_D / 2, SHELL_L - 0.6, V(x0 + i * PITCH, ky(front), z), V(0, -1, 0)))
    # solder cups over the board: backs on the board surfaces, open side outward
    cups = []
    zr = [(8, -PITCH * 3.5, CUP_D / 2, +1), (7, -PITCH * 3.0, -BOARD_T - CUP_D / 2, -1)]
    for n, x0, z, side in zr:
        for i in range(n):
            x = x0 + i * PITCH
            c = Part.makeCylinder(CUP_D / 2, CUP_L, V(x, ky(EDGE_Y), z), V(0, 1, 0))
            c = c.cut(Part.makeCylinder(CUP_D / 2 - CUP_WALL, CUP_L - 0.6, V(x, ky(EDGE_Y - 0.6), z), V(0, 1, 0)))
            c = c.cut(Part.makeBox(CUP_D + 0.2, CUP_L - 0.6, CUP_D, V(x - CUP_D / 2 - 0.1, ky(EDGE_Y - 0.6), z if side > 0 else z - CUP_D)))
            cups.append(c)

    doc = App.newDocument('da15_plug')
    parts = [('insulator', body.fuse(ins), (0.08, 0.08, 0.08)),
             ('shell', flange.fuse(shell), (0.80, 0.80, 0.82)),
             ('contacts', Part.makeCompound(pins + cups), (0.85, 0.70, 0.30))]
    objs = []
    for name, shp, col in parts:
        o = doc.addObject('Part::Feature', name)
        o.Shape = shp
        log.write('%s valid %s vol %.1f\n' % (name, shp.isValid(), shp.Volume))
        objs.append((o, col))
    doc.recompute()
    for o, col in objs:
        o.ViewObject.ShapeColor = col
    doc.saveAs(os.path.join(HERE, 'da15_plug.FCStd'))
    import ImportGui
    ImportGui.export([o for o, c in objs], os.path.join(HERE, 'da15_plug.step'))
    log.write('ok\n')
except Exception:
    log.write(traceback.format_exc())
log.close()
os._exit(0)
