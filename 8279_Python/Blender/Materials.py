
# ============================================================
# 09 - MATERIAL LIBRARY
# ============================================================

import bpy

def create_material(name, color, metallic=0.0,
                    roughness=0.5, transmission=0.0):

    mat = bpy.data.materials.get(name)

    if mat is None:
        mat = bpy.data.materials.new(name=name)

    mat.diffuse_color = color
    mat.use_nodes = True

    bsdf = mat.node_tree.nodes.get("Principled BSDF")

    if bsdf:
        bsdf.inputs["Base Color"].default_value = color
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = roughness

        trans = (bsdf.inputs.get("Transmission Weight")
                 or bsdf.inputs.get("Transmission"))

        if trans:
            trans.default_value = transmission

    return mat


# ------------------------------------------------------------
# 01 - GLASS
# ------------------------------------------------------------

MAT_GLASS = create_material(
    "MAT_Glass",
    (0.58, 0.78, 0.88, 1.0),
    metallic=0.0,
    roughness=0.12,
    transmission=1.0
)


# ------------------------------------------------------------
# 02 - DARK METAL
# ------------------------------------------------------------

MAT_METAL_DARK = create_material(
    "MAT_Metal_Dark",
    (0.075, 0.085, 0.10, 1.0),
    metallic=0.85,
    roughness=0.30
)


# ------------------------------------------------------------
# 03 - LIGHT METAL
# ------------------------------------------------------------

MAT_METAL_LIGHT = create_material(
    "MAT_Metal_Light",
    (0.48, 0.52, 0.56, 1.0),
    metallic=0.80,
    roughness=0.27
)


# ------------------------------------------------------------
# 04 - CONCRETE
# ------------------------------------------------------------

MAT_CONCRETE = create_material(
    "MAT_Concrete",
    (0.38, 0.39, 0.40, 1.0),
    metallic=0.0,
    roughness=0.88
)


# ------------------------------------------------------------
# 05 - WHITE WALL
# ------------------------------------------------------------

MAT_WHITE_WALL = create_material(
    "MAT_White_Wall",
    (0.88, 0.88, 0.84, 1.0),
    metallic=0.0,
    roughness=0.82
)


# ------------------------------------------------------------
# 06 - ROOF INSULATION PANEL
# Parallel lines using Wave Texture + Bump
# ------------------------------------------------------------

MAT_ROOF = create_material(
    "MAT_Roof_Insulation",
    (0.72, 0.73, 0.70, 1.0),
    metallic=0.15,
    roughness=0.72
)

nodes = MAT_ROOF.node_tree.nodes
links = MAT_ROOF.node_tree.links

bsdf = nodes.get("Principled BSDF")

texcoord = nodes.new("ShaderNodeTexCoord")
texcoord.location = (-700, 0)

mapping = nodes.new("ShaderNodeMapping")
mapping.location = (-500, 0)

wave = nodes.new("ShaderNodeTexWave")
wave.location = (-280, 0)
wave.wave_type = 'BANDS'
wave.bands_direction = 'X'
wave.inputs["Scale"].default_value = 18.0
wave.inputs["Distortion"].default_value = 0.0

bump = nodes.new("ShaderNodeBump")
bump.location = (-50, 0)
bump.inputs["Strength"].default_value = 0.22
bump.inputs["Distance"].default_value = 0.025

links.new(texcoord.outputs["Generated"], mapping.inputs["Vector"])
links.new(mapping.outputs["Vector"], wave.inputs["Vector"])
links.new(wave.outputs["Color"], bump.inputs["Height"])
links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])


# ------------------------------------------------------------
# 07 - CARPET
# ------------------------------------------------------------

MAT_CARPET = create_material(
    "MAT_Carpet_Light_Cream",
    (0.78, 0.70, 0.55, 1.0),
    metallic=0.0,
    roughness=0.96
)


