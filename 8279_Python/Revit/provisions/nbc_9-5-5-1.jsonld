package nbc.v9_5_5_1

import rego.v1

# METADATA
# title: Doorway sizes in dwelling units
# custom:
#   provision_id: nbc:9.5.5.1
#   edition: NBC 2020
#   rule_version: 1.0.0
#   depends_on: []
#   data_requirements:
#     - element_type: Doorway
#       properties: [buildingType, doorwayLocation, doorwayClearWidth, doorwayClearHeight]

table := data.nbc.tables.nbc_9_5_5_1

confidence_floor := 0.70

# --- fact helpers -----------------------------------------------------------
has(elem, prop) if { some f in input.facts; f.element == elem; f.property == prop }

val(elem, prop) := f.value if { some f in input.facts; f.element == elem; f.property == prop }

conf(elem, prop) := f.confidence if { some f in input.facts; f.element == elem; f.property == prop }

# --- determine applicable minimum width -------------------------------------
location_key(elem) := "large-furniture" if {
    has(elem, "doorwayLocation")
    val(elem, "doorwayLocation") in {"UtilityRoom", "Kitchen", "LaundryRoom", "FurnaceRoom"}
}

location_key(elem) := "bedroom" if {
    has(elem, "doorwayLocation")
    val(elem, "doorwayLocation") == "Bedroom"
}

location_key(elem) := "other" if {
    has(elem, "doorwayLocation")
    loc := val(elem, "doorwayLocation")
    not loc in {"UtilityRoom", "Kitchen", "LaundryRoom", "FurnaceRoom", "Bedroom"}
}

location_key(elem) := "other" if {
    not has(elem, "doorwayLocation")
}

building_key(elem) := val(elem, "buildingType") if {
    has(elem, "buildingType")
    val(elem, "buildingType") in {"DwellingUnit", "HouseWithSecondarySuite", "SecondarySuite"}
}

building_key(elem) := "DwellingUnit" if { not has(elem, "buildingType") }

table_cell(elem) := cell if {
    some cell in table.cells
    cell.doorwayLocation == location_key(elem)
    cell.buildingType == building_key(elem)
}

required_width(elem) := table_cell(elem).requiredWidth
required_height(elem) := table_cell(elem).requiredHeight

# --- one result per applicable doorway --------------------------------------
results contains r if {
    some f in input.facts
    f.property == "doorwayLocation"
    r := evaluate(f.element)
}

results contains r if {
    some f in input.facts
    f.property in {"doorwayClearWidth", "doorwayClearHeight"}
    r := evaluate(f.element)
}

# Required facts absent -> Information Not Available
evaluate(elem) := r if {
    missing := {"doorwayClearWidth", "doorwayClearHeight"} - {f.property | some f in input.facts; f.element == elem}
    count(missing) > 0
    r := verdict(elem, "InformationNotAvailable", {"missing": missing})
}

# Present but low confidence -> Uncertain (route to a human)
evaluate(elem) := r if {
    has(elem, "doorwayClearWidth")
    has(elem, "doorwayClearHeight")
    conf(elem, "doorwayClearWidth") < confidence_floor
    r := verdict(elem, "Uncertain",
                 {
                     "actual_width_mm": val(elem, "doorwayClearWidth"),
                     "actual_height_mm": val(elem, "doorwayClearHeight"),
                     "confidence": {"width": conf(elem, "doorwayClearWidth"), "height": conf(elem, "doorwayClearHeight")}
                 })
}

evaluate(elem) := r if {
    has(elem, "doorwayClearWidth")
    has(elem, "doorwayClearHeight")
    conf(elem, "doorwayClearHeight") < confidence_floor
    r := verdict(elem, "Uncertain",
                 {
                     "actual_width_mm": val(elem, "doorwayClearWidth"),
                     "actual_height_mm": val(elem, "doorwayClearHeight"),
                     "confidence": {"width": conf(elem, "doorwayClearWidth"), "height": conf(elem, "doorwayClearHeight")}
                 })
}

# Present and trusted -> Meets / Does Not Meet
evaluate(elem) := r if {
    has(elem, "doorwayClearWidth")
    has(elem, "doorwayClearHeight")
    conf(elem, "doorwayClearWidth") >= confidence_floor
    conf(elem, "doorwayClearHeight") >= confidence_floor
    required_w := required_width(elem)
    required_h := required_height(elem)
    width_result := decide_width(val(elem, "doorwayClearWidth"), required_w)
    height_result := decide_height(val(elem, "doorwayClearHeight"), required_h)
    overall := decide_overall(width_result, height_result)
    r := verdict(elem, overall,
                 {
                     "required_width_mm": required_w,
                     "actual_width_mm": val(elem, "doorwayClearWidth"),
                     "width_result": width_result,
                     "required_height_mm": required_h,
                     "actual_height_mm": val(elem, "doorwayClearHeight"),
                     "height_result": height_result,
                     "table_cell": table_cell(elem),
                     "table_effective_date": table.effectiveDate
                 })
}

decide_width(w, req) := "Meets"       if w >= req
decide_width(w, req) := "DoesNotMeet" if w <  req

decide_height(h, req) := "Meets"       if h >= req
decide_height(h, req) := "DoesNotMeet" if h <  req

decide_overall(w, h) := "Meets" if {
    w == "Meets"
    h == "Meets"
} else := "DoesNotMeet"

verdict(elem, v, computed) := {
    "element": elem,
    "provision": "nbc:9.5.5.1",
    "rule_version": "1.0.0",
    "verdict": v,
    "computed": computed,
}