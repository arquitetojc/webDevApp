import bpy
import math
import os
from mathutils import Vector

# 1 - Clean it all.
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()

# ============================================================
# PARAMETERS
# ============================================================

# Land (meters)
LAND_LENGTH = 12.0
LAND_WIDTH = 25.0

# Camera
CAMERA_NAME = "Main_Camera"
CAMERA_HEIGHT = 1.5
CAMERA_DISTANCE = 8.0
FOCAL_LENGTH = 35.0
F_STOP = 1.4
APERTURE_BLADES = 9
DOF_ENABLED = True

# DOF test boxes (distance from camera)
BOX_SIZE = 0.6
BOX_HEIGHT = 0.9
BOX_CLOSE_DISTANCE = 5.0
BOX_FOCUS_DISTANCE = 15.0
BOX_FAR_DISTANCE = 35.0

BOXES = {
    "BOX_CLOSE": (BOX_CLOSE_DISTANCE, (1.0, 0.1, 0.1, 1)),
    "BOX_FOCUS": (BOX_FOCUS_DISTANCE, (0.1, 0.8, 0.2, 1)),
    "BOX_FAR":   (BOX_FAR_DISTANCE,   (0.1, 0.3, 1.0, 1)),
}

# HDRI ("//" = relative to the .blend file)
HDRI_PATH = "//furry_clouds_2k.exr"
HDRI_STRENGTH = 1.0
HDRI_ROTATION = 15.0  # degrees around Z

# Render
RENDER_X = 1920
RENDER_Y = 1080
RENDER_PERCENTAGE = 100


# ============================================================
# LAND (origin at the corner, no bpy.ops needed)
# ============================================================

def create_land():
    mesh = bpy.data.meshes.new("Ground_Land")
    mesh.from_pydata(
        [(0, 0, 0), (LAND_LENGTH, 0, 0), (LAND_LENGTH, LAND_WIDTH, 0), (0, LAND_WIDTH, 0)],
        [],
        [(0, 1, 2, 3)],
    )
    plane = bpy.data.objects.new("Ground_Land", mesh)
    bpy.context.collection.objects.link(plane)
    return plane


# ============================================================
# CAMERA
# ============================================================

def create_camera():
    location = Vector((LAND_LENGTH / 2, -CAMERA_DISTANCE, CAMERA_HEIGHT))
    target = Vector((LAND_LENGTH / 2, LAND_WIDTH / 2, CAMERA_HEIGHT))

    data = bpy.data.cameras.new(CAMERA_NAME)
    data.lens = FOCAL_LENGTH
    data.dof.use_dof = DOF_ENABLED
    data.dof.aperture_fstop = F_STOP
    data.dof.aperture_blades = APERTURE_BLADES
    data.dof.focus_distance = BOX_FOCUS_DISTANCE

    camera = bpy.data.objects.new(CAMERA_NAME, data)
    bpy.context.collection.objects.link(camera)
    camera.location = location
    camera.rotation_euler = (target - location).to_track_quat('-Z', 'Y').to_euler()

    bpy.context.scene.camera = camera
    return camera


# ============================================================
# DOF TEST BOXES
# ============================================================

def make_material(name, color):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = color                       # viewport colour
    mat.use_nodes = True                            # needed for the render
    mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = color
    return mat


def create_dof_test_boxes(camera):
    direction = camera.rotation_euler.to_quaternion() @ Vector((0, 0, -1))

    for name, (distance, color) in BOXES.items():
        pos = camera.location + direction * distance
        bpy.ops.mesh.primitive_cube_add(
            size=1,
            location=(pos.x, pos.y, BOX_HEIGHT / 2),
            scale=(BOX_SIZE, BOX_SIZE, BOX_HEIGHT),
        )
        box = bpy.context.object
        box.name = name
        box.data.materials.append(make_material(name + "_Material", color))


# ============================================================
# HDRI WORLD
# ============================================================

def setup_hdri():
    path = bpy.path.abspath(HDRI_PATH)
    if not HDRI_PATH or not os.path.exists(path):
        print(f"HDRI not found ({path}). Using default World illumination.")
        return

    scene = bpy.context.scene
    world = scene.world or bpy.data.worlds.new("HDRI_World")
    scene.world = world
    world.use_nodes = True

    nodes, links = world.node_tree.nodes, world.node_tree.links
    nodes.clear()

    tex_coord = nodes.new('ShaderNodeTexCoord')
    mapping = nodes.new('ShaderNodeMapping')
    env = nodes.new('ShaderNodeTexEnvironment')
    background = nodes.new('ShaderNodeBackground')
    output = nodes.new('ShaderNodeOutputWorld')

    tex_coord.location = (-600, 0)
    mapping.location = (-200, 0)
    env.location = (100, 0)
    background.location = (350, 0)
    output.location = (600, 0)

    mapping.inputs["Rotation"].default_value[2] = math.radians(HDRI_ROTATION)
    background.inputs["Strength"].default_value = HDRI_STRENGTH
    env.image = bpy.data.images.load(path, check_existing=True)

    links.new(tex_coord.outputs["Generated"], mapping.inputs["Vector"])
    links.new(mapping.outputs["Vector"], env.inputs["Vector"])
    links.new(env.outputs["Color"], background.inputs["Color"])
    links.new(background.outputs["Background"], output.inputs["Surface"])


# ============================================================
# RENDER
# ============================================================

def configure_render():
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 128
    scene.cycles.use_denoising = True
    scene.render.resolution_x = RENDER_X
    scene.render.resolution_y = RENDER_Y
    scene.render.resolution_percentage = RENDER_PERCENTAGE
    scene.unit_settings.system = 'METRIC'
    scene.view_settings.view_transform = 'AgX'


# ============================================================
# MAIN
# ============================================================

def main():
    create_land()
    camera = create_camera()
    create_dof_test_boxes(camera)
    setup_hdri()
    configure_render()


main()