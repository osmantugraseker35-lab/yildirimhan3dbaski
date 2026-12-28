# YILDIRIMHAN - SAHA 2026'da sergilenen maketin 150 mm olcekli kopyasi (3D baski icin, parcali)
# Calistir: blender --background --python yildirimhan.py -- <cikti_klasoru>
# 1 Blender birimi = 1 mm.
import bpy, bmesh, math, sys, os
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else os.path.dirname(__file__)
SVG = os.path.join(OUT, "svg")
STL_DIR = os.path.join(OUT, "renksiz_STL"); RENK_DIR = os.path.join(OUT, "renkli_OBJ")
GLB_DIR = os.path.join(OUT, "renkli_GLB")
AYAKLAR = ["5a_ayak_arka_taban", "5b_ayak_arka_direk", "5c_ayak_arka_yuva", "6a_ayak_on_taban", "6b_ayak_on_direk", "6c_ayak_on_yuva"]
PARCALAR = ["1_burun", "2a_govde_alt", "2b_govde_ust", "3_motor_x4", "4_govde_pimi", *AYAKLAR]
ESKI = ["0_yildirimhan_tamami", "5a_ayak_arka", "5b_ayak_on"]   # temizlikte silinecek diger adlar
for _d, _uz in ((STL_DIR, (".stl",)), (RENK_DIR, (".obj", ".mtl")), (GLB_DIR, (".glb",))):
    os.makedirs(_d, exist_ok=True)
    for _f in [a + u for a in PARCALAR + ESKI for u in _uz]:
        if os.path.exists(os.path.join(_d, _f)): os.remove(os.path.join(_d, _f))
bpy.context.preferences.filepaths.save_version = 0   # .blend1 yedegi olusmasin
os.makedirs(OUT, exist_ok=True)

TOTAL = 150.0
R = 6.5                 # govde yaricapi (cap 13 mm) - fotograf: govde ~9 cap
K = R / 7.5             # motor/arka perde olcegi
SEG = 160
NOSE_L = 19.0            # fotograf: bant ortasindan uca ~1.35 cap
PIN_R, PIN_L = 2.95, 9.6     # D kesitli gecme pimi (govde ortasi ve burun)
PIN_F = 1.8                  # D duzlugunun eksene uzakligi (yatik basimda taban)
GAP = 0.1                    # gecme boslugu (her yandan)
SOCK_R, SOCK_D = PIN_R + GAP, 5.0
BURUN_PIM = 4.0              # 2b'nin onunden cikan pimin boyu
CANT = math.radians(8)  # motorlar disa dogru egik
ENG_OFF = 3.9           # motor baglanti noktasinin eksenden uzakligi
PIM_M_R, PIM_M_L = 1.4, 4.1              # motor pimi (mm)
HOLE_R, HOLE_D = PIM_M_R + 0.15, 4.35    # motor deligi: yaricap ve tabladan derinlik
PEG_R = PIM_M_R / K                      # motor profili olceklenmeden once

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.unit_settings.system = 'METRIC'
sc.unit_settings.scale_length = 0.001
sc.unit_settings.length_unit = 'MILLIMETERS'

# ---------------- malzemeler (sadece Blender gorunumu) ----------------
def mat(name, rgb, metal=0.0, rough=0.5):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1); m.metallic = metal; m.roughness = rough
    m.use_nodes = True                     # renkli GLB icin gercek malzeme
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*rgb, 1)
        bsdf.inputs["Metallic"].default_value = metal
        bsdf.inputs["Roughness"].default_value = rough
    return m
M_WHITE = mat("Beyaz", (0.93, 0.93, 0.91), 0, 0.35)
M_GOLD = mat("Hardal_altin", (0.76, 0.47, 0.045), 0.15, 0.45)  # bantlar, dikdortgenler
M_TEXT = mat("Yazi_altin", (0.50, 0.30, 0.020), 0.4, 0.4)  # tugra, imza
M_YEL = mat("Sari_bobin", (0.72, 0.45, 0.025), 0.0, 0.75)  # hardal sarisi kapitone sargi
M_DARK = mat("Koyu_gri", (0.12, 0.12, 0.12), 0.7, 0.4)
M_BRONZE = mat("Nozul_dis", (0.24, 0.27, 0.21), 0.7, 0.4)
M_RED = mat("Nozul_ic", (0.55, 0.14, 0.07), 0.2, 0.6)
M_BLACK = mat("Siyah", (0.03, 0.03, 0.03), 0.2, 0.5)

def link(obj, m=None):
    sc.collection.objects.link(obj)
    if m: obj.data.materials.append(m)
    return obj

