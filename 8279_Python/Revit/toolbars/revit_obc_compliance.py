# from pyrevit import revit, DB

# # Get the active Revit document
# doc = revit.doc

# # Find all door instances
# doors = DB.FilteredElementCollector(doc) \
#     .OfCategory(DB.BuiltInCategory.OST_Doors) \
#     .WhereElementIsNotElementType() \
#     .ToElements()

# # Display results
# print("Active document: {}".format(doc.Title))
# print("Door instances found: {}".format(len(doors)))



# from pyrevit import revit, DB

# doc = revit.doc

# # Collect door instances
# doors = DB.FilteredElementCollector(doc) \
#     .OfCategory(DB.BuiltInCategory.OST_Doors) \
#     .WhereElementIsNotElementType() \
#     .ToElements()

# if len(doors) == 0:
#     print("No doors found.")

# else:
#     door = doors[0]
#     symbol = door.Symbol

#     # Element ID - Revit 2027
#     element_id = door.Id.Value

#     # Family name
#     family_param = symbol.get_Parameter(
#         DB.BuiltInParameter.ALL_MODEL_FAMILY_NAME
#     )

#     # Type name
#     type_param = symbol.get_Parameter(
#         DB.BuiltInParameter.ALL_MODEL_TYPE_NAME
#     )

#     family_name = family_param.AsString() if family_param else "Unknown"
#     type_name = type_param.AsString() if type_param else "Unknown"

#     # Width
#     width_param = symbol.get_Parameter(
#         DB.BuiltInParameter.DOOR_WIDTH
#     )

#     print("----- DOOR INSPECTION -----")
#     print("Element ID: {}".format(element_id))
#     print("Family: {}".format(family_name))
#     print("Type: {}".format(type_name))

#     if width_param and width_param.HasValue:

#         width_mm = DB.UnitUtils.ConvertFromInternalUnits(
#             width_param.AsDouble(),
#             DB.UnitTypeId.Millimeters
#         )

#         print("Width: {:.2f} mm".format(width_mm))

#     else:
#         print("Width parameter not found.")

#     print("---------------------------")



from pyrevit import revit, DB

doc = revit.doc

# RULE CONFIGURATION
MIN_DOOR_WIDTH = 900.0

# Collect door instances
doors = DB.FilteredElementCollector(doc) \
    .OfCategory(DB.BuiltInCategory.OST_Doors) \
    .WhereElementIsNotElementType() \
    .ToElements()

if len(doors) == 0:
    print("No doors found.")

else:
    door = doors[0]
    symbol = door.Symbol

    # Element ID
    element_id = door.Id.Value

    # Family name
    family_param = symbol.get_Parameter(
        DB.BuiltInParameter.ALL_MODEL_FAMILY_NAME
    )

    # Type name
    type_param = symbol.get_Parameter(
        DB.BuiltInParameter.ALL_MODEL_TYPE_NAME
    )

    family_name = family_param.AsString() if family_param else "Unknown"
    type_name = type_param.AsString() if type_param else "Unknown"

    # Width
    width_param = symbol.get_Parameter(
        DB.BuiltInParameter.DOOR_WIDTH
    )

    print("----- DOOR COMPLIANCE CHECK -----")

    if width_param and width_param.HasValue:

        width_mm = DB.UnitUtils.ConvertFromInternalUnits(
            width_param.AsDouble(),
            DB.UnitTypeId.Millimeters
        )

        difference = width_mm - MIN_DOOR_WIDTH

        # Compliance rule
        if width_mm >= MIN_DOOR_WIDTH:
            status = "PASS"
        else:
            status = "FAIL"

        print("Element ID: {}".format(element_id))
        print("Family: {}".format(family_name))
        print("Type: {}".format(type_name))
        print("Actual Width: {:.2f} mm".format(width_mm))
        print("Required Width: {:.2f} mm".format(MIN_DOOR_WIDTH))
        print("Difference: {:.2f} mm".format(difference))
        print("STATUS: {}".format(status))

    else:
        print("ERROR: Width parameter not found.")

    print("---------------------------------")
