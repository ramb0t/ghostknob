# Shared geometry for the two printed case shells (case_bottom.py, case_top.py).
# Coordinates follow the board: X = KiCad x, Y = -KiCad y, Z up, board underside at Z=0.
# The D-sub end is the front (-Y).  All dimensions in mm.

# --- board ---
BOARD_T = 1.6
BOARD_TOP = BOARD_T
HOLES = [(4.0, 32.0), (48.0, 32.0), (4.0, 61.5), (48.0, 61.5)]   # KiCad coords, M2.5 NPTH

# --- shell ---
CL = 0.35            # gap between board edge and inner wall
WALL = 1.8
FLOOR = 1.8
ROOF = 1.8
Z_BOT = -7.0         # outer bottom (deep enough to enclose the D-sub flange)
TALLEST = 12.1       # C16 top above the board underside (from the board STEP)
Z_TOP = TALLEST + 0.7 + ROOF   # outer top
Z_SPLIT = BOARD_TOP  # shells meet at the board's top surface

# --- D-sub: Amphenol L717SDA15P solder-cup plug straddling the board edge (see da15_plug.py) ---
DSUB_X = 26.0
DSUB_ZC = BOARD_T / 2          # connector centred on the board mid-plane
FLANGE_W, FLANGE_H = 39.2, 12.55
BODY_FROM = 78.0               # insulator rear face on the board edge (KiCad y)
FLANGE_FRONT = BODY_FROM + 4.1 # KiCad y of the flange front face = case front face
FLANGE_POCKET = 0.8 + 0.2      # flange thickness + slack
BODY_W, BODY_H = 27.7, 10.72   # insulator and back shell behind the flange
FIT = 0.25                     # clearance around connector parts
HEAD_SIDE = 1.9                # wall beside the flange
CORNER_R = 2.0                 # rounding of the outer vertical edges

# --- openings (KiCad coords) ---
USB_Y, USB_Z = 12.0, 4.35      # SuperMini USB-C centre (module on the board top)
USB_W, USB_H = 12.6, 7.2       # room for a plug overmould
USB_RECESS = 0.9               # thinner wall around the USB opening
SW_Y0, SW_Y1 = 41.3, 44.7      # slide-switch actuator: 1.3 wide + 1.6 travel, centred on SW1
SW_Z0, SW_Z1 = 1.5, 3.9
SW_RECESS_WALL = 0.6           # wall left at the switch so the actuator (x=52.45) is within 0.5 mm of the surface
SW_RECESS = (39.8, 46.2, 0.4, 5.0)   # y0, y1, z0, z1 of the outside recess
J2_Y, J2_HALF_W = 52.0, 3.3    # Qwiic socket
J2_Z0, J2_Z1 = 1.5, 5.4
# Side-emitting RGB status LED (D7: Lite-On LTST-S310F3WT at board (32.21, 1.05), lens protruding to y=-0.25)
LED_X = 32.21
LED_Z = 2.10                   # lens centre (Z=1.60..2.60 in the board STEP)
LED_HOLE_D = 1.5               # round light hole through the nose wall, on the lens axis
BTN_HOLES = [(33.8, 9.25), (33.8, 14.75)]   # SuperMini BOOT (y=9.25) / RST (y=14.75), pin access through roof
BTN_HOLE_D = 2.2

