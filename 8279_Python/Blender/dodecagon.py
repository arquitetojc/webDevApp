# ============================================================
# DODECAGON EXHIBITION PAVILION
# Blender 3.6+ / 4.x
# Run from Blender: Scripting workspace > New > paste > Run Script
#
# Units: metres
# Geometry only: no materials, textures, signs, flags or furniture.
# ============================================================

import bpy
import math
from mathutils import Vector

# ------------------------- PARAMETERS -------------------------

SIDES = 12
SIDE_LENGTH = 10.0
WALL_HEIGHT = 8.0

# Six independent rectangular booth blocks.
BOOTH_COUNT = 6
BOOTH_LENGTH = 8.0       # along the outside wall
BOOTH_DEPTH = 4.0        # radial/inward direction
BOOTH_HEIGHT = 3.5
BOOTH_WALL_GAP = 1.0     # clear gap from outside wall to booth outer edge
BOOTH_FLOOR_RAISE = 0.10

# Two opposite auditorium entrances.
ENTRANCE_WIDTH = 5.0
ENTRANCE_HEIGHT = 4.5
ENTRANCE_FACE_INDEX = 2  # opposite entrance is automatically index + 6

# Central decagonal raised seating platform.
SEATING_SIDES = 10
SEATING_RADIUS = 4.6410  # approximate outer radius based on supplied drawing
SEATING_BASE_RAISE = 0.30
SEATING_HEIGHT = 0.40    # platform thickness above the raised base level

# Main floor / shell.
FLOOR_THICKNESS = 0.20
GLAZING_THICKNESS = 0.12
MULLION_WIDTH = 0.10
MULLION_DEPTH = 0.14
GLAZING_SILL = 0.0
GLAZING_HEAD = WALL_HEIGHT

# Roof structure.
ROOF_LEVEL = WALL_HEIGHT
ROOF_DECK_THICKNESS = 0.20
INSULATION_THICKNESS = 0.12
TRUSS_DEPTH = 1.20
TRUSS_CHORD_SIZE = 0.12
TRUSS_WEB_SIZE = 0.08
TRUSS_SPACING = 3.0
ROOF_OVERHANG = 0.35

# Round HVAC duct.
HVAC_DIAMETER = 0.80
HVAC_MAIN_Z = ROOF_LEVEL - 0.45
HVAC_BRANCH_DIAMETER = 0.35

# Two entrance ramps, from main floor to +0.20 m.
RAMP_RISE = 0.20
RAMP_LENGTH = 2.40
RAMP_WIDTH = 5.0

# Booths arranged around six perimeter faces. Face indices are
# distributed evenly around the dodecagon, avoiding the two entrances.
# The default positions are face indices 0, 1, 4, 7, 10, 11.
BOOTH_FACE_INDICES = [0, 1, 4, 7, 10, 11]

# ---------------------- SCENE UTILITIES -----------------------

def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for datablocks in (bpy.data.meshes, bpy.data.curves, bpy.data.materials):
        # Remove orphaned datablocks only.
        for datablock in list(datablocks):
            if datablock.users == 0:
                datablocks.remove(datablock)

def make_collection(name, parent=None):
    col = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(col)
    return col

def move_to_collection(obj, collection):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    collection.objects.link(obj)

def cube_obj(name, location, dimensions, collection, rotation_z=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dimensions
    obj.rotation_euler[2] = rotation_z
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    move_to_collection(obj, collection)
    return obj

def cylinder_between(name, p1, p2, radius, collection, vertices=16):
    p1, p2 = Vector(p1), Vector(p2)
    delta = p2 - p1
    length = delta.length
    midpoint = (p1 + p2) * 0.5
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices, radius=radius, depth=length, location=midpoint
    )
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = delta.to_track_quat('Z', 'Y').to_euler()
    move_to_collection(obj, collection)
    return obj

def beam_between(name, p1, p2, thickness, collection):
    return cylinder_between(name, p1, p2, thickness * 0.5, collection, vertices=8)

def polygon_points(sides, radius, rotation_deg=15.0, z=0.0):
    return [
        (radius * math.cos(math.radians(rotation_deg + i * 360.0 / sides)),
         radius * math.sin(math.radians(rotation_deg + i * 360.0 / sides)),
         z)
        for i in range(sides)
    ]

