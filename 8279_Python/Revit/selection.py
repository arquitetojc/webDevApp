"""
Written by: Jose-Claudio
Date: 30 Nov 2026

CST8279 | Final Assignment

Exploring Python in Revit
"""

from pyrevit import revit, DB

doc = revit.doc

doors = (
    DB.FilteredElementCollector(doc)
    .OfCategory(DB.BuiltInCategory.OST_Doors)
    .WhereElementIsNotElementType()
    .ToElements()
)

selection = revit.get_selection()
selection.set_to(doors)

print("Selected {} doors.".format(len(doors)))