def revolve(name, prof, seg=SEG, m=None, kapali=False):
    bm = bmesh.new(); rings = []
    for r, z in prof:
        if r < 1e-6: rings.append([bm.verts.new((0, 0, z))])
        else: rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
    for a, b in zip(rings, rings[1:] + (rings[:1] if kapali else [])):   # kapali: halka kesit, son nokta ilkine baglanir
        if len(a) == 1 and len(b) == 1: continue
        if len(a) == 1:
            for i in range(seg): bm.faces.new((a[0], b[i], b[(i + 1) % seg]))
        elif len(b) == 1:
            for i in range(seg): bm.faces.new((a[i], b[0], a[(i + 1) % seg]))
        else:
            for i in range(seg): bm.faces.new((a[i], b[i], b[(i + 1) % seg], a[(i + 1) % seg]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return link(bpy.data.objects.new(name, me), m)

def box_mesh(name, size, loc=(0, 0, 0), m=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts); bmesh.ops.translate(bm, vec=loc, verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return link(bpy.data.objects.new(name, me), m)

def prism(name, pts2d, y0, y1, m=None):
    """XZ duzleminde poligon, Y boyunca ekstruzyon."""
    bm = bmesh.new()
    a = [bm.verts.new((x, y0, z)) for x, z in pts2d]; b = [bm.verts.new((x, y1, z)) for x, z in pts2d]
    bm.faces.new(a); bm.faces.new(b[::-1]); n = len(pts2d)
    for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return link(bpy.data.objects.new(name, me), m)

def d_loft(name, kesitler, m=None, n=64):
    """+Y tarafi duz D kesitler (z, r, duzluk) arasinda kati; Z ekseni boyunca."""
    bm = bmesh.new()
    rings = [[bm.verts.new((r * math.cos(2 * math.pi * i / n), min(r * math.sin(2 * math.pi * i / n), f), z)) for i in range(n)] for z, r, f in kesitler]
    for a, b in zip(rings, rings[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return link(bpy.data.objects.new(name, me), m)

def soket(name, z0, derin, yon=1):
    """z0 yuzeyinden yon tarafina D yuva: agzi pahli, tavani 45 derece koni (desteksiz basilir)."""
    k = [(-1.0, SOCK_R + 0.3, PIN_F + GAP + 0.3), (0.0, SOCK_R + 0.3, PIN_F + GAP + 0.3), (0.3, SOCK_R, PIN_F + GAP),
         (derin, SOCK_R, PIN_F + GAP), (derin + SOCK_R - 0.1, 0.1, PIN_F + GAP)]
    return d_loft(name, [(z0 + yon * z, r, f) for z, r, f in k])

def sadelestir(obj, tol=0.012):
    """remesh agini seyreltir; yuzeyden en fazla 'tol' mm sapan en kucuk orani secer."""
    eski = [v.co.copy() for v in obj.data.vertices]
    agac = BVHTree.FromPolygons(eski, [list(f.vertices) for f in obj.data.polygons])
    for oran in (0.02, 0.035, 0.05, 0.07, 0.1, 0.14, 0.2, 0.28, 0.4, 0.55, 0.75):
        md = obj.modifiers.new("d", 'DECIMATE'); md.ratio = oran
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(obj.evaluated_get(dg)); obj.modifiers.clear()
        yeni = BVHTree.FromPolygons([v.co for v in me.vertices], [list(f.vertices) for f in me.polygons])
        sapma = max(max(yeni.find_nearest(c)[3] for c in eski), max(agac.find_nearest(v.co)[3] for v in me.vertices))
        bm = bmesh.new(); bm.from_mesh(me); saglam = all(e.is_manifold for e in bm.edges); bm.free()
        if sapma <= tol and saglam:
            print(f"sadelestir {obj.name}: {len(eski)} -> {len(me.vertices)} kose, sapma={sapma:.4f}")
            old = obj.data; obj.data = me; bpy.data.meshes.remove(old)
            return obj
        bpy.data.meshes.remove(me)
    print(f"sadelestir {obj.name}: yapilamadi")
    return obj

def clean(obj):
    bm = bmesh.new(); bm.from_mesh(obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(obj.data); bm.free()

def bake(obj):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(obj.evaluated_get(dg))
    obj.modifiers.clear(); old = obj.data; obj.data = me
    if old.users == 0: bpy.data.meshes.remove(old)

def join(name, objs, m=None):
    bm = bmesh.new()
    for o in objs:
        me = o.data.copy(); me.transform(o.matrix_basis); bm.from_mesh(me); bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return link(bpy.data.objects.new(name, me), m)

def boolean(target, tool, op):
    md = target.modifiers.new("b", 'BOOLEAN'); md.operation = op; md.object = tool
    md.solver = 'EXACT'; md.use_self = True; md.use_hole_tolerant = True
    bake(target); clean(target)

def frame_of(axis_w, tangent):
    z = Vector(axis_w).normalized(); y = Vector(tangent).normalized(); x = y.cross(z)
    return Matrix((x, y, z)).transposed()

def place(obj, rot3, loc):
    M = rot3.to_4x4(); M.translation = loc
    obj.data.transform(M)

# ---------------- duz isaretleri yuzeye sarma ----------------
def flat_from_curve(curve_obj, length, depth=0.35, height=0.3, remesh=0.05, grow=0.0):
    """2D egriyi, 'length' mm eksenel uzunlukta, h in [-depth, height] kalinlikta duz mesh'e cevirir.
    koordinat: x=eksen boyunca (a), y=cevre yonunde (b), z=yukseklik (h)."""
    cu = curve_obj.data; cu.dimensions = '2D'; cu.fill_mode = 'BOTH'
    if grow:   # cizgileri her yandan 'grow' mm kalinlastir
        dg = bpy.context.evaluated_depsgraph_get()
        m0 = bpy.data.meshes.new_from_object(curve_obj.evaluated_get(dg)); m0.transform(curve_obj.matrix_world)
        xs0 = [v.co.x for v in m0.vertices]; s0 = length / (max(xs0) - min(xs0)); bpy.data.meshes.remove(m0)
        sw = curve_obj.matrix_world.to_scale().x or 1.0
        cu.offset = grow / (s0 * sw)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(curve_obj.evaluated_get(dg)); me.transform(curve_obj.matrix_world)
    bpy.data.objects.remove(curve_obj, do_unlink=True)
    xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]
    s = length / (max(xs) - min(xs)); cx = (max(xs) + min(xs)) / 2; cy = (max(ys) + min(ys)) / 2
    me.transform(Matrix.Scale(s, 4) @ Matrix.Translation((-cx, -cy, 0)))
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    faces = list(bm.faces)
    ext = bmesh.ops.extrude_face_region(bm, geom=faces)
    top = [v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)]
    for v in bm.verts: v.co.z = -depth
    for v in top: v.co.z = height
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new("flat", me))
    if remesh:
        md = o.modifiers.new("rm", 'REMESH'); md.mode = 'VOXEL'; md.voxel_size = remesh; md.adaptivity = 0
        bake(o)
    return o

def wrap(obj, z0, theta0, radius_fn, name, m):
    for v in obj.data.vertices:
        a, b, h = v.co
        z = z0 + a; r0 = radius_fn(z); r = r0 + h; th = theta0 - b / r0
        v.co = (r * math.cos(th), r * math.sin(th), z)
    obj.name = name; obj.data.name = name
    obj.data.materials.clear(); obj.data.materials.append(m)
    clean(obj)
    return obj

def svg_curve(path):
    before = set(bpy.data.objects)
    bpy.ops.import_curve.svg(filepath=path)
    new = [o for o in bpy.data.objects if o not in before and o.type == 'CURVE']
    for o in new[1:]:
        bpy.data.objects.remove(o, do_unlink=True)
    for c in list(bpy.data.collections):
        if c.name.endswith(".svg"):
            for o in c.objects:
                if o not in sc.collection.objects[:]: sc.collection.objects.link(o)
            bpy.data.collections.remove(c)
    return new[0]

def text_curve(txt, font):
    cu = bpy.data.curves.new("t", 'FONT'); cu.body = txt; cu.size = 1.0
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.space_character = 1.08
    if font: cu.font = font
    o = bpy.data.objects.new("t", cu); sc.collection.objects.link(o)
    return o

FONT = None
for f in (r"C:\Windows\Fonts\ariblk.ttf", r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\segoeuib.ttf"):   # fotograftaki gibi genis kalin harf
    if os.path.exists(f): FONT = bpy.data.fonts.load(f); break

# =====================================================================
# 1) MOTORLAR (4 adet, ayri basilir) - bobinli turbopompa + disli kutu + can nozul
# =====================================================================
NZ_L, THR_R, EXIT_R, WALL = 15.0, 1.1, 4.3, 0.7
NOZ_ET = 0.81                    # olcekten sonra nozul et kalinligi (dik olcu)
def r_out(z):                    # nozul dis profili, z: 0 (cikis) .. NZ_L (bogaz)
    return THR_R + (EXIT_R - WALL - THR_R) * (1 - (z / NZ_L) ** 2.2) + WALL
def r_in(z):                     # ic profil: dis gorunus degismeden et ice dogru kalinlasir
    egim = (EXIT_R - WALL - THR_R) * 2.2 * (z / NZ_L) ** 1.2 / NZ_L
    return r_out(z) - NOZ_ET / K * math.sqrt(1 + egim * egim)
GB0, GB1 = NZ_L, NZ_L + 2.6      # disli kutusu / turbin
CO0, CO1 = GB1, GB1 + 4.6        # bobinli silindir
MT1 = CO1 + 1.4                  # baglanti flansi
PEG1 = MT1 + PIM_M_L / K
eng_prof = [(0, NZ_L + 0.35), (r_in(NZ_L) - 0.15, NZ_L + 0.35)]
for i in range(30, -1, -1):
    z = NZ_L * i / 30; eng_prof.append((r_in(z), z))
eng_prof.append((EXIT_R, 0.0)); eng_prof.append((EXIT_R, 0.35))   # cikis dudagi
for i in range(1, 31):
    z = NZ_L * i / 30
    eng_prof.append((r_out(z), z))
# disli kutusu (koyu gri), basamaklar
eng_prof += [(1.75, GB0), (1.75, GB0 + 0.5), (2.05, GB0 + 0.5), (2.05, GB0 + 1.3), (1.85, GB0 + 1.3),
             (1.85, GB0 + 1.7), (2.15, GB0 + 1.7), (2.15, GB1 - 0.1), (2.3, GB1)]
# bobin: yogun halkalar (sogutma borusu gorunumu)
eng_prof.append((2.65, CO0 + 0.35))
n_coil = 18
for i in range(n_coil):
    z0 = CO0 + 0.35 + i * (CO1 - CO0 - 0.7) / n_coil; dz = (CO1 - CO0 - 0.7) / n_coil
    eng_prof += [(2.75, z0 + dz * 0.25), (2.75, z0 + dz * 0.75), (2.62, z0 + dz)]
eng_prof += [(2.65, CO1 - 0.2), (2.3, CO1), (2.2, CO1), (2.2, MT1), (PEG_R, MT1),
             (PEG_R, PEG1 - 0.3), (PEG_R - 0.3, PEG1), (0, PEG1)]
eng_proto = revolve("motor_proto", eng_prof, seg=96)
duz = [v.co.copy() for v in eng_proto.data.vertices]    # sirtsiz hali, stand yuksekligi bundan
for v in eng_proto.data.vertices:    # dis yuzde 16 boyuna sirt (disa dogru, et incelmez), bogaza dogru soner
    rr = math.hypot(v.co.x, v.co.y); z = v.co.z
    if z < NZ_L and rr > (r_in(z) + r_out(z)) / 2:
        k = 1 + 0.26 * min(1.0, (NZ_L - z) / (0.45 * NZ_L)) * max(0.0, math.cos(16 * math.atan2(v.co.y, v.co.x)) + 0.35) / 1.35 / rr
        v.co.x *= k; v.co.y *= k
# yuzlere renk: ic kirmizi, dis bronz, disli koyu, bobin sari, flans koyu
eng_proto.data.materials.clear()
for m in (M_BRONZE, M_RED, M_DARK, M_YEL): eng_proto.data.materials.append(m)
for f in eng_proto.data.polygons:
    c = f.center; rr = math.hypot(c.x, c.y)
    if c.z < NZ_L + 0.3: f.material_index = 1 if rr < (r_in(max(0, min(NZ_L, c.z))) + r_out(max(0, min(NZ_L, c.z)))) / 2 - 0.05 else 0
    elif c.z < GB1: f.material_index = 2
    elif c.z < CO1 - 0.1: f.material_index = 3
    else: f.material_index = 2
eng_proto.data.transform(Matrix.Scale(K, 4))
MT1s = MT1 * K

# =====================================================================
# 2) GOVDE (arka perde + motor yuvalari dahil)
# =====================================================================
mounts = []   # (P, w, rot)
for k in range(4):
    a = k * math.pi / 2
    u = Vector((math.cos(a), math.sin(a), 0)); t = Vector((-math.sin(a), math.cos(a), 0))
    w = Vector((-math.sin(CANT) * u.x, -math.sin(CANT) * u.y, math.cos(CANT)))
    P = Vector((ENG_OFF * K * u.x, ENG_OFF * K * u.y, 0)) - 1.0 * K * w
    mounts.append((P, w, frame_of(w, t)))
# motorlarin govde altina uzanimi
ext = 0.0
for P, w, rot in mounts:
    for v in eng_proto.data.vertices:
        p = rot @ (v.co - Vector((0, 0, MT1s))) + P
        ext = min(ext, p.z)
EXT = -ext
BODY_L = 9.0 * 2 * R
TOTAL = EXT + BODY_L + NOSE_L
print(f"MOTOR_UZANIMI={EXT:.2f} GOVDE_L={BODY_L:.2f}")

body_prof = [(0, 0), (R - 1.1, 0)]
for i in range(1, 9):   # yuvarlatilmis arka kenar
    a = math.pi / 2 * i / 8
    body_prof.append((R - 1.1 + 1.1 * math.sin(a), 1.1 - 1.1 * math.cos(a)))
body_prof += [(R, BODY_L - 0.3), (R - 0.3, BODY_L), (0, BODY_L)]
body = revolve("2_Govde", body_prof, m=M_WHITE)
# arka perde: motor tablalari, merkez kapak, cıvatalar, boru demetleri
aft_parts = []
for P, w, rot in mounts:
    boss = revolve("tabla", [(0, 0), (2.95 * K, 0), (2.95 * K, 2.6 * K), (0, 2.6 * K)], seg=64)
    place(boss, rot, P); aft_parts.append(boss)
    for j in range(8):                        # flans civatalari
        aa = 2 * math.pi * j / 8
        bolt = revolve("civata", [(0, -0.3), (0.2, -0.3), (0.2, 0.3), (0, 0.3)], seg=12)
        place(bolt, rot, P + rot @ Vector((2.55 * K * math.cos(aa), 2.55 * K * math.sin(aa), 0)))
        aft_parts.append(bolt)
hub = revolve("merkez", [(0, -1.4), (1.1, -1.4), (1.4, -1.0), (1.4, 0.4), (0, 0.4)], seg=64)
aft_parts.append(hub)
for k in range(4):     # motorlar arasi yakit/oksitleyici borulari (merkezden disa)
    a = math.pi / 4 + k * math.pi / 2
    tube = revolve("boru", [(0, 0), (0.45, 0), (0.45, 1), (0, 1)], seg=16)
    L = 5.0 * K; tube.data.transform(Matrix.Diagonal((1, 1, L, 1)))
    rot = Matrix.Rotation(a, 3, 'Z') @ Matrix.Rotation(math.pi / 2, 3, 'Y')
    place(tube, rot, Vector((1.2 * math.cos(a), 1.2 * math.sin(a), -0.35)))
    aft_parts.append(tube)
aft = join("2b_Arka_perde_detay", aft_parts, M_WHITE)
for o in aft_parts: bpy.data.objects.remove(o, do_unlink=True)

holes = []
for P, w, rot in mounts:
    h = revolve("delik", [(0, 0), (HOLE_R + 0.2, 0), (HOLE_R + 0.2, 0.2), (HOLE_R, 0.4), (HOLE_R, HOLE_D + 0.2), (0, HOLE_D + 0.2)], seg=64)
    place(h, rot, P - 0.2 * w); holes.append(h)
holes_obj = join("delikler", holes)
for o in holes: bpy.data.objects.remove(o, do_unlink=True)

# motorlari yerlestir (gorunum icin)
engines = []
for k, (P, w, rot) in enumerate(mounts):
    e = bpy.data.objects.new(f"3_Motor_{k+1}", eng_proto.data.copy()); link(e)
    e.data.transform(Matrix.Translation((0, 0, -MT1s)))
    place(e, rot, P); engines.append(e)

# ---------------- govde isaretleri (SAHA 2026 yan fotografindan olculdu) ----------------
BAND_W, BAND_H = 1.9, 0.3     # fotografa yakin, filamentte gorunur
N_SEG = 11                                    # arka bant + 10 ara bant -> 11 bolum, 12. bant burunda
band_z = [0.9 + k * (BODY_L - 0.9) / N_SEG for k in range(N_SEG)]
SEG = (BODY_L - 0.9) / N_SEG
marks = []
texts = []   # yazi/tugra ayri renk
for i, z in enumerate(band_z):     # altin bantlar (kenarlarinda ince cizgi); arkadaki halka, arka yuzun ortasi beyaz
    ic, z0 = (R - 0.7, -0.05) if i == 0 else (0, z - BAND_W / 2)
    marks.append(revolve("bant", [(ic, z0), (R + BAND_H, z0), (R + BAND_H, z - BAND_W / 2 + 0.2),
                                  (R + BAND_H - 0.08, z - BAND_W / 2 + 0.28), (R + BAND_H - 0.08, z + BAND_W / 2 - 0.28),
                                  (R + BAND_H, z + BAND_W / 2 - 0.2), (R + BAND_H, z + BAND_W / 2), (ic, z + BAND_W / 2)], kapali=i == 0))
def r_body(z): return R
def seg_z(i, frac): return band_z[i] + frac * SEG       # i. bolumde (arkadan 0) eksenel konum
# yazili bolumlerin onundeki bantta percin sirasi (yakin cekim fotograf): arka yazi -> bant 1, tugrali -> bant 6
for bi, k in [(bi, k) for bi in range(len(band_z)) for k in range(24)]:
    th = 2 * math.pi * k / 24
    rv = revolve("percin", [(0, -0.3), (0.27, -0.3), (0.27, 0.0), (0.16, 0.14), (0, 0.2)], seg=12)
    rv.data.transform(Matrix.Rotation(math.pi / 2, 4, 'Y'))
    rv.data.transform(Matrix.Translation((R + BAND_H, 0, 0)))
    rv.data.transform(Matrix.Rotation(th, 4, 'Z'))
    rv.data.transform(Matrix.Translation((0, 0, band_z[bi])))
    marks.append(rv)
def square(z, th, sa=1.2, sb=1.7, line=0.38):
    """Altin dikdortgen cerceve: sa eksenel, sb cevresel boyut (fotografta dik dikdortgen)."""
    parts = []
    for (cx, cy, sx, sy) in ((0, (sb - line) / 2, sa, line), (0, -(sb - line) / 2, sa, line),
                             ((sa - line) / 2, 0, line, sb), (-(sa - line) / 2, 0, line, sb)):
        b = box_mesh("kare", (sx, sy, 0.6), (cx, cy, 0.0)); parts.append(b)
    j = join("kare", parts)
    for p in parts: bpy.data.objects.remove(p, do_unlink=True)
    for v in j.data.vertices: v.co.z = 0.25 if v.co.z > 0 else -0.3
    return wrap(j, z, th, r_body, "kare", M_GOLD)
# Fotograftan olculen dikdortgenler: bolum (arkadan 0..10) -> [(bolum ici konum, aci)]
# aci: 0 = arka YILDIRIMHAN yazisinin merkezi, eksi = yukari (tugra tarafi), arti = asagi
SQUARES = {
    0: [(0.58, -35), (0.47, 15)],
    1: [],
    2: [(0.58, -45), (0.45, 7)],
    3: [],
    4: [(0.54, -50), (0.45, 3)],
    5: [(0.54, -48), (0.53, 51)],
    6: [(0.51, -36)],
    7: [(0.51, -16)],
    8: [(0.45, -55)],
    9: [(0.43, -78)],
    10: [(0.51, -21)],
}
for i, lst in SQUARES.items():
    for frac, deg in lst:
        marks.append(square(seg_z(i, frac), math.radians(deg)))
details = []   # fotografta gorunmeyen detaylar (servis kapagi, kablo kanali) eklenmedi

# YILDIRIMHAN yazisi: arka bolumde tugrasiz, 6. bolumde (arkadan) tugrali
TXT_L = 7.6   # bantlara degmesin (fotografta yazi iki bant arasinda bosluklu)
txt = flat_from_curve(text_curve("YILDIRIMHAN", FONT), TXT_L, depth=0.3, height=0.25, remesh=0.03)
texts.append(wrap(txt, seg_z(0, 0.5), math.radians(-10), r_body, "yazi_arka", M_TEXT))   # iki dikdortgenin ortasi (-35 ve +15)
TZ6 = seg_z(5, 0.5)
txt2 = flat_from_curve(text_curve("YILDIRIMHAN", FONT), TXT_L, depth=0.3, height=0.25, remesh=0.03)
texts.append(wrap(txt2, TZ6, math.radians(12), r_body, "yazi_orta", M_TEXT))
tug_path = os.path.join(SVG, "tugra.svg")
if os.path.exists(tug_path):
    tg = flat_from_curve(svg_curve(tug_path), 4.7, depth=0.3, height=0.25, remesh=0.03)
    for v in tg.data.vertices: v.co.y += 25 * math.pi / 180 * R
    texts.append(wrap(tg, TZ6, math.radians(12), r_body, "tugra", M_TEXT))

body_marks = join("2a_Govde_altin_isaretler", [m for m in marks], M_GOLD)
for o in marks: bpy.data.objects.remove(o, do_unlink=True)
siyah = sum(len(t.data.polygons) for t in texts[:2])     # iki YILDIRIMHAN yazisi fotografta siyah, tugra altin
body_text = join("2d_Govde_yazi", texts, M_TEXT)
body_text.data.materials.append(M_BLACK)
for f in list(body_text.data.polygons)[:siyah]: f.material_index = 1
for o in texts: bpy.data.objects.remove(o, do_unlink=True)
body_details = join("2c_Govde_kapaklar", details, M_WHITE)
for o in details: bpy.data.objects.remove(o, do_unlink=True)

# =====================================================================
# 3) BURUN (kut ogive) + Ataturk imzasi
# =====================================================================
NB0, NB1 = 0.0, BAND_W  # alt altin bant (12. bant)
OG0 = 1.9; OG_L = NOSE_L - OG0
rho = (R * R + OG_L * OG_L) / (2 * R)
TIP = 0.9
def r_nose(z):
    if z <= OG0: return R
    x = NOSE_L - z
    return max(0.0, math.sqrt(max(0, rho ** 2 - (OG_L - x) ** 2)) + R - rho)
nose_prof = [(0, 0), (R - 0.3, 0), (R, 0.3), (R, OG0)]
for i in range(1, 60):
    z = OG0 + (OG_L - 0.6) * i / 60
    nose_prof.append((r_nose(z), z))
zt = nose_prof[-1][1]
nose_prof += [(r_nose(zt) * 0.6, zt + 0.35), (r_nose(zt) * 0.25, zt + 0.55), (0, NOSE_L)]
nose = revolve("1_Burun", nose_prof, m=M_WHITE)
nose_marks = [revolve("burun_bant", [(0, NB0 + 0.3), (R + BAND_H, NB0 + 0.3), (R + BAND_H, NB1 + 0.3), (0, NB1 + 0.3)])]
for k in range(24):   # burun bandi percinleri
    rv = revolve("percin", [(0, -0.3), (0.27, -0.3), (0.27, 0.0), (0.16, 0.14), (0, 0.2)], seg=12)
    rv.data.transform(Matrix.Rotation(math.pi / 2, 4, 'Y'))
    rv.data.transform(Matrix.Translation((R + BAND_H, 0, 0)))
    rv.data.transform(Matrix.Rotation(2 * math.pi * k / 24, 4, 'Z'))
    rv.data.transform(Matrix.Translation((0, 0, (NB0 + NB1) / 2 + 0.3)))
    nose_marks.append(rv)
imza_path = os.path.join(SVG, "imza.svg")
if os.path.exists(imza_path):
    im = flat_from_curve(svg_curve(imza_path), 8.0, depth=0.45, height=0.22, remesh=0.015)
    nose_imza = wrap(im, OG0 + 0.40 * OG_L, math.radians(15), r_nose, "1b_Burun_imza", M_TEXT)
CAP_L = 1.4
cap_prof = [(0, NOSE_L - CAP_L), (r_nose(NOSE_L - CAP_L) + 0.08, NOSE_L - CAP_L)]
for i in range(1, 16):
    z = NOSE_L - CAP_L + (CAP_L - 0.05) * i / 16
    cap_prof.append((r_nose(z) + 0.08, z))
cap_prof.append((0, NOSE_L + 0.08))
nose_marks.append(revolve("burun_ucu", cap_prof))
nose_gold = join("1a_Burun_altin", nose_marks, M_GOLD)
for o in nose_marks: bpy.data.objects.remove(o, do_unlink=True)
nose_text = nose_imza if os.path.exists(imza_path) else join("1b_Burun_imza", [], M_TEXT)

# =====================================================================
# 4) PIM VE YUVALAR (D kesit: parcalar tek yonde oturur)
# =====================================================================
SPLIT = band_z[5]   # govde, ortadaki altin bandin tam ortasindan ikiye bolunur (ek yeri bandda kalir)
yuva_alt = soket("yuva_alt", SPLIT, SOCK_D, -1)
yuva_ust = soket("yuva_ust", SPLIT, SOCK_D)
yuva_burun = soket("yuva_burun", 0.0, BURUN_PIM + 0.4)
pim = d_loft("4_Govde_pimi", [(-PIN_L / 2, PIN_R - 0.4, PIN_F - 0.4), (-PIN_L / 2 + 0.4, PIN_R, PIN_F),
                              (PIN_L / 2 - 0.4, PIN_R, PIN_F), (PIN_L / 2, PIN_R - 0.4, PIN_F - 0.4)], M_WHITE)
burun_pimi = d_loft("2b_Burun_pimi", [(BODY_L - 0.5, PIN_R, PIN_F), (BODY_L + BURUN_PIM - 0.4, PIN_R, PIN_F),
                                      (BODY_L + BURUN_PIM, PIN_R - 0.4, PIN_F - 0.4)], M_WHITE)
for o in (yuva_alt, yuva_ust, yuva_burun, pim, burun_pimi): sc.collection.objects.unlink(o)


# =====================================================================
# montaj (dikey)
# =====================================================================
assy = bpy.data.objects.new("YILDIRIMHAN_montaj", None); link(assy)
for o in (body, aft, body_marks, body_text, body_details, *engines):
    o.location.z = EXT; o.parent = assy
for o in (nose, nose_gold, nose_text):
    o.location.z = EXT + BODY_L; o.parent = assy
bpy.data.objects.remove(eng_proto, do_unlink=True)
duz = [rot @ (co * K - Vector((0, 0, MT1s))) + P + Vector((0, 0, EXT)) for P, w, rot in mounts for co in duz]

bpy.context.view_layer.update()
pts = [o.matrix_world @ v.co for o in (body, nose, nose_gold, *engines) for v in o.data.vertices]
H = max(p.z for p in pts) - min(p.z for p in pts)
print(f"TOPLAM_YUKSEKLIK_MM={H:.2f}  CAP_MAX_MM={2*max(math.hypot(p.x,p.y) for p in pts):.2f}")

# =====================================================================
# 5) SERGI STANDI: fuze egik durur, arkada kisa, onde uzun iki ayak
# =====================================================================
ANG = math.radians(25)
FOOT_T, POST_R = 2.5, 2.2
POST_F = 1.5                  # diregin arka (+Y) duzlugu; direk bunun uzerine yatirilip basilir
PAY = 0.13                    # direk - soket boslugu (her yandan)
SOK = 5.2                     # soket derinligi
Z_T = 1.2                     # taban soketinin dibi (etikete 0.9 mm kalir)
Z_J = Z_T + SOK               # taban bileziginin ustu (soket agzi)
ET_D = 0.3                    # etiket derinligi
OTS_H = 0.4                   # imza kabartmasi
YAN = 1.1                     # direk uclarindaki ikinci duzlugun eksene uzakligi; ters takilmasin diye
# yazilar izleyiciye (-Y) baksin: once Z etrafinda -90, sonra Y etrafinda (90-ANG)
Rm = (Matrix.Rotation(math.pi / 2 - ANG, 4, 'Y') @ Matrix.Rotation(-math.pi / 2, 4, 'Z'))
# stand yuksekligi motorlar 45 derecede ve sirtsizken hesaplanan haliyle kalir
duz += [o.matrix_world @ v.co for o in (body, nose, nose_gold) for v in o.data.vertices]
zmin = min((Rm @ Matrix.Rotation(math.pi / 4, 4, 'Z') @ p).z for p in duz)
DISP = Matrix.Translation((0, 0, FOOT_T + 5.0 - zmin)) @ Rm
def axis_pt(s): return DISP @ Vector((0, 0, s))
LOCK_BAND = 2                                   # arka ayagin oturdugu bant (arkadan)
LZ = EXT + band_z[LOCK_BAND]
GR = R + BAND_H + 0.28 + 0.4                               # olukta bant + percin + 0.4 mm bosluk
prof = [(0, -5), (R + 0.5, -5)]
for bz in band_z:
    g0, g1 = EXT + bz - BAND_W / 2 - 0.35, EXT + bz + BAND_W / 2 + 0.35   # olukta 0.35 mm eksenel bosluk
    prof += [(R + 0.5, g0), (GR, g0), (GR, g1), (R + 0.5, g1)]
prof += [(R + 0.5, TOTAL + 5), (0, TOTAL + 5)]
cut = revolve("oyuk", prof, seg=128)
cut.data.transform(DISP)

def etiket(yazi, boy, n, u, p):
    """p noktasindaki yuze (dis normal n, okuma yonu u) oyulacak yazi."""
    o = sadelestir(flat_from_curve(text_curve(yazi, FONT), boy, depth=ET_D, height=ET_D, remesh=0.05))
    n, u = Vector(n), Vector(u)
    M = Matrix((u, n.cross(u), n)).transposed().to_4x4(); M.translation = p
    o.data.transform(M)
    return o

def birlestir(name, parcalar, cikar=()):
    base = parcalar[0]
    for p in parcalar[1:]:
        boolean(base, p, 'UNION'); bpy.data.objects.remove(p, do_unlink=True)
    for t in cikar:
        boolean(base, t, 'DIFFERENCE')
        if t != cut: bpy.data.objects.remove(t, do_unlink=True)
    base.name = name; base.data.materials.clear(); base.data.materials.append(M_BLACK)
    for f in base.data.polygons: f.material_index = 0
    return base

def cubuk_yazi(name, kutular, z0, z1):
    """(x0, y0, x1, y1) cubuklarinin birlesimini tek, kapali bir kabartma olarak kurar."""
    xs = sorted({round(k[i], 4) for k in kutular for i in (0, 2)}); ys = sorted({round(k[i], 4) for k in kutular for i in (1, 3)})
    dolu = {(i, j) for i in range(len(xs) - 1) for j in range(len(ys) - 1)
            if any(k[0] < (xs[i] + xs[i + 1]) / 2 < k[2] and k[1] < (ys[j] + ys[j + 1]) / 2 < k[3] for k in kutular)}
    bm = bmesh.new(); vs = {}
    def v(i, j, z):
        if (i, j, z) not in vs: vs[i, j, z] = bm.verts.new((xs[i], ys[j], z))
        return vs[i, j, z]
    for i, j in dolu:
        kose = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
        bm.faces.new([v(a, b, z1) for a, b in kose]); bm.faces.new([v(a, b, z0) for a, b in kose[::-1]])
        for n, komsu in enumerate(((i, j - 1), (i + 1, j), (i, j + 1), (i - 1, j))):
            if komsu not in dolu:
                (a, b), (c, d) = kose[n], kose[(n + 1) % 4]
                bm.faces.new((v(a, b, z0), v(c, d, z0), v(c, d, z1), v(a, b, z1)))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return link(bpy.data.objects.new(name, me))

def d_parca(x, kesitler):
    o = d_loft("d", [(z, POST_R + e, POST_F + e) for z, e in kesitler])
    o.data.transform(Matrix.Translation((x, 0, 0)))
    return o

def yan_duz(o, x, aci, c, z0, z1):
    """direk ekseninden aci yonunde c'den disarida kalani z0..z1 arasinda keser"""
    k = box_mesh("yan", (4, 8, z1 - z0), (c + 2, 0, (z0 + z1) / 2))
    k.data.transform(Matrix.Translation((x, 0, 0)) @ Matrix.Rotation(math.radians(aci), 4, 'Z'))
    boolean(o, k, 'DIFFERENCE'); bpy.data.objects.remove(k, do_unlink=True)
    return o

oyuk_agac = BVHTree.FromPolygons([v.co for v in cut.data.vertices], [list(f.vertices) for f in cut.data.polygons])
def oluk_dibi(x):
    """soket ayak izinin ustunde fuze olugunun en alcak noktasi"""
    r = POST_R + PAY
    izgara = [(x + r * i / 12, r * j / 12) for i in range(-12, 13) for j in range(-12, 13) if i * i + j * j <= 144 and r * j / 12 <= POST_F + PAY]
    return min(oyuk_agac.ray_cast(Vector((a, b, 0)) - Vector((0, 0, 20)), Vector((0, 0, 1)))[0].z for a, b in izgara)

legs = []   # her ayak: taban, direk, yuva
for i, (s, yazi) in enumerate(((LZ, "ARKA"), (EXT + seg_z(7, 0.25), "ON"))):
    A = axis_pt(s)
    top = A.z - 1.0                                  # yuva, eksenin biraz altina kadar sarar
    tavan = oluk_dibi(A.x) - 0.9                     # yuva soketinin tavani; olukla arasinda et kalir
    sad_b = tavan - SOK
    arka = yazi == "ARKA"
    bilezik = revolve("bilezik", [(0, FOOT_T - 0.5), (4.2, FOOT_T - 0.5), (4.2, FOOT_T), (3.9, Z_J), (0, Z_J)], seg=64)
    bilezik.data.transform(Matrix.Translation((A.x, 0, 0)))
    kanat = prism("kanat", [(-POST_R - 3.5, FOOT_T - 0.2), (POST_R + 3.5, FOOT_T - 0.2), (POST_R + 3.5, FOOT_T),
                            (POST_R * 0.3, FOOT_T + 8.5), (-POST_R * 0.3, FOOT_T + 8.5), (-POST_R - 3.5, FOOT_T)], -1.2, 1.2)
    kanat.data.transform(Matrix(((0, 1, 0, A.x), (1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))))
    clean(kanat)
    taban = birlestir(AYAKLAR[3 * i], [box_mesh("ayak_taban", (17, 39, FOOT_T), (A.x, 0, FOOT_T / 2)),
                                       box_mesh("ayak_kenar", (18, 40, 0.8), (A.x, 0, 0.4)), bilezik, kanat],
                      [yan_duz(d_parca(A.x, [(Z_T, PAY), (Z_J - 0.3, PAY), (Z_J, PAY + 0.3), (Z_J + 0.3, PAY), (Z_J + 12, PAY)]), A.x, 300, YAN + PAY, Z_T - 1, Z_J + 0.15),
                       etiket(yazi, 20 if arka else 11, (0, 0, -1), (0, 1, 0), (A.x, 0, 0))])
    yazi_z0 = FOOT_T + 8.5 if arka else Z_J      # arka direkte yazi taban kanadinin ustunde kalsin
    print('DIREK', yazi, round(yazi_z0, 2), round(sad_b, 2))
    mil = d_parca(A.x, [(Z_T, -0.3), (Z_T + 0.3, 0), (tavan - 0.3, 0), (tavan, -0.3)])
    yan_duz(mil, A.x, 300, YAN, Z_T - 1, Z_J + 0.3)
    yan_duz(mil, A.x, 240, YAN, sad_b - 0.3, tavan + 1)
    direk = birlestir(AYAKLAR[3 * i + 1], [mil],
                      [etiket(yazi, 6.4 if arka else 4.6, (0, 1, 0), (0, 0, 1), (A.x, POST_F, (yazi_z0 + sad_b) / 2))])
    yuva = birlestir(AYAKLAR[3 * i + 2], [box_mesh("yuva", (12.0, 2 * R + 8.4, top - sad_b), (A.x, 0, (top + sad_b) / 2))],
                     [cut, yan_duz(d_parca(A.x, [(sad_b - 1, PAY + 0.3), (sad_b, PAY + 0.3), (sad_b + 0.3, PAY), (tavan, PAY)]), A.x, 240, YAN + PAY, sad_b - 0.15, tavan + 1),
                      etiket(yazi, 9.5 if arka else 5.2, (0, 1, 0), (-1, 0, 0), (A.x, R + 4.2, (sad_b + top) / 2))])
    if not arka:   # on tabanda izleyiciye gore sag alt koseye (kenarlardan 2 mm) kabartma OTS; font yerine cubuk harf
        w, h, t, m = 1.4, 2.0, 0.4, 0.8
        O = ((0, 0, w, t), (0, h - t, w, h), (0, 0, t, h), (w - t, 0, w, h))
        T = ((0, h - t, w, h), ((w - t) / 2, 0, (w + t) / 2, h))
        S = ((0, 0, w, t), (0, m, w, m + t), (0, h - t, w, h), (0, m, t, h), (w - t, 0, w, m + t))
        x = A.x + 8.5 - 2.0 - (3 * w + 2 * t)
        ots = cubuk_yazi("ots", [(x + n * (w + t) + x0, -17.5 + y0, x + n * (w + t) + x1, -17.5 + y1)
                                 for n, harf in enumerate((O, T, S)) for x0, y0, x1, y1 in harf], FOOT_T - 0.3, FOOT_T + OTS_H)
        boolean(taban, ots, 'UNION'); bpy.data.objects.remove(ots, do_unlink=True)
        taban.data.materials.clear(); taban.data.materials.append(M_BLACK); taban.data.materials.append(M_WHITE)
        for f in taban.data.polygons: f.material_index = int(f.center.z > FOOT_T + 0.01 and f.center.y < -12)
    legs += [taban, direk, yuva]
bpy.data.objects.remove(cut, do_unlink=True)

# =====================================================================
# STL disa aktarma (birlestirilmis, baski yonunde)
# =====================================================================
KATI = {}   # ad -> baski agi, montaj konumunda (kesit resmi icin)
def export_part(fname, base, adds=(), subs=(), rot=None, keep=None, orta=False):
    me = base.data.copy(); tmp = link(bpy.data.objects.new("exp", me))
    if adds:
        srcs = [link(bpy.data.objects.new("a", a.data.copy())) for a in adds]
        t = join("ekler", srcs)
        for o in srcs: bpy.data.objects.remove(o, do_unlink=True)
        boolean(tmp, t, 'UNION'); bpy.data.objects.remove(t, do_unlink=True)
    if keep is not None:   # (z0, z1): sadece bu yukseklik araligini birak (govdeyi ikiye bolmek icin)
        z0, z1 = keep
        t = box_mesh("kesit", (200, 200, z1 - z0), (0, 0, (z0 + z1) / 2)); boolean(tmp, t, 'INTERSECT'); bpy.data.objects.remove(t, do_unlink=True)
    for s in subs:
        t = link(bpy.data.objects.new("s", s.data.copy())); boolean(tmp, t, 'DIFFERENCE'); bpy.data.objects.remove(t, do_unlink=True)
    if rot is not None: tmp.data.transform(rot)
    co = [v.co for v in tmp.data.vertices]
    cx, cy = [(min(c[i] for c in co) + max(c[i] for c in co)) / 2 if orta else 0 for i in (0, 1)]
    kaydir = Matrix.Translation((-cx, -cy, -min(c.z for c in co)))
    tmp.data.transform(kaydir)
    bm = bmesh.new(); bm.from_mesh(tmp.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=0.0005)
    loose = [e for e in bm.edges if not e.link_faces]
    if loose: bmesh.ops.delete(bm, geom=loose, context='EDGES')
    bad = [e for e in bm.edges if not e.is_manifold and len(e.link_faces) == 1]
    if bad: bmesh.ops.holes_fill(bm, edges=bad, sides=0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.normal_update()
    gorulen = set()      # komsu motor deliginin kestigi flans civatalarindan havada kalan kirintilar
    for v0 in list(bm.verts):
        if not v0.is_valid or v0 in gorulen: continue
        ada, sira = {v0}, [v0]
        while sira:
            for e in sira.pop().link_edges:
                for v in e.verts:
                    if v not in ada: ada.add(v); sira.append(v)
        gorulen |= ada
        if len(ada) < 60: bmesh.ops.delete(bm, geom=list(ada), context='VERTS')
    for e in [e for e in bm.edges if len(e.link_faces) == 4]:   # ucgenlemede cakisan kosegen: bir cifti ortadan bol
        f0, *diger = e.link_faces
        cift = (f0, max(diger, key=lambda f: f.normal.dot(f0.normal)))
        orta_n = bm.verts.new((e.verts[0].co + e.verts[1].co) / 2)
        for f in cift:
            v = list(f.verts)
            i = next(i for i in range(3) if v[i] in e.verts and v[(i + 1) % 3] in e.verts)
            va, vb, vc = v[i], v[(i + 1) % 3], v[(i + 2) % 3]
            mi = f.material_index; bm.faces.remove(f)
            for yeni in ((va, orta_n, vc), (orta_n, vb, vc)): bm.faces.new(yeni).material_index = mi
    bm.to_mesh(tmp.data)
    nm = sum(1 for e in bm.edges if not e.is_manifold); bm.free()
    KATI[fname[:-4]] = tmp.data.copy()
    KATI[fname[:-4]].transform((kaydir @ (rot or Matrix.Identity(4))).inverted())
    print(f"{fname}: verts={len(tmp.data.vertices)} non_manifold_edges={nm}")
    for o in bpy.context.view_layer.objects: o.select_set(False)
    tmp.select_set(True); bpy.context.view_layer.objects.active = tmp
    bpy.ops.wm.stl_export(filepath=os.path.join(STL_DIR, fname), export_selected_objects=True)
    bpy.data.objects.remove(tmp, do_unlink=True)

FLIP = Matrix.Rotation(math.pi, 4, 'X')
YATIR = Matrix.Rotation(-math.pi / 2, 4, 'X')   # D duzlugu (+Y) tablaya gelir
export_part("1_burun.stl", nose, [nose_gold, nose_text], [yuva_burun])
print(f"GOVDE_BOLME_Z={SPLIT:.2f}  alt={SPLIT:.2f}mm  ust={BODY_L - SPLIT:.2f}mm")
export_part("2a_govde_alt.stl", body, [body_marks, body_text, body_details, aft], [holes_obj, yuva_alt], rot=FLIP, keep=(-100, SPLIT))   # kesik yuz tablada, motor yuvalari yukari
export_part("2b_govde_ust.stl", body, [body_marks, body_text, body_details, burun_pimi], [yuva_ust], keep=(SPLIT, BODY_L + 100))        # kesik yuz tablada, burun pimi yukarida
P, w, rot = mounts[0]
M = rot.to_4x4(); M.translation = P
Minv = Matrix.Translation((0, 0, MT1s)) @ M.inverted()
export_part("3_motor_x4.stl", engines[0], rot=Minv)
export_part("4_govde_pimi.stl", pim, rot=YATIR, orta=True)
for lg in legs:
    export_part(lg.name + ".stl", lg, rot=YATIR if "direk" in lg.name else None, orta=True)

# renkli ciktilar GitHub sinirinin altinda kalsin (STL'ler yukarida tam cozunurlukte yazildi)
for o in (nose_text, body_text): sadelestir(o)

PARCA = {}   # ad -> montaj konumunda renkli kopyalar (patlatilmis gorunum icin)
def yaz(ad):
    """secili nesneleri renkli OBJ + GLB yazar."""
    bpy.ops.wm.obj_export(filepath=os.path.join(RENK_DIR, ad + ".obj"), export_selected_objects=True, export_materials=True,
                          apply_modifiers=True, export_uv=False)
    bpy.ops.export_scene.gltf(filepath=os.path.join(GLB_DIR, ad + ".glb"), export_format='GLB', use_selection=True)

def export_glb(ad, objs, pre=None, keep=None, subs=(), adds=()):
    tmp = []
    for o in objs:
        t = link(bpy.data.objects.new(o.name, o.data.copy()))
        if keep is not None:
            zs = [v.co.z for v in t.data.vertices]
            if not zs or max(zs) <= keep[0] or min(zs) >= keep[1]:
                bpy.data.objects.remove(t, do_unlink=True); continue
            z0, z1 = keep
            if o == body_marks: z0, z1 = z0 + 0.02, z1 - 0.02   # kesik yuzde renkler cakismasin
            b = box_mesh("kesit", (200, 200, z1 - z0), (0, 0, (z0 + z1) / 2)); boolean(t, b, 'INTERSECT'); bpy.data.objects.remove(b, do_unlink=True)
            if len(t.data.vertices) == 0:
                bpy.data.objects.remove(t, do_unlink=True); continue
        for s in subs:
            b = link(bpy.data.objects.new("s", s.data.copy())); boolean(t, b, 'DIFFERENCE'); bpy.data.objects.remove(b, do_unlink=True)
        tmp.append(t)
    tmp += [link(bpy.data.objects.new(a.name, a.data.copy())) for a in adds]
    PARCA[ad] = [t.data.copy() for t in tmp]
    if pre is not None:
        for t in tmp: t.data.transform(pre)
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for t in tmp: t.select_set(True)
    bpy.context.view_layer.objects.active = tmp[0]
    yaz(ad)
    for t in tmp: bpy.data.objects.remove(t, do_unlink=True)

def tablaya(ob, rot=Matrix.Identity(4)):
    co = [rot @ v.co for v in ob.data.vertices]
    return Matrix.Translation(tuple(-(min(c[i] for c in co) + max(c[i] for c in co)) / 2 if i < 2 else -min(c.z for c in co) for i in range(3))) @ rot

export_glb("1_burun", [nose, nose_gold, nose_text], subs=[yuva_burun])
export_glb("2a_govde_alt", [body, body_marks, body_text, body_details, aft], keep=(-100, SPLIT), subs=[holes_obj, yuva_alt])
export_glb("2b_govde_ust", [body, body_marks, body_text, body_details], keep=(SPLIT, BODY_L + 100), subs=[yuva_ust], adds=[burun_pimi])
export_glb("3_motor_x4", [engines[0]], pre=Minv)
pim.data.transform(Matrix.Translation((0, 0, SPLIT)))
export_glb("4_govde_pimi", [pim], pre=tablaya(pim, YATIR))
for lg in legs:
    export_glb(lg.name, [lg], pre=tablaya(lg, YATIR if "direk" in lg.name else Matrix.Identity(4)))
print("PARCA_OBJ_OK")
bpy.data.objects.remove(holes_obj, do_unlink=True)

# =====================================================================
# render
# =====================================================================
world = bpy.data.worlds.new("W"); sc.world = world; world.color = (0.75, 0.77, 0.80)
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading
sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_cavity = True; sh.cavity_type = 'BOTH'
sh.show_specular_highlight = True; sh.show_shadows = True
sc.render.film_transparent = False
sc.render.image_settings.color_mode = 'RGB'; sc.render.image_settings.compression = 100
cam = link(bpy.data.objects.new("Kamera", bpy.data.cameras.new("Kamera"))); sc.camera = cam
def shot(fname, loc, target, lens=85, ortho=None, res=(1000, 1400)):
    sc.render.resolution_x, sc.render.resolution_y = res
    cam.location = loc; cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if ortho: cam.data.type = 'ORTHO'; cam.data.ortho_scale = ortho
    else: cam.data.type = 'PERSP'; cam.data.lens = lens
    sc.render.filepath = os.path.join(OUT, fname); bpy.ops.render.render(write_still=True)

for lg in legs: lg.hide_render = True
shot("render_on.png", (220, 0, TOTAL / 2), (0, 0, TOTAL / 2), ortho=TOTAL + 8)
shot("render_yazi.png", (55, -5, EXT + TZ6 + 8), (0, 0, EXT + TZ6), lens=85, res=(1200, 900))
shot("render_burun.png", (68, 15, EXT + BODY_L + 14), (0, 0, EXT + BODY_L + 9), lens=85, res=(1200, 900))
for k in range(4):   # 4 yandan kontrol: her yonde cerceveler var mi
    a = math.radians(90 * k)
    shot(f"kontrol_{90*k:03d}.png", (220 * math.cos(a), 220 * math.sin(a), TOTAL / 2), (0, 0, TOTAL / 2),
         ortho=TOTAL + 6, res=(420, 1300))

# egik: stand uzerinde
for lg in legs: lg.hide_render = False
assy.matrix_world = DISP
bpy.context.view_layer.update()
c = axis_pt(TOTAL / 2)
shot("render_stand.png", (c.x + 40, -230, c.z + 40), (c.x, 0, c.z - 8), lens=55, res=(1600, 1100))
shot("render_stand_34.png", (c.x - 150, -170, c.z + 60), (c.x, 0, c.z - 8), lens=50, res=(1600, 1100))
a = axis_pt(0)
shot("render_motor.png", (a.x - 40, -45, a.z + 10), (a.x + 6, 0, a.z + 2), lens=60, res=(1400, 1000))

ox = axis_pt(EXT + seg_z(7, 0.25)).x + 4
shot("render_ots.png", (ox, -45, 38), (ox, -16.5, 2.5), ortho=18, res=(900, 600))

# patlatilmis gorunum: fuze yatay, parcalar eksen boyunca ayrik; ayaklar asagida dikey ayrik
gizli = [o for o in sc.collection.objects if o.type == 'MESH']
for o in gizli: o.hide_render = True
yatay = Matrix.Rotation(math.pi / 2, 4, 'Y') @ Matrix.Rotation(-math.pi / 2, 4, 'Z')
ox = (axis_pt(LZ).x + axis_pt(EXT + seg_z(7, 0.25)).x) / 2 - TOTAL / 2 - 16
patlak = []
def ekle(me, M, renk=None):
    o = link(bpy.data.objects.new("p", me.copy())); o.data.transform(M); patlak.append(o)
    if renk:   # tek renge boya
        o.data.materials.clear(); o.data.materials.append(renk)
        for f in o.data.polygons: f.material_index = 0
    return o
def temizle():
    for o in patlak: bpy.data.objects.remove(o, do_unlink=True)
    patlak.clear()
def fuzede(z): return Matrix.Translation((ox, 0, 118)) @ yatay @ Matrix.Translation((0, 0, z))
M_GRI = mat("Gri_gorunum", (0.28, 0.29, 0.31), 0, 0.6)   # delikler secilsin diye siyah yerine
def gri(me, M):
    o = ekle(me, M)
    o.data.materials[0] = M_GRI
for e in engines: ekle(e.data, fuzede(EXT - 16))
for ad, z in (("2a_govde_alt", EXT), ("4_govde_pimi", EXT + 13), ("2b_govde_ust", EXT + 26), ("1_burun", EXT + BODY_L + 40)):
    for me in PARCA[ad]: ekle(me, fuzede(z))
for i, lg in enumerate(legs):
    gri(lg.data, Matrix.Translation((0, 0, (0, 14, 30)[i % 3])))
shot("render_parcalar.png", (c.x - 280, -370, 286), (c.x - 8, 0, 69), ortho=240, res=(1600, 1100))
temizle()
for k, lg in enumerate((legs[2], legs[5])):   # yuvalar ters cevrilmis: alttaki soket gorunsun
    co = [v.co for v in lg.data.vertices]
    orta_n = Vector([(min(v[i] for v in co) + max(v[i] for v in co)) / 2 for i in range(3)])
    gri(lg.data, Matrix.Translation((k * 24 - 12, 0, 0)) @ Matrix.Rotation(math.pi, 4, 'X') @ Matrix.Translation(-orta_n))
shot("render_yuva_alt.png", (-40, -70, 90), (0, 0, 0), ortho=48, res=(1000, 700))
temizle()

# yarim kesit: her gecme takili halde, her parca ayri renk
renkler = [mat(f"k{n}", rgb) for n, rgb in enumerate(((0.05, 0.22, 0.65), (0.75, 0.04, 0.03), (0.04, 0.42, 0.12),
                                                      (0.85, 0.55, 0.02), (0.85, 0.20, 0.01), (0.30, 0.08, 0.45)))]
mavi, kirmizi, yesil, sari, turuncu, mor = renkler
kesit_kutu = box_mesh("yari", (600, 300, 600), (0, -150.004, 0)); sc.collection.objects.unlink(kesit_kutu)   # kesim yuzu ag koseleriyle cakismasin
def kesit(me, M, renk):
    o = ekle(me, M, renk)
    b = link(bpy.data.objects.new("y", kesit_kutu.data.copy())); boolean(o, b, 'DIFFERENCE'); bpy.data.objects.remove(b, do_unlink=True)
    # kesit yuzu parlak, arkada kalan ic yuzeyler koyu: bosluklar secilsin
    o.data.materials.clear(); o.data.materials.append(renk); o.data.materials.append(mat("koyu", tuple(0.3 * x for x in renk.diffuse_color[:3])))
    for f in o.data.polygons: f.material_index = 0 if abs(f.center.y) < 0.01 and abs(f.normal.y) > 0.99 else 1
orta_x = (axis_pt(LZ).x + axis_pt(EXT + seg_z(7, 0.25)).x) / 2
yat = Matrix.Translation((orta_x - TOTAL / 2, 0, 80)) @ Matrix.Rotation(math.pi / 2, 4, 'Y') 
def govdede(z=0.0): return yat @ Matrix.Translation((0, 0, EXT + z))
kesit(KATI["2a_govde_alt"], govdede(), mavi)
kesit(KATI["4_govde_pimi"], govdede(SPLIT), kirmizi)
kesit(KATI["2b_govde_ust"], govdede(), yesil)
kesit(KATI["1_burun"], govdede(BODY_L), sari)
for k in (0, 2):
    kesit(KATI["3_motor_x4"], govdede() @ Matrix.Rotation(k * math.pi / 2, 4, 'Z'), turuncu)
for n, ad in enumerate(AYAKLAR):
    kesit(KATI[ad], Matrix.Identity(4), (mor, kirmizi, yesil)[n % 3])
sh.light = 'FLAT'; sh.show_cavity = False; sh.show_shadows = False; sh.show_object_outline = True
sh.object_outline_color = (0, 0, 0)
shot("render_montaj.png", (orta_x, -300, 44), (orta_x, 0, 44), ortho=168, res=(1800, 1150))
sh.light = 'STUDIO'; sh.show_cavity = True; sh.show_shadows = True; sh.show_object_outline = False
temizle()
for o in gizli: o.hide_render = False

# Blender penceresi ayarlari: mm olcegi icin gorus mesafesi, renkli gorunum, modele odak
cam.data.clip_start, cam.data.clip_end = 0.5, 20000
c = axis_pt(TOTAL / 2)
for scr in bpy.data.screens:
    for area in scr.areas:
        if area.type != 'VIEW_3D': continue
        for sp in area.spaces:
            if sp.type != 'VIEW_3D': continue
            sp.clip_start, sp.clip_end = 0.5, 20000
            sp.shading.type = 'SOLID'; sp.shading.color_type = 'MATERIAL'
            sp.shading.show_cavity = True; sp.shading.cavity_type = 'BOTH'
            sp.overlay.grid_scale = 1.0
            r3 = sp.region_3d
            r3.view_location = c; r3.view_distance = 260
            # duz (yana yatik olmayan) bakis: one dogru 15 derece, yukaridan 18 derece
            from mathutils import Euler
            r3.view_rotation = Euler((math.radians(72), 0.0, math.radians(15)), 'XYZ').to_quaternion()
            r3.view_perspective = 'PERSP'
sc.tool_settings.use_snap = False
root = bpy.data.objects.new("kok", None); link(root)
for o in (assy, *legs): o.parent = root
bpy.context.view_layer.update()   # GLB: 1 birim = 1 mm (Blender sahnesiyle ayni)
for o in bpy.context.view_layer.objects: o.select_set(False)
for o in bpy.context.view_layer.objects: o.select_set(o.type == 'MESH')
yaz("0_yildirimhan_tamami")
print("OBJ_OK")
bpy.data.orphans_purge(do_recursive=True)
sc.render.filepath = "//render.png"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "yildirimhan.blend"), compress=True)
if os.path.exists(os.path.join(OUT, "yildirimhan.blend1")): os.remove(os.path.join(OUT, "yildirimhan.blend1"))
print("BITTI")