def make_prism(name, points_xy, z_bottom, z_top, collection):
    n = len(points_xy)
    verts = [(x, y, z_bottom) for x, y in points_xy] + \
            [(x, y, z_top) for x, y in points_xy]
    faces = [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, j, n + j, n + i))
    mesh = bpy.data.meshes.new(name + "_Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.materials.clear()
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    return obj

def dodecagon_geometry():
    radius = SIDE_LENGTH / (2.0 * math.sin(math.pi / SIDES))
    # 15 degree rotation gives horizontal top and bottom sides.
    pts = polygon_points(SIDES, radius, 15.0)
    return radius, pts

def face_data(points, index):
    a = Vector(points[index])
    b = Vector(points[(index + 1) % len(points)])
    edge = b - a
    tangent = edge.normalized()
    midpoint = (a + b) * 0.5
    # For this counter-clockwise polygon, left normal points inward.
    inward = Vector((-tangent.y, tangent.x, 0)).normalized()
    outward = -inward
    angle = math.atan2(tangent.y, tangent.x)
    return midpoint, tangent, inward, outward, angle

def face_point(midpoint, tangent, inward, along, radial):
    p = midpoint + tangent * along + inward * radial
    return (p.x, p.y, p.z)

def add_wall_segment(name, p1, p2, z0, z1, thickness, collection):
    midpoint = (Vector(p1) + Vector(p2)) * 0.5
    length = (Vector(p2) - Vector(p1)).length
    angle = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    return cube_obj(
        name,
        (midpoint.x, midpoint.y, (z0 + z1) * 0.5),
        (length, thickness, z1 - z0),
        collection,
        angle
    )

# ------------------------- BUILD MODEL ------------------------

clear_scene()
root = make_collection("EXHIBITION_PAVILION")
floors = make_collection("01_FLOORS", root)
shell = make_collection("02_GLASS_AND_ENTRANCES", root)
booths_col = make_collection("03_INDEPENDENT_BOOTHS", root)
seating_col = make_collection("04_CENTRAL_SEATING", root)
roof_col = make_collection("05_STEEL_ROOF", root)
hvac_col = make_collection("06_HVAC", root)
lighting_col = make_collection("07_FUTURE_LIGHTING_REFERENCE", root)
ramps_col = make_collection("08_RAMP_ACCESS", root)

radius, outer_pts = dodecagon_geometry()
outer_radius = radius
inner_radius = radius - BOOTH_WALL_GAP - BOOTH_DEPTH

# Main dodecagonal floor slab.
floor_xy = [(p[0], p[1]) for p in outer_pts]
make_prism("Main_Dodecagon_Floor", floor_xy, -FLOOR_THICKNESS, 0.0, floors)

# Booth floor pads, independent and raised 100 mm.
# Their outside edge is exactly 1 m inward from the exterior wall.
for booth_no, face_index in enumerate(BOOTH_FACE_INDICES, start=1):
    midpoint, tangent, inward, outward, angle = face_data(outer_pts, face_index)
    centre = midpoint + inward * (BOOTH_WALL_GAP + BOOTH_DEPTH * 0.5)
    cube_obj(
        f"Booth_{booth_no:02d}_Raised_Floor",
        (centre.x, centre.y, BOOTH_FLOOR_RAISE * 0.5),
        (BOOTH_LENGTH, BOOTH_DEPTH, BOOTH_FLOOR_RAISE),
        booths_col,
        angle
    )
    # Independent booth block: solid rectangular mass, no shared partitions.
    cube_obj(
        f"Booth_{booth_no:02d}_Block",
        (centre.x, centre.y, BOOTH_FLOOR_RAISE + BOOTH_HEIGHT * 0.5),
        (BOOTH_LENGTH, BOOTH_DEPTH, BOOTH_HEIGHT),
        booths_col,
        angle
    )

# Outer perimeter: two opposite entrance faces; remaining ten faces glazed.
entrance_faces = {ENTRANCE_FACE_INDEX % SIDES,
                  (ENTRANCE_FACE_INDEX + SIDES // 2) % SIDES}

for i in range(SIDES):
    midpoint, tangent, inward, outward, angle = face_data(outer_pts, i)
    p_a = outer_pts[i]
    p_b = outer_pts[(i + 1) % SIDES]

    if i in entrance_faces:
        # Solid wall returns at both sides of a centred clear entrance.
        half = ENTRANCE_WIDTH * 0.5
        half_side = SIDE_LENGTH * 0.5
        add_wall_segment(
            f"Entrance_{i:02d}_Left_Return",
            face_point(midpoint, tangent, inward, -half_side, 0),
            face_point(midpoint, tangent, inward, -half, 0),
            0.0, WALL_HEIGHT, 0.25, shell
        )
        add_wall_segment(
            f"Entrance_{i:02d}_Right_Return",
            face_point(midpoint, tangent, inward, half, 0),
            face_point(midpoint, tangent, inward, half_side, 0),
            0.0, WALL_HEIGHT, 0.25, shell
        )
        add_wall_segment(
            f"Entrance_{i:02d}_Header",
            face_point(midpoint, tangent, inward, -half, 0),
            face_point(midpoint, tangent, inward, half, 0),
            ENTRANCE_HEIGHT, WALL_HEIGHT, 0.25, shell
        )
        # Door threshold / jamb reference geometry; central opening remains empty.
        for side in (-1, 1):
            pos = midpoint + tangent * (side * half) + outward * 0.02
            cube_obj(
                f"Entrance_{i:02d}_Jamb_{'L' if side < 0 else 'R'}",
                (pos.x, pos.y, ENTRANCE_HEIGHT * 0.5),
                (0.12, 0.16, ENTRANCE_HEIGHT),
                shell,
                angle
            )
    else:
        # Full-height blank glazing wall represented by thin geometry panels.
        # Panels are subdivided into three bays with mullions.
        bay_count = 3
        bay_width = SIDE_LENGTH / bay_count
        for bay in range(bay_count):
            centre_along = -SIDE_LENGTH * 0.5 + bay_width * (bay + 0.5)
            pos = midpoint + tangent * centre_along + outward * (GLAZING_THICKNESS * 0.5)
            cube_obj(
                f"Glazing_Face_{i:02d}_Panel_{bay+1}",
                (pos.x, pos.y, (GLAZING_SILL + GLAZING_HEAD) * 0.5),
                (bay_width - MULLION_WIDTH, GLAZING_THICKNESS,
                 GLAZING_HEAD - GLAZING_SILL),
                shell,
                angle
            )
        # Vertical mullions at bay divisions.
        for m in range(bay_count + 1):
            along = -SIDE_LENGTH * 0.5 + m * bay_width
            pos = midpoint + tangent * along + outward * (MULLION_DEPTH * 0.5)
            cube_obj(
                f"Glazing_Face_{i:02d}_Mullion_{m+1}",
                (pos.x, pos.y, WALL_HEIGHT * 0.5),
                (MULLION_WIDTH, MULLION_DEPTH, WALL_HEIGHT),
                shell,
                angle
            )
        # Top and bottom rails.
        for z in (0.08, WALL_HEIGHT - 0.08):
            pos = midpoint + outward * (MULLION_DEPTH * 0.5)
            cube_obj(
                f"Glazing_Face_{i:02d}_Rail_{int(z*100)}",
                (pos.x, pos.y, z),
                (SIDE_LENGTH, MULLION_DEPTH, 0.12),
                shell,
                angle
            )

# Central decagonal seating platform.
# The whole platform base begins at +0.30 m and the seating deck is 0.40 m thick.
seat_radius = SEATING_RADIUS
seat_pts = polygon_points(SEATING_SIDES, seat_radius, 18.0)
seat_xy = [(p[0], p[1]) for p in seat_pts]
make_prism(
    "Central_Decagon_Seating_Base",
    seat_xy,
    SEATING_BASE_RAISE,
    SEATING_BASE_RAISE + SEATING_HEIGHT,
    seating_col
)
# Inner decagonal inset edge/ring as a low perimeter curb, 0.15m wide.
inner_seat_radius = seat_radius - 0.15
inner_pts = polygon_points(SEATING_SIDES, inner_seat_radius, 18.0)
for i in range(SEATING_SIDES):
    a = Vector(seat_pts[i])
    b = Vector(seat_pts[(i + 1) % SEATING_SIDES])
    ia = Vector(inner_pts[i])
    ib = Vector(inner_pts[(i + 1) % SEATING_SIDES])
    # A thin raised edge on the seating platform, kept low.
    mid = (a + b) * 0.5
    edge = b - a
    ang = math.atan2(edge.y, edge.x)
    cube_obj(
        f"Seating_Perimeter_Edge_{i+1:02d}",
        (mid.x, mid.y, SEATING_BASE_RAISE + SEATING_HEIGHT + 0.05),
        (edge.length, 0.10, 0.10),
        seating_col,
        ang
    )

# Auditorium entrance ramps: placed at the two entrance faces.
for ramp_no, face_index in enumerate(sorted(entrance_faces), start=1):
    midpoint, tangent, inward, outward, angle = face_data(outer_pts, face_index)
    # Ramp runs inward from the exterior entrance toward the raised auditorium zone.
    ramp_centre = midpoint + inward * (RAMP_LENGTH * 0.5 + 0.15)
    ramp_angle = angle
    # Ramp wedge mesh: width across the entrance, length radially inward.
    half_w = RAMP_WIDTH * 0.5
    half_l = RAMP_LENGTH * 0.5
    local = [
        (-half_w, -half_l, 0.0),
        ( half_w, -half_l, 0.0),
        ( half_w,  half_l, RAMP_RISE),
        (-half_w,  half_l, RAMP_RISE),
    ]
    # Local x follows face tangent, local y follows inward direction.
    verts = []
    for x, y, z in local:
        v = ramp_centre + tangent * x + inward * y
        verts.append((v.x, v.y, z))
    verts += [(x, y, z - 0.12) for x, y, z in verts]
    faces = [(0, 1, 2, 3), (7, 6, 5, 4),
             (0, 4, 5, 1), (1, 5, 6, 2),
             (2, 6, 7, 3), (3, 7, 4, 0)]
    mesh = bpy.data.meshes.new(f"Auditorium_Ramp_{ramp_no}_Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(f"Auditorium_Ramp_{ramp_no}", mesh)
    ramps_col.objects.link(obj)

# ------------------------- ROOF SYSTEM -------------------------

# Roof deck and insulation are separate polygonal slabs.
roof_radius = outer_radius + ROOF_OVERHANG
roof_pts = polygon_points(SIDES, roof_radius, 15.0)
roof_xy = [(p[0], p[1]) for p in roof_pts]
make_prism(
    "Roof_Deck",
    roof_xy,
    ROOF_LEVEL + TRUSS_DEPTH,
    ROOF_LEVEL + TRUSS_DEPTH + ROOF_DECK_THICKNESS,
    roof_col
)
make_prism(
    "Roof_Underside_Insulation",
    roof_xy,
    ROOF_LEVEL + TRUSS_DEPTH - INSULATION_THICKNESS,
    ROOF_LEVEL + TRUSS_DEPTH,
    roof_col
)

# Perimeter roof ring beams.
for i in range(SIDES):
    p1 = roof_pts[i]
    p2 = roof_pts[(i + 1) % SIDES]
    beam_between(
        f"Roof_Perimeter_Ring_Beam_{i+1:02d}",
        (p1[0], p1[1], ROOF_LEVEL + TRUSS_DEPTH - 0.08),
        (p2[0], p2[1], ROOF_LEVEL + TRUSS_DEPTH - 0.08),
        0.20, roof_col
    )

# Radial/parallel truss lines: chord and triangular web members.
# Trusses span across the building on a set of evenly spaced parallel axes.
# Each truss is a simple flat Warren-style assembly.
def make_truss_for_face(face_index, truss_no):
    mid, tangent, inward, outward, angle = face_data(outer_pts, face_index)
    # Chord runs parallel to this perimeter face, inset from the outer edge.
    p_left = mid + tangent * (-SIDE_LENGTH * 0.5) + inward * 0.5
    p_right = mid + tangent * (SIDE_LENGTH * 0.5) + inward * 0.5
    z_low = ROOF_LEVEL + 0.05
    z_high = ROOF_LEVEL + TRUSS_DEPTH
    beam_between(
        f"Truss_{truss_no:02d}_Bottom_Chord",
        (p_left.x, p_left.y, z_low),
        (p_right.x, p_right.y, z_low),
        TRUSS_CHORD_SIZE, roof_col
    )
    beam_between(
        f"Truss_{truss_no:02d}_Top_Chord",
        (p_left.x, p_left.y, z_high),
        (p_right.x, p_right.y, z_high),
        TRUSS_CHORD_SIZE, roof_col
    )
    panels = 8
    nodes_low = []
    nodes_top = []
    for j in range(panels + 1):
        t = j / panels
        p = p_left.lerp(p_right, t)
        nodes_low.append((p.x, p.y, z_low))
        nodes_top.append((p.x, p.y, z_high))
    for j in range(panels):
        beam_between(
            f"Truss_{truss_no:02d}_Web_V_{j+1:02d}",
            nodes_low[j], nodes_top[j], TRUSS_WEB_SIZE, roof_col
        )
        if j < panels - 1:
            if j % 2 == 0:
                beam_between(
                    f"Truss_{truss_no:02d}_Web_D_{j+1:02d}",
                    nodes_low[j], nodes_top[j+1], TRUSS_WEB_SIZE, roof_col
                )
            else:
                beam_between(
                    f"Truss_{truss_no:02d}_Web_D_{j+1:02d}",
                    nodes_top[j], nodes_low[j+1], TRUSS_WEB_SIZE, roof_col
                )

# Use six trusses aligned with the six booth sectors, plus intermediate members.
for idx, face_index in enumerate([0, 2, 4, 6, 8, 10], start=1):
    make_truss_for_face(face_index, idx)

# Cross purlins around the roof, represented by radial members.
for i in range(SIDES):
    a = roof_pts[i]
    b = roof_pts[(i + 1) % SIDES]
    for j in range(1, 4):
        t = j / 4.0
        p = Vector(a).lerp(Vector(b), t)
        beam_between(
            f"Roof_Purlin_Face_{i+1:02d}_{j}",
            (p.x, p.y, ROOF_LEVEL + TRUSS_DEPTH - 0.10),
            (0.0, 0.0, ROOF_LEVEL + TRUSS_DEPTH - 0.10),
            0.10, roof_col
        )

# ------------------------- HVAC DUCTS --------------------------

# Central circular main duct: a ring-like horizontal cylinder.
bpy.ops.mesh.primitive_cylinder_add(
    vertices=48,
    radius=HVAC_DIAMETER * 0.5,
    depth=outer_radius * 1.20,
    location=(0.0, 0.0, HVAC_MAIN_Z),
    rotation=(0.0, math.pi * 0.5, 0.0)
)
main_duct = bpy.context.object
main_duct.name = "HVAC_Main_Round_Duct"
move_to_collection(main_duct, hvac_col)

# Six branches extending radially from the central main duct region.
for i in range(6):
    ang = math.radians(i * 60.0)
    start = (0.0, 0.0, HVAC_MAIN_Z)
    end = (outer_radius * 0.62 * math.cos(ang),
           outer_radius * 0.62 * math.sin(ang),
           HVAC_MAIN_Z)
    cylinder_between(
        f"HVAC_Branch_{i+1:02d}",
        start, end, HVAC_BRANCH_DIAMETER * 0.5, hvac_col, vertices=32
    )

# ---------------- FUTURE LIGHTING REFERENCE ZONES --------------

# Empty reference points only; no light fixtures are created.
for i in range(6):
    ang = math.radians(i * 60.0)
    empty = bpy.data.objects.new(f"Future_Light_Reference_{i+1:02d}", None)
    empty.empty_display_type = 'SPHERE'
    empty.empty_display_size = 0.18
    empty.location = (
        outer_radius * 0.48 * math.cos(ang),
        outer_radius * 0.48 * math.sin(ang),
        ROOF_LEVEL + TRUSS_DEPTH - 0.25
    )
    lighting_col.objects.link(empty)

# ------------------------- FINISH ------------------------------

# Set units and a useful top/three-quarter viewport.
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = 1.0

# Select the main floor as a convenient starting object.
bpy.ops.object.select_all(action='DESELECT')
main_floor = bpy.data.objects.get("Main_Dodecagon_Floor")
if main_floor:
    main_floor.select_set(True)
    bpy.context.view_layer.objects.active = main_floor

# Set origin cursor at the centre.
scene.cursor.location = (0.0, 0.0, 0.0)

print("Dodecagon Exhibition Pavilion generated.")
print(f"Outer side length: {SIDE_LENGTH:.2f} m")
print(f"Outer vertex-to-vertex diameter: {2*outer_radius:.2f} m")
print(f"Booths generated: {len(BOOTH_FACE_INDICES)}")
print(f"Auditorium entrances: {len(entrance_faces)}")
print("All geometry is unmaterialed; roof and systems are separated into collections.")
