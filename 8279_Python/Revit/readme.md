# Revit Data Extraction with Python

This project explores the use of Python to extract, organize, and analyze data from Autodesk Revit models. The long-term objective is to develop a foundation for automated building code compliance checking by retrieving relevant model properties and comparing them against predefined regulatory requirements.

This exercise represents the initial stage of that workflow: extracting and inspecting data directly from a Revit project. Rather than implementing a complete compliance verification system, the current focus is on understanding how BIM elements expose their properties, parameters, dimensions, and relationships through the Revit API.

## What is Revit

Autodesk Revit is a Building Information Modeling (BIM) application used by architects, engineers, and construction professionals to design, document, and coordinate buildings and infrastructure. Unlike traditional 2D drafting CAD software, Revit uses a data-rich, parametric 3D model in which building components are represented as intelligent objects with associated properties, parameters, and relationships. These objects form a coordinated project database, allowing changes to model elements to be reflected across related views, schedules, sections, and documentation.

At its core, Revit combines geometric modeling with structured building information. This makes it possible to go beyond visual inspection and programmatically retrieve information about building elements using its API and Python-based automation tools.

## Notes about OBC

The Ontario Building Code (OBC) is the legally enforceable set of technical regulations governing building construction, renovation, change of use, and demolition across Ontario. Authorized under the Building Code Act, 1992, it sets standards for public health, fire safety, structural integrity, accessibility, and energy efficiency, and is enforced locally by municipal building officials. The OBC provides the regulatory foundation and motivation for this project.

However, this exercise does not implement a complete OBC compliance verification system. The regulatory provisions are outside the immediate scope of the Python data extraction exercise and are considered a reference for potential future development.

## Notes about IFC

IFC stands for Industry Foundation Classes, an open, vendor-neutral data standard (published as ISO 16739) for sharing Building Information Modeling (BIM) data across different architecture, engineering, and construction (AEC) software. Within the context of this project, IFC represents a potential complementary approach to accessing and analyzing BIM information independently of a specific authoring application. Structured IFC data can be processed using Python libraries such as IfcOpenShell, creating opportunities for automated model inspection and future code-checking applications.

Although IFC is discussed as part of the project's broader technical context, the current exercise focuses on extracting information directly from Revit. IFC parsing, model conversion, and cross-platform compliance verification are not implemented as part of this activity.

============

This exercise is a work in progress. The code contains commented development notes, experimental routines, and historical tests. The revit_obc_compliance component contains earlier testing and exploratory work related to the project's intended compliance-checking direction.

# Main References:

* [Lookup Foundation](https://github.com/lookup-foundation/RevitLookup)
* [pyRevit] (https://github.com/pyrevitlabs/pyRevit)
* [IfcOpenShell Documentation](http://blenderbim.org/docs-python)

# Intelectual Property Disclaimer
All architectural designs, concepts, drawings, plans, elevations, 3D models, renderings, specifications, and related documents contained herein (collectively, the "Instruments of Service") are the original authoral work and exclusive intellectual property of Jose-Claudio O [@arquitetojc](mailto:arquitetojc@gmail.com), protected under the Copyright Act (Canada) and international copyright treaties.

**Restricted Use**: These materials are provided solely for educational studies. No license, ownership, or right to reproduce, modify, distribute, adapt, or construct any portion of these designs is granted or implied without a separate written agreement and full payment of applicable fees. Unauthorized use or execution of these designs is strictly prohibited.

[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/License-CC_BY--NC--ND_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-nd/4.0/)

![](https://github.com/arquitetojc/webDevApp/blob/ae7114f2fd7bd9e9a9d8cd9cb86a9f09003dfea6/8279_Python/Revit/casa_pernambuco.png)
Multi-Family beach house built in Porto de Galinhas / Pernambuco - Brasil.

## Technical Details

- **Language**: Python 3.14.5
- **IDE**: PyCharm 
- **Operating System**: macOS  
- **Base Software**: Autodesk Revit 2027
- **Modules Used**:
  - `pyrevit` – RAD Add-in for Revit

## References

- Autodesk. (n.d.). Autodesk University. https://www.autodesk.com/autodesk-university/

- buildingSMART International. (n.d.). Industry Foundation Classes (IFC). https://www.buildingsmart.org/standards/bsi-standards/industry-foundation-classes/

- Government of Ontario. (n.d.). Ontario’s Building Code. https://www.ontario.ca/page/ontarios-building-code

- IfcOpenShell. (2025). IfcOpenShell (Version 0.9.0) [Source code]. GitHub. https://github.com/IfcOpenShell/IfcOpenShell/tree/v0.9.0

- LearnRevitAPI. (n.d.). Join AI-Lab: Build Revit tools with AI. https://learnrevitapi.com/join-ai-lab/

- Lookup Foundation. (n.d.). RevitLookup: Interactive Revit database exploration tool [Source code]. GitHub. https://github.com/lookup-foundation/RevitLookup

- pyRevit. (n.d.-b). pyRevit documentation [PDF]. Read the Docs. https://pyrevit1.readthedocs.io/_/downloads/en/stable/pdf/

- Revit API Docs. (n.d.). Revit API documentation. https://www.revitapidocs.com/

---

*Developed as part of the 8279 Python Program – Academic Portfolio*