# ============================================================
# 10 - MATERIAL COLLECTIONS
# ============================================================

# Original building collection
ROOT = bpy.data.collections.get("EXHIBITION_PAVILION")


def get_material_collection(name):

    col = bpy.data.collections.get(name)

    if col is None:
        col = bpy.data.collections.new(name)
        ROOT.children.link(col)

    return col


MAT_COLLECTIONS = {

    "MATCOL_01_Glass": MAT_GLASS,

    "MATCOL_02_Metal_Dark": MAT_METAL_DARK,

    "MATCOL_03_Metal_Light": MAT_METAL_LIGHT,

    "MATCOL_04_Concrete": MAT_CONCRETE,

    "MATCOL_05_White_Wall": MAT_WHITE_WALL,

    "MATCOL_06_Roof": MAT_ROOF,

    "MATCOL_07_Carpet": MAT_CARPET
}


MATERIAL_COLS = {}

for name in MAT_COLLECTIONS:

    MATERIAL_COLS[name] = get_material_collection(name)


# ============================================================
# 11 - OBJECT ASSIGNMENT
# ============================================================

def link_to_material_collection(obj, collection_name):

    collection = MATERIAL_COLS[collection_name]

    if collection.objects.get(obj.name) is None:
        collection.objects.link(obj)


def assign_collection_material(collection_name):

    collection = MATERIAL_COLS[collection_name]

    material = MAT_COLLECTIONS[collection_name]

    for obj in collection.objects:

        if obj.type == 'MESH':

            obj.data.materials.clear()
            obj.data.materials.append(material)


# Route objects into material-specific collections.

for obj in list(bpy.data.objects):

    name = obj.name

    # GLASS
    if name.startswith("Glazing_Face_") and "_Panel_" in name:

        link_to_material_collection(
            obj, "MATCOL_01_Glass"
        )

    # DARK METAL - glazing frames
    elif "_Mullion_" in name or "_Rail_" in name:

        link_to_material_collection(
            obj, "MATCOL_02_Metal_Dark"
        )

    # LIGHT METAL - structural steel and HVAC
    elif (
        name.startswith("Truss_")
        or name.startswith("Roof_Perimeter_Ring_Beam_")
        or name.startswith("Roof_Purlin_")
        or name.startswith("HVAC_")
        or name == "Roof_Deck"
    ):

        link_to_material_collection(
            obj, "MATCOL_03_Metal_Light"
        )

    # CONCRETE - seating platform and ramps
    elif (
        name.startswith("Central_Decagon_Seating_Base")
        or name.startswith("Seating_Perimeter_Edge_")
        or name.startswith("Auditorium_Ramp_")
    ):

        link_to_material_collection(
            obj, "MATCOL_04_Concrete"
        )

    # WHITE WALL - booth blocks and entrance wall returns
    elif (
        (name.startswith("Booth_") and name.endswith("_Block"))
        or "_Return" in name
        or "_Header" in name
        or "_Jamb_" in name
    ):

        link_to_material_collection(
            obj, "MATCOL_05_White_Wall"
        )

    # ROOF INSULATION
    elif name == "Roof_Underside_Insulation":

        link_to_material_collection(
            obj, "MATCOL_06_Roof"
        )

    # CARPET - exhibition floor and booth floor pads
    elif (
        name == "Main_Dodecagon_Floor"
        or name.endswith("_Raised_Floor")
    ):

        link_to_material_collection(
            obj, "MATCOL_07_Carpet"
        )


# ============================================================
# 12 - APPLY MATERIALS
# ============================================================

for collection_name in MAT_COLLECTIONS:

    assign_collection_material(collection_name)


print("======================================")
print("MATERIAL LIBRARY CREATED")
print("======================================")

for name, material in MAT_COLLECTIONS.items():

    collection = MATERIAL_COLS[name]

    print(
        name,
        "->",
        len(collection.objects),
        "objects assigned"
    )
