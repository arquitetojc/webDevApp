# Blender Architecture Scene Setup

Python script for Blender that cleans the default scene and creates a ready-to-use architectural foundation. It generates a land plane, three reference boxes for Depth of Field testing, a camera with DOF enabled, and an HDRI lighting system with adjustable rotation.

All parameters are declared at the top of the script, making the setup fully customizable without touching the core logic.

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

## Technical Details

- **Language**: Python 3 (Blender Python API – `bpy`)
- **Editor**: Visual Studio Code  
- **Operating System**: macOS  
- **Blender Modules Used**:
  - `bpy` – core Blender operations
  - `mathutils.Vector` – camera positioning and orientation
  - `math` – rotation conversion
  - `os` – HDRI path validation

## How to Use

1. Open Blender.
2. Switch to the Scripting workspace.
3. Open or paste the script.
4. Adjust the parameters at the top of the file as needed (land size, camera settings, HDRI path, etc.).
5. Run the script (`Alt + P` or the Run Script button).

The scene will be cleaned and rebuilt with the new architecture setup.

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
- The script is designed to be educational and modular — ideal for learning scene setup automation in Blender.

## References

--to be updated before final submission--
- **CodeRivers. (n.d.) Python Scripting in Blender: Unleashing the Power of Automation. https://coderivers.org/blog/python-scripting-in-blender/

## Dependencies

| Name                      | Description                                                           | License             | Service |
| ------------------------- | --------------------------------------------------------------------- | ------------------- | ------- |
| [bonsai](https://docs.ifcopenshell.org/bonsai.html)                    | Add-on to Blender providing a graphical native IFC authoring platform | GPL-3.0-or-later    | [![Official](https://img.shields.io/badge/BonsaiBIM.org-Download-70ba35)](https://bonsaibim.org/studio.html) [![GitHub Unstable](https://img.shields.io/github/v/release/ifcopenshell/ifcopenshell?filter=bonsai-*&label=GitHub-Unstable&color=f6f8fa)](https://github.com/IfcOpenShell/IfcOpenShell/releases?q=bonsai&expanded=true) |
| [ifcopenshell-python](https://docs.ifcopenshell.org/ifcopenshell-python.html)       | Python library for IFC manipulation                                   | LGPL-3.0-or-later\* | [![Official](https://img.shields.io/badge/IfcOpenShell.org-Download-70ba35)](https://docs.ifcopenshell.org/ifcopenshell-python/installation.html) [![GitHub](https://img.shields.io/github/v/release/ifcopenshell/ifcopenshell?filter=ifcopenshell-python-*&label=GitHub&color=f6f8fa)](https://github.com/IfcOpenShell/IfcOpenShell/releases?q=ifcopenshell-python&expanded=true) [![PyPI](https://img.shields.io/pypi/v/ifcopenshell?label=PyPI&color=006dad)](https://pypi.org/project/ifcopenshell/) [![Anaconda](https://img.shields.io/conda/vn/conda-forge/ifcopenshell?label=Anaconda&color=43b02a)](https://anaconda.org/conda-forge/ifcopenshell) [![Anaconda](https://img.shields.io/conda/vn/ifcopenshell/ifcopenshell?label=Anaconda-Unstable&color=43b02a)](https://anaconda.org/ifcopenshell/ifcopenshell) [![Docker](https://img.shields.io/docker/pulls/aecgeeks/ifcopenshell?label=Docker&color=1D63ED)](https://hub.docker.com/r/aecgeeks/ifcopenshell) [![AUR](https://img.shields.io/aur/version/ifcopenshell?label=AUR&color=1793d1)](https://aur.archlinux.org/packages/ifcopenshell) [![AUR Unstable](https://img.shields.io/aur/version/ifcopenshell-git?label=AUR-Unstable&color=1793d1)](https://aur.archlinux.org/packages/ifcopenshell-git) [![Pyodide WASM Wheels tag](https://img.shields.io/github/v/tag/ifcopenshell/wasm-wheels?sort=semver&label=pyodide-wasm-wheels)](https://github.com/IfcOpenShell/wasm-wheels) |

---

*Developed with VS Code on macOS*