# --- OLED variant (case_top_oled.py): 0.96" 128x64 SSD1306 I2C module (FPC UT-0206-P05) under the roof ---
# From the module drawing: PCB 27.5 +-0.5 x 27.8 +-0.2, four 2.0 holes on 23.5 x 23.8 centred on the 26.70 x 19.26 x 1.45
# panel, header row on the panel edge away from the flex, viewing area 23.744 x 12.864 starting 1.1 from that edge,
# module 2.70 thick at most.  The header edge faces the nose, next to J3, so firmware turns the picture 180 deg.
# The glass sits in a pocket under the window; four posts on the roof press on the PCB face and their pins go
# through its holes, to be heat-staked (or glued) from behind.
OLED_GLASS_W, OLED_GLASS_H, OLED_GLASS_T = 26.7, 19.26, 1.45
OLED_VA_W, OLED_VA_H = 23.744, 12.864
OLED_VA_FROM_HEADER = 1.1       # glass edge on the header side to the viewing area
OLED_X = 26.0                   # glass centre (KiCad x)
OLED_GLASS_PSU_Y = 48.5         # KiCad y of the glass edge towards the PSU (the flex edge)
OLED_POCKET_FIT = 0.3           # gap round the glass (panel +-0.2 on the holes)
OLED_POCKET_D = 0.6             # glass pocket cut up into the roof: leaves 1.2 mm over the glass
OLED_CHAMFER = 0.6              # 45 deg outer bevel on the window for viewing angle
OLED_FLEX_W, OLED_FLEX_DY = 16.0, 1.5   # pocket relief where the flex folds round the PSU-side glass edge
OLED_PCB_W, OLED_PCB_H = 28.0, 28.0     # PCB at its largest (27.5 +0.5, 27.8 +0.2)
OLED_PCB_T = 1.2                # module 2.70 max less the 1.45 panel, rounded down
OLED_TAPE = 0.15                # panel to PCB tape
OLED_BACK_PARTS = 2.0           # tallest part on the PCB's back
OLED_HOLE_DX, OLED_HOLE_DY, OLED_HOLE_D = 23.5, 23.8, 2.0
OLED_POST_D = 3.6               # posts clear the glass edge by 0.47 mm
OLED_POST_SHORT = 0.2           # posts stop short of the PCB face so staking presses the glass into its pocket
OLED_PIN_D = 1.7                # in the 2.0 holes
OLED_STAKE = 1.3                # pin length past the PCB back, melted into a rivet head
OLED_LABELS_Y = (57.5, 50.5)    # GHOSTKNOB, EA-PS moved off the window towards the PSU

# --- debossed housing labels (0.4 mm deep, support-free FDM) ---
FONT_PATH = '/usr/share/fonts/gnu-free/FreeSansBold.ttf'
TEXT_DEPTH = 0.4               # 2 layers at 0.2 mm; leaves 1.4 mm solid wall out of 1.8 mm

# --- interlocking lip at the split: tongue on the bottom wall, skirt on the top wall ---
LIP_H = 1.2                    # tongue height above the split
LIP_OUT = 0.9                  # outer part of the bottom wall that stops at the split
LIP_CL = 0.15                  # clearance between tongue and skirt (side and top)

# --- fasteners: M2.5 x 12 pan-head self-tapping screws from below ---
BOSS_BOT_D = 6.0
BOSS_TOP_D = 4.4               # small enough to clear C16 next to H4
SCREW_CLEAR_D = 2.8
SCREW_HEAD_D = 5.4
SCREW_HEAD_DEPTH = 2.0
PILOT_D = 2.1
PILOT_STOP = 1.0               # material left above the pilot hole

import FreeCAD as App
import Part
V = App.Vector


def ky(y):
    return -y


def board_face():
    """The board outline (dongle shape) as a face."""
    p = lambda x, y: V(x, ky(y), 0)
    e = []
    e.append(Part.Arc(p(8, 3), p(8.87868, 0.87868), p(11, 0)).toShape())
    e.append(Part.LineSegment(p(11, 0), p(41, 0)).toShape())
    e.append(Part.Arc(p(41, 0), p(43.12132, 0.87868), p(44, 3)).toShape())
    pts = [(44, 3), (44, 22), (52, 30), (52, 64), (40, 71), (40, 78), (12, 78), (12, 71),
           (0, 64), (0, 30), (8, 22), (8, 3)]
    for a, b in zip(pts, pts[1:]):
        e.append(Part.LineSegment(p(*a), p(*b)).toShape())
    return Part.Face(Part.Wire(Part.__sortEdges__(e)))


def rbox(x0, x1, y0, y1, z0, z1):
    """Axis-aligned box from KiCad x/y ranges and Z range."""
    ya, yb = sorted((ky(y0), ky(y1)))
    return Part.makeBox(x1 - x0, yb - ya, z1 - z0, V(x0, ya, z0))


def rounded_rect_face(x0, x1, y0, y1, r):
    inner = Part.Face(Part.makePolygon([V(x0 + r, ky(y0 + r), 0), V(x1 - r, ky(y0 + r), 0),
                                        V(x1 - r, ky(y1 - r), 0), V(x0 + r, ky(y1 - r), 0),
                                        V(x0 + r, ky(y0 + r), 0)]))
    return inner.makeOffset2D(r, join=0)


def extrude(face, z0, z1):
    f = face.copy()
    if f.normalAt(0, 0).z < 0:      # outlines drawn clockwise after the Y flip
        f.reverse()
    f.translate(V(0, 0, z0))
    return f.extrude(V(0, 0, z1 - z0))


_FONT_CAP_RATIO = None


def deboss_text(text, cap_height, depth, center, normal, x_dir):
    """Build a solid of extruded text with exact `cap_height` (mm) centred at `center` on a face
    with outward `normal`, reading along `x_dir`, extending `depth` inward (-normal) and 0.1 mm proud (+normal)."""
    global _FONT_CAP_RATIO
    if _FONT_CAP_RATIO is None:
        hw = Part.makeWireString('H', FONT_PATH, 10.0, 0.0)[0]
        _FONT_CAP_RATIO = Part.Compound(hw).BoundBox.YLength / 10.0
    n = V(normal).normalize()
    xd = V(x_dir).normalize()
    yd = n.cross(xd).normalize()    # right-handed: xd x yd = n
    wires_per_char = Part.makeWireString(text, FONT_PATH, cap_height / _FONT_CAP_RATIO, 0.0)
    faces = []
    for char_wires in wires_per_char:
        if not char_wires:
            continue
        # Sort outer wire first by bounding box area so inner holes (O, B, R, A, D, P, 0, 4, 8) cut cleanly
        ws = sorted(char_wires, key=lambda w: w.BoundBox.XLength * w.BoundBox.YLength, reverse=True)
        try:
            f = Part.Face(ws)
            if f.isValid() and f.Area > 1e-4:
                faces.append(f)
        except Exception:
            f = Part.Face(ws[0])
            for hw in ws[1:]:
                try:
                    f = f.cut(Part.Face(hw))
                except Exception:
                    pass
            faces.append(f)
    if not faces:
        return None
    comp = Part.Compound(faces)
    bb = comp.BoundBox
    cx = (bb.XMin + bb.XMax) / 2.0
    cy = (bb.YMin + bb.YMax) / 2.0
    # Rigid-body matrix mapping local (x, y, z) -> center + (x-cx)*xd + (y-cy)*yd + z*n
    m = App.Matrix(
        xd.x, yd.x, n.x, center.x - cx * xd.x - cy * yd.x,
        xd.y, yd.y, n.y, center.y - cx * xd.y - cy * yd.y,
        xd.z, yd.z, n.z, center.z - cx * xd.z - cy * yd.z,
        0,    0,    0,   1,
    )
    solids = []
    for f in faces:
        ft = f.transformed(m)
        ft.translate(n * 0.1)
        solids.append(ft.extrude(n * (-(depth + 0.1))))
    return Part.Compound(solids)


def build(oled=False):
    bf = board_face()
    outer2d = bf.makeOffset2D(CL + WALL, join=2)   # sharp joins: rounded ones break the booleans
    hx = FLANGE_W / 2 + FIT + HEAD_SIDE
    head2d = rounded_rect_face(DSUB_X - hx, DSUB_X + hx, 76.5, FLANGE_FRONT, 2.0)
    body = extrude(outer2d, Z_BOT, Z_TOP).fuse(extrude(head2d, Z_BOT, Z_TOP)).removeSplitter()
    body = Part.Solid(body.Solids[0]) if body.ShapeType != 'Solid' else body
    vert = [e for e in body.Edges if abs(e.Length - (Z_TOP - Z_BOT)) < 1e-6
            and abs(e.tangentAt(e.FirstParameter).z) > 0.999]
    try:
        body = body.makeFillet(CORNER_R, vert)
    except Exception:
        pass

    # inner cavities
    cav2d = bf.makeOffset2D(CL, join=2)
    cut = [extrude(cav2d, Z_BOT + FLOOR, Z_TOP - ROOF)]
    bw, bh = BODY_W / 2 + FIT, BODY_H / 2 + FIT
    cut.append(rbox(DSUB_X - bw, DSUB_X + bw, BODY_FROM - 1.0, FLANGE_FRONT - FLANGE_POCKET + 0.01,
                    DSUB_ZC - bh, DSUB_ZC + bh))
    fw, fh = FLANGE_W / 2 + FIT, FLANGE_H / 2 + FIT
    cut.append(rbox(DSUB_X - fw, DSUB_X + fw, FLANGE_FRONT - FLANGE_POCKET, FLANGE_FRONT + 5,
                    DSUB_ZC - fh, DSUB_ZC + fh))

    # USB-C on the right side of the nose
    xr = 44 + CL
    cut.append(rbox(xr - 0.5, xr + WALL + 1, USB_Y - USB_W / 2, USB_Y + USB_W / 2,
                    USB_Z - USB_H / 2, USB_Z + USB_H / 2))
    cut.append(rbox(xr + WALL - USB_RECESS, xr + WALL + 1, USB_Y - USB_W / 2 - 2.5, USB_Y + USB_W / 2 + 2.5,
                    USB_Z - USB_H / 2 - 2.0, USB_Z + USB_H / 2 + 2.0))
    # slide switch and Qwiic socket on the right side of the body
    xb = 52 + CL
    cut.append(rbox(xb - 0.5, xb + WALL + 1, SW_Y0, SW_Y1, SW_Z0, SW_Z1))
    cut.append(rbox(xb + SW_RECESS_WALL, xb + WALL + 1, SW_RECESS[0], SW_RECESS[1], SW_RECESS[2], SW_RECESS[3]))
    cut.append(rbox(xb - 0.5, xb + WALL + 1, J2_Y - J2_HALF_W, J2_Y + J2_HALF_W, J2_Z0, J2_Z1))
    # side-emitting status LED: round hole through the front nose wall (board y=0 -> FreeCAD Y=0..CL+WALL)
    yn = CL + WALL
    cut.append(Part.makeCylinder(LED_HOLE_D / 2, yn + 1.0, V(LED_X, 0.0, LED_Z), V(0, 1, 0)))
    for (bx, by) in BTN_HOLES:
        cut.append(Part.makeCylinder(BTN_HOLE_D / 2, ROOF + 2, V(bx, ky(by), Z_TOP - ROOF - 1)))

    # debossed housing labels (oriented to read right-side-up when plugged into the PSU front panel)
    x_body_wall = 52.0 + CL + WALL
    x_nose_wall = 44.0 + CL + WALL
    labels = [
        # Top deck (user standing at +Y looking toward PSU at -Y: left->right is -X, up is -Y)
        ('GHOSTKNOB',       4.5, V(26.0, ky(49.5), Z_TOP),       V(0, 0, 1),  V(-1, 0, 0)),
        ('EA-PS 3150-04B',  2.8, V(26.0, ky(42.5), Z_TOP),       V(0, 0, 1),  V(-1, 0, 0)),
        ('BOOT',            2.6, V(26.2, ky(9.25), Z_TOP),       V(0, 0, 1),  V(-1, 0, 0)),
        ('RST',             2.6, V(27.7, ky(14.75), Z_TOP),      V(0, 0, 1),  V(-1, 0, 0)),
        # Front nose face (facing user at +Y, Z up, left->right is -X)
        ('STATUS',          2.8, V(LED_X, yn, 7.6),              V(0, 1, 0),  V(-1, 0, 0)),
        # Right body wall (+X outward, Z up, left->right is +Y: PSU on left, nose on right)
        ('I2C',             2.4, V(x_body_wall, ky(52.5), 8.6),  V(1, 0, 0),  V(0, 1, 0)),
        ('REM',             2.2, V(x_body_wall, ky(45.5), 8.6),  V(1, 0, 0),  V(0, 1, 0)),
        ('LOC',             2.2, V(x_body_wall, ky(38.0), 8.6),  V(1, 0, 0),  V(0, 1, 0)),
        # Right nose wall (+X outward, above USB-C recess)
        ('USB',             2.4, V(x_nose_wall, ky(12.0), 12.2), V(1, 0, 0),  V(0, 1, 0)),
        # Bottom face (-Z outward, two-line safety warning clear of screw counterbores)
        ('NO USB',          3.8, V(26.0, ky(49.5), Z_BOT),       V(0, 0, -1), V(1, 0, 0)),
        ('WITH PSU',        3.8, V(26.0, ky(43.5), Z_BOT),       V(0, 0, -1), V(1, 0, 0)),
    ]
    if oled:
        labels[0] = (labels[0][0], labels[0][1], V(26.0, ky(OLED_LABELS_Y[0]), Z_TOP), labels[0][3], labels[0][4])
        labels[1] = (labels[1][0], labels[1][1], V(26.0, ky(OLED_LABELS_Y[1]), Z_TOP), labels[1][3], labels[1][4])
        cut += oled_cuts()
    for txt, h, ctr, nrm, xd in labels:
        tshape = deboss_text(txt, h, TEXT_DEPTH, ctr, nrm, xd)
        if tshape is not None:
            cut.append(tshape)

    for c in cut:
        body = body.cut(c)
    if oled:
        body = body.fuse(oled_posts())

    # bosses
    for (x, y) in HOLES:
        c = V(x, ky(y), 0)
        body = body.fuse(Part.makeCylinder(BOSS_BOT_D / 2, -(Z_BOT + FLOOR) + 0.01, V(c.x, c.y, Z_BOT + FLOOR - 0.01)))
        body = body.fuse(Part.makeCylinder(BOSS_TOP_D / 2, Z_TOP - ROOF - BOARD_TOP + 0.01, V(c.x, c.y, BOARD_TOP)))
    for (x, y) in HOLES:
        c = V(x, ky(y), 0)
        body = body.cut(Part.makeCylinder(SCREW_CLEAR_D / 2, BOARD_TOP - Z_BOT + 0.02, V(c.x, c.y, Z_BOT - 0.01)))
        body = body.cut(Part.makeCylinder(SCREW_HEAD_D / 2, SCREW_HEAD_DEPTH + 0.01, V(c.x, c.y, Z_BOT - 0.01)))
        body = body.cut(Part.makeCylinder(PILOT_D / 2, Z_TOP - PILOT_STOP - BOARD_TOP, V(c.x, c.y, BOARD_TOP - 0.01)))
    body = body.removeSplitter()

    big = 500
    lower = Part.makeBox(big, big, Z_SPLIT - Z_BOT + 1, V(-big / 2, -big / 2, Z_BOT - 1))
    upper = Part.makeBox(big, big, Z_TOP - Z_SPLIT + 1, V(-big / 2, -big / 2, Z_SPLIT))
    # stepped split: the bottom keeps a tongue on the inner part of every wall,
    # the top keeps an outer skirt that drops over it
    full2d = outer2d.fuse(head2d).removeSplitter().Faces[0]
    inner = extrude(cav2d, Z_SPLIT - 0.5, Z_SPLIT + LIP_H + LIP_CL + 0.5)

    def ring(inset, h):
        p = extrude(full2d.makeOffset2D(-inset, join=2), Z_SPLIT - 0.01, Z_SPLIT + h)
        vert = [e for e in p.Edges if abs(e.tangentAt(e.FirstParameter).z) > 0.999]
        try:
            p = p.makeFillet(max(CORNER_R - inset, 0.3), vert)
        except Exception:
            pass
        return p.cut(inner)
    tongue = ring(LIP_OUT, LIP_H)
    groove = ring(LIP_OUT - LIP_CL, LIP_H + LIP_CL)
    bottom = body.common(lower.fuse(tongue)).removeSplitter()
    top = body.common(upper).cut(groove).removeSplitter()
    return bottom, top


def oled_glass_box():
    """(x0, x1, y0, y1) of the glass panel, KiCad coords; y0 is the header edge (nose side)."""
    return (OLED_X - OLED_GLASS_W / 2, OLED_X + OLED_GLASS_W / 2,
            OLED_GLASS_PSU_Y - OLED_GLASS_H, OLED_GLASS_PSU_Y)


def oled_z():
    """Z of the glass face, the PCB face and the PCB back."""
    glass_top = Z_TOP - ROOF + OLED_POCKET_D
    pcb_face = glass_top - OLED_GLASS_T - OLED_TAPE
    return glass_top, pcb_face, pcb_face - OLED_PCB_T


def oled_holes():
    gx0, gx1, gy0, gy1 = oled_glass_box()
    cy = (gy0 + gy1) / 2
    return [(OLED_X + sx * OLED_HOLE_DX / 2, cy + sy * OLED_HOLE_DY / 2) for sx in (-1, 1) for sy in (-1, 1)]


def oled_cuts():
    """Viewing window with an outer 45 deg bevel, and a pocket in the roof underside that takes the glass."""
    gx0, gx1, gy0, gy1 = oled_glass_box()
    roof_in = Z_TOP - ROOF
    f = OLED_POCKET_FIT
    pocket = rbox(gx0 - f, gx1 + f, gy0 - f, gy1 + f, roof_in - 1.0, roof_in + OLED_POCKET_D)
    pocket = pocket.fuse(rbox(OLED_X - OLED_FLEX_W / 2, OLED_X + OLED_FLEX_W / 2, gy1, gy1 + OLED_FLEX_DY,
                              roof_in - 1.0, roof_in + OLED_POCKET_D))
    wy0 = gy0 + OLED_VA_FROM_HEADER
    wx0, wx1, wy1 = OLED_X - OLED_VA_W / 2, OLED_X + OLED_VA_W / 2, wy0 + OLED_VA_H
    window = rbox(wx0, wx1, wy0, wy1, roof_in, Z_TOP + 1.0)

    def rect(x0, x1, y0, y1, z):
        return Part.makePolygon([V(x0, ky(y0), z), V(x1, ky(y0), z), V(x1, ky(y1), z), V(x0, ky(y1), z), V(x0, ky(y0), z)])
    c, e = OLED_CHAMFER, 0.2      # bevel runs 0.2 mm past the top face so the cut is clean
    bevel = Part.makeLoft([rect(wx0, wx1, wy0, wy1, Z_TOP - c),
                           rect(wx0 - c - e, wx1 + c + e, wy0 - c - e, wy1 + c + e, Z_TOP + e)], True)
    return [pocket, window, bevel]


