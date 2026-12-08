# Blender Architecture Scene Setup Practical Exercise

Blender is built around Python scripting, making automation and procedural scene generation fundamental to its architecture. Through its Python API, users can programmatically control virtually every aspect of a 3D scene, from object creation and camera configuration to materials, lighting, and rendering settings.

This project demonstrates the practical application of Blender's Python scripting capabilities through an automated architectural scene setup. The script cleans the default scene and generates a ready-to-use foundation, including a configurable land plane, three reference boxes for Depth of Field (DOF) testing, a camera with DOF enabled, and an HDRI-based lighting system with adjustable rotation.

All configuration parameters are declared at the beginning of the script, allowing users to customize dimensions, positioning, camera settings, and lighting without modifying the underlying functions or core logic. This approach demonstrates how Python transforms Blender from a manual 3D modeling environment into a programmable and repeatable architectural visualization workflow.

## Features

- **Scene Cleanup**  
  Removes the default camera, light, and cube.

- **Land Plane**  
  Creates a metric land surface with configurable length and width.

- **Camera with Depth of Field**  
  - Positioned and oriented toward the land  
  - Focal length, f-stop, aperture blades, and focus distance are adjustable  
  - Three reference boxes (Close / Focus / Far) demonstrate the blur effect

- **HDRI Lighting**  
  Loads an external HDRI, applies strength control, and allows rotation around the Z-axis to match the land orientation.

- **Render Settings**  
  Configures Cycles with denoising, resolution, and AgX color management.

## What is Blender

Blender is a powerful, free, and open-source 3D creation platform that provides a comprehensive set of tools for the entire 3D production pipeline. It enables users to design, model, sculpt, texture, animate, simulate, render, and produce highly realistic visual content within a single environment. Its capabilities extend beyond traditional 3D modeling to include cinematic visual effects, architectural visualization, product design, motion graphics, video production, game asset development, virtual reality, and 3D printing. By integrating advanced modeling, rendering, animation, and simulation technologies, Blender offers a versatile production environment for both creative professionals and technical applications.

## Customizable Parameters

| Category       | Parameter              | Description                              |
|----------------|------------------------|------------------------------------------|
| Land           | `LAND_LENGTH` / `LAND_WIDTH` | Size of the ground plane (meters)     |
| Camera         | `CAMERA_HEIGHT`, `CAMERA_DISTANCE`, `FOCAL_LENGTH`, `F_STOP` | Camera position and optical settings |
| DOF Boxes      | `BOX_CLOSE_DISTANCE`, `BOX_FOCUS_DISTANCE`, `BOX_FAR_DISTANCE` | Distances used to visualize depth of field |
| HDRI           | `HDRI_PATH`, `HDRI_STRENGTH`, `HDRI_ROTATION` | Environment map path, intensity, and rotation |
| Render         | `RENDER_X`, `RENDER_Y`, `RENDER_PERCENTAGE` | Output resolution                      |

## Notes

- The HDRI path uses Blender’s relative path syntax (`//`), so place the `.exr` file next to your `.blend` file or update the path accordingly.
- The three colored boxes (red, green, blue) are placed along the camera’s viewing direction to clearly show the DOF effect.

## Technical Details

- **Language**: Python 3.14.5
- **IDE**: PyCharm 
- **Operating System**: macOS  
- **Base Software**: Blender 5.2
- **Modules Used**:
  - `bpy` – Blender Python API
  - `mathutils` – Mathematical utilities for 3D operations
  - `math, os` – Python standard library

## References

CodeRivers. (2026, October 25). Python scripting in Blender: Unleashing the power of automation. https://coderivers.org/blog/python-scripting-in-blender/

Lupiani, I. (2025). Blender scripting with Python: Automate tasks, write helper tools, and procedurally generate models in Blender 4. Apress. https://doi.org/10.1007/979-8-8688-1127-2

PacktPublishing. (n.d.). Python scripting in Blender [Source code]. GitHub. https://github.com/PacktPublishing/Python-Scripting-in-Blender

van Gumster, J. (2024). Blender all-in-one for Dummies. Wiley. https://www.dummies.com/book/technology/software/animation-software/blender/blender-all-in-one-for-dummies-301804/

---

*Developed as part of the 8279 Python Program – Academic Portfolio*