def oled_posts():
    """Posts from the roof onto the PCB face, each with a pin through the PCB hole to be heat-staked."""
    _, pcb_face, pcb_back = oled_z()
    roof_in = Z_TOP - ROOF
    post_z = pcb_face + OLED_POST_SHORT
    solids = []
    for (x, y) in oled_holes():
        c = V(x, ky(y), 0)
        solids.append(Part.makeCylinder(OLED_POST_D / 2, roof_in + 0.01 - post_z, V(c.x, c.y, post_z)))
        z0 = pcb_back - OLED_STAKE
        solids.append(Part.makeCylinder(OLED_PIN_D / 2, post_z + 0.01 - z0, V(c.x, c.y, z0)))
    out = solids[0]
    for s_ in solids[1:]:
        out = out.fuse(s_)
    return out


def oled_module_envelope():
    """The module at its largest: glass in its pocket, PCB with its holes, and a layer of parts on the PCB back."""
    gx0, gx1, gy0, gy1 = oled_glass_box()
    glass_top, pcb_face, pcb_back = oled_z()
    glass = rbox(gx0, gx1, gy0, gy1, pcb_face + OLED_TAPE, glass_top)
    cy = (gy0 + gy1) / 2
    pcb = rbox(OLED_X - OLED_PCB_W / 2, OLED_X + OLED_PCB_W / 2, cy - OLED_PCB_H / 2, cy + OLED_PCB_H / 2,
               pcb_back - OLED_BACK_PARTS, pcb_face)
    for (x, y) in oled_holes():
        pcb = pcb.cut(Part.makeCylinder(OLED_HOLE_D / 2, 20, V(x, ky(y), pcb_back - 10)))
    return glass, pcb


def measure(shape):
    bb = shape.optimalBoundingBox()     # the plain BoundBox is loose round lofted faces
    dims = sorted([bb.XLength, bb.YLength, bb.ZLength], reverse=True)
    return {"volume_cm3": round(shape.Volume / 1000, 2), "area_cm2": round(shape.Area / 100, 1),
            "size_x_mm": round(dims[0], 1), "size_y_mm": round(dims[1], 1), "size_z_mm": round(dims[2], 1)}
