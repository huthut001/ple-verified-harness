#!/usr/bin/env python3
"""
Coordinated IFC4 BIM Model Authoring Script (dc_model hall_seed005_d100)
Routes three overhead/under-floor MEP services clash-free across the data hall.
"""

import sys, os, json, math
import numpy as np
import ifcopenshell
import ifcopenshell.api
import ifcopenshell.validate
import ifcopenshell.util.placement as placement

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "output/model.ifc"
os.makedirs(os.path.dirname(os.path.abspath(OUT_PATH)), exist_ok=True)

# ---------------------------------------------------------------------------
# 1. IFC4 Project Initialization & Spatial Hierarchy
# ---------------------------------------------------------------------------
f = ifcopenshell.api.run("project.create_file", version="IFC4")
project = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcProject", name="DC_Model_Hall_Seed005")
ifcopenshell.api.run("unit.assign_unit", f, length={"is_metric": True, "raw": "MILLIMETERS"})

site = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSite", name="DataCenterSite")
building = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuilding", name="DataCenterBuilding")
storey = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingStorey", name="DataHallStorey")

ifcopenshell.api.run("aggregate.assign_object", f, relating_object=project, products=[site])
ifcopenshell.api.run("aggregate.assign_object", f, relating_object=site, products=[building])
ifcopenshell.api.run("aggregate.assign_object", f, relating_object=building, products=[storey])

context = ifcopenshell.api.run("context.add_context", f, context_type="Model")
body_ctx = ifcopenshell.api.run(
    "context.add_context", f,
    context_type="Model",
    context_identifier="Body",
    target_view="MODEL_VIEW",
    parent=context
)

# ---------------------------------------------------------------------------
# Helper Geometry Functions (2D Profiles & Placements)
# ---------------------------------------------------------------------------
def set_placement(product, x_mm, y_mm, z_mm, rot_z_deg=0.0):
    mat = np.eye(4)
    if rot_z_deg != 0.0:
        rad = math.radians(rot_z_deg)
        c, s = math.cos(rad), math.sin(rad)
        mat[0, 0] = c
        mat[0, 1] = -s
        mat[1, 0] = s
        mat[1, 1] = c
    mat[0, 3] = x_mm / 1000.0
    mat[1, 3] = y_mm / 1000.0
    mat[2, 3] = z_mm / 1000.0
    ifcopenshell.api.run("geometry.edit_object_placement", f, product=product, matrix=mat)

def create_box_shape(dx, dy, dz, z_offset=0.0):
    rect = f.create_entity("IfcRectangleProfileDef",
        ProfileType="AREA",
        XDim=float(dx),
        YDim=float(dy)
    )
    pos = f.create_entity("IfcAxis2Placement3D",
        Location=f.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0, float(z_offset))),
        Axis=f.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0)),
        RefDirection=f.create_entity("IfcDirection", DirectionRatios=(1.0, 0.0, 0.0))
    )
    solid = f.create_entity("IfcExtrudedAreaSolid",
        SweptArea=rect,
        Position=pos,
        ExtrudedDirection=f.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0)),
        Depth=float(dz)
    )
    rep = f.create_entity("IfcShapeRepresentation",
        ContextOfItems=body_ctx,
        RepresentationIdentifier="Body",
        RepresentationType="SweptSolid",
        Items=[solid]
    )
    return f.create_entity("IfcProductDefinitionShape", Representations=[rep])

def create_cylinder_shape(radius, depth, axis="Z", z_offset=0.0):
    circ = f.create_entity("IfcCircleProfileDef", ProfileType="AREA", Radius=float(radius))
    if axis == "X":
        pos_axis = (1.0, 0.0, 0.0)
        pos_ref = (0.0, 0.0, 1.0)
    elif axis == "Y":
        pos_axis = (0.0, 1.0, 0.0)
        pos_ref = (1.0, 0.0, 0.0)
    else:
        pos_axis = (0.0, 0.0, 1.0)
        pos_ref = (1.0, 0.0, 0.0)

    pos = f.create_entity("IfcAxis2Placement3D",
        Location=f.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0, float(z_offset))),
        Axis=f.create_entity("IfcDirection", DirectionRatios=pos_axis),
        RefDirection=f.create_entity("IfcDirection", DirectionRatios=pos_ref)
    )
    solid = f.create_entity("IfcExtrudedAreaSolid",
        SweptArea=circ,
        Position=pos,
        ExtrudedDirection=f.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0)),
        Depth=float(depth)
    )
    rep = f.create_entity("IfcShapeRepresentation",
        ContextOfItems=body_ctx,
        RepresentationIdentifier="Body",
        RepresentationType="SweptSolid",
        Items=[solid]
    )
    return f.create_entity("IfcProductDefinitionShape", Representations=[rep])

# ---------------------------------------------------------------------------
# 2. Access Floor Slab (L-shaped, Z in [-35, 0])
# ---------------------------------------------------------------------------
floor_pts = [
    f.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0)),
    f.create_entity("IfcCartesianPoint", Coordinates=(27000.0, 0.0)),
    f.create_entity("IfcCartesianPoint", Coordinates=(27000.0, 15600.0)),
    f.create_entity("IfcCartesianPoint", Coordinates=(18600.0, 15600.0)),
    f.create_entity("IfcCartesianPoint", Coordinates=(18600.0, 24000.0)),
    f.create_entity("IfcCartesianPoint", Coordinates=(0.0, 24000.0)),
    f.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0))
]
floor_poly = f.create_entity("IfcPolyline", Points=floor_pts)
floor_prof = f.create_entity("IfcArbitraryClosedProfileDef", ProfileType="AREA", OuterCurve=floor_poly)
floor_pos = f.create_entity("IfcAxis2Placement3D",
    Location=f.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0, -35.0)),
    Axis=f.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0)),
    RefDirection=f.create_entity("IfcDirection", DirectionRatios=(1.0, 0.0, 0.0))
)
floor_solid = f.create_entity("IfcExtrudedAreaSolid",
    SweptArea=floor_prof,
    Position=floor_pos,
    ExtrudedDirection=f.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0)),
    Depth=35.0
)
floor_rep = f.create_entity("IfcShapeRepresentation", ContextOfItems=body_ctx, RepresentationIdentifier="Body", RepresentationType="SweptSolid", Items=[floor_solid])
floor_shape = f.create_entity("IfcProductDefinitionShape", Representations=[floor_rep])

access_floor = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSlab", name="AccessFloor", predefined_type="FLOOR")
access_floor.Representation = floor_shape
set_placement(access_floor, 0.0, 0.0, 0.0)
ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[access_floor])

# ---------------------------------------------------------------------------
# 3. Structural Columns (8 columns, 500x500 mm, Z in [0, 3050])
# ---------------------------------------------------------------------------
col_coords = [
    (7050.0, 7050.0, "COL-A1"),
    (14250.0, 7050.0, "COL-B1"),
    (21450.0, 7050.0, "COL-C1"),
    (7050.0, 14250.0, "COL-A2"),
    (14250.0, 14250.0, "COL-B2"),
    (21450.0, 14250.0, "COL-C2"),
    (7050.0, 21450.0, "COL-A3"),
    (14250.0, 21450.0, "COL-B3"),
]
col_shape = create_box_shape(500.0, 500.0, 3050.0, z_offset=0.0)
for cx, cy, tag in col_coords:
    col = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcColumn", name=tag)
    col.Tag = tag
    col.Representation = col_shape
    set_placement(col, cx, cy, 0.0)
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[col])

# ---------------------------------------------------------------------------
# 4. Racks & In-Row Cooling Units
# ---------------------------------------------------------------------------
rack_shapes = {
    "C1": create_box_shape(600.0, 1200.0, 2000.0, z_offset=0.0),
    "C2": create_box_shape(600.0, 1070.0, 2000.0, z_offset=0.0),
    "N1": create_box_shape(800.0, 1200.0, 2000.0, z_offset=0.0),
    "N2": create_box_shape(800.0, 1070.0, 2000.0, z_offset=0.0),
    "CU_AC": create_box_shape(600.0, 1200.0, 2000.0, z_offset=0.0),
    "CU_BD": create_box_shape(600.0, 1070.0, 2000.0, z_offset=0.0),
}

row_data = {
    "A": {
        "y": 3000.0,
        "facing": "SOUTH",
        "rot": 0.0,
        "depth": 1200.0,
        "west": [("C1", 600)]*4 + [("CU", 600)] + [("C1", 600)]*4 + [("N1", 800)] + [("C1", 600)]*4 + [("CU", 600)],
        "east": [("C1", 600)]*7 + [("SP", 600)] + [("CU", 600)] + [("C1", 600)]*6,
    },
    "B": {
        "y": 5935.0,
        "facing": "NORTH",
        "rot": 180.0,
        "depth": 1070.0,
        "west": [("C2", 600)]*4 + [("CU", 600)] + [("C2", 600)]*3 + [("OMIT", 1200)] + [("C2", 600)]*2 + [("N2", 800)]*2 + [("CU", 600)],
        "east": [("C2", 600)]*2 + [("OMIT", 1200)] + [("C2", 600)]*3 + [("CU", 600)] + [("SP", 600)] + [("C2", 600)]*5 + [("OMIT", 1200)],
    },
    "C": {
        "y": 8400.0,
        "facing": "SOUTH",
        "rot": 0.0,
        "depth": 1200.0,
        "west": [("C1", 600)]*4 + [("CU", 600)] + [("C1", 600)]*3 + [("OMIT", 1200)] + [("C1", 600)]*2 + [("CU", 600)] + [("C1", 600)]*2,
        "east": [("N1", 800)] + [("OMIT", 1200)] + [("C1", 600)]*4 + [("SP", 600)] + [("CU", 600)] + [("C1", 600)]*4 + [("OMIT", 1200)],
    },
    "D": {
        "y": 11335.0,
        "facing": "NORTH",
        "rot": 180.0,
        "depth": 1070.0,
        "west": [("C2", 600)]*5 + [("CU", 600)] + [("C2", 600)]*3 + [("N2", 800)]*2 + [("C2", 600)]*3 + [("CU", 600)],
        "east": [("C2", 600)]*8 + [("SP", 600)] + [("CU", 600)] + [("C2", 600)]*6,
    }
}

rack_count_total = 0
crah_in_row_count = 0

for rname, rinfo in row_data.items():
    ry = rinfo["y"]
    rot = rinfo["rot"]
    facing = rinfo["facing"]
    rdepth = rinfo["depth"]
    cu_shape_key = "CU_AC" if rdepth == 1200.0 else "CU_BD"

    rack_idx = 1
    crah_idx = 1

    # West Block starts at X = 1800
    cur_x = 1800.0
    for typ, width in rinfo["west"]:
        if typ == "OMIT" or typ == "SP":
            cur_x += width
            continue
        cx = cur_x + width / 2.0
        cur_x += width
        if typ == "CU":
            tag = f"CRAH-{rname}{crah_idx}"
            crah_idx += 1
            crah_in_row_count += 1
            cu = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcUnitaryEquipment", name=tag)
            cu.Tag = tag
            cu.ObjectType = "InRowCoolingUnit"
            cu.Representation = rack_shapes[cu_shape_key]
            set_placement(cu, cx, ry, 0.0, rot)
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[cu])

            pset = ifcopenshell.api.run("pset.add_pset", f, product=cu, name="Pset_DCM_CRAH")
            ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties={
                "Tag": tag,
                "Type": "In-Row",
                "Row": rname,
                "Capacity": "60 kW"
            })
        else:
            tag = f"{rname}{rack_idx:02d}"
            rack_idx += 1
            rack_count_total += 1
            rack = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcFurniture", name=f"Rack_{tag}", predefined_type="USERDEFINED")
            rack.ObjectType = "Rack"
            rack.Tag = tag
            rack.Representation = rack_shapes[typ]
            set_placement(rack, cx, ry, 0.0, rot)
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[rack])

            pset = ifcopenshell.api.run("pset.add_pset", f, product=rack, name="Pset_DCM_Cabinet")
            ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties={
                "Tag": tag,
                "Type": typ,
                "Facing": facing,
                "Row": rname,
                "Width": float(width),
                "Depth": float(rdepth),
                "Height": 2000.0
            })
            pset_r = ifcopenshell.api.run("pset.add_pset", f, product=rack, name="Pset_DCM_Rack")
            ifcopenshell.api.run("pset.edit_pset", f, pset=pset_r, properties={
                "Tag": tag,
                "Type": typ,
                "Facing": facing,
                "Row": rname
            })

    # East Block starts at X = 12600
    cur_x = 12600.0
    for typ, width in rinfo["east"]:
        if typ == "OMIT" or typ == "SP":
            cur_x += width
            continue
        cx = cur_x + width / 2.0
        cur_x += width
        if typ == "CU":
            tag = f"CRAH-{rname}{crah_idx}"
            crah_idx += 1
            crah_in_row_count += 1
            cu = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcUnitaryEquipment", name=tag)
            cu.Tag = tag
            cu.ObjectType = "InRowCoolingUnit"
            cu.Representation = rack_shapes[cu_shape_key]
            set_placement(cu, cx, ry, 0.0, rot)
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[cu])

            pset = ifcopenshell.api.run("pset.add_pset", f, product=cu, name="Pset_DCM_CRAH")
            ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties={
                "Tag": tag,
                "Type": "In-Row",
                "Row": rname,
                "Capacity": "60 kW"
            })
        else:
            tag = f"{rname}{rack_idx:02d}"
            rack_idx += 1
            rack_count_total += 1
            rack = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcFurniture", name=f"Rack_{tag}", predefined_type="USERDEFINED")
            rack.ObjectType = "Rack"
            rack.Tag = tag
            rack.Representation = rack_shapes[typ]
            set_placement(rack, cx, ry, 0.0, rot)
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[rack])

            pset = ifcopenshell.api.run("pset.add_pset", f, product=rack, name="Pset_DCM_Cabinet")
            ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties={
                "Tag": tag,
                "Type": typ,
                "Facing": facing,
                "Row": rname,
                "Width": float(width),
                "Depth": float(rdepth),
                "Height": 2000.0
            })
            pset_r = ifcopenshell.api.run("pset.add_pset", f, product=rack, name="Pset_DCM_Rack")
            ifcopenshell.api.run("pset.edit_pset", f, pset=pset_r, properties={
                "Tag": tag,
                "Type": typ,
                "Facing": facing,
                "Row": rname
            })

print(f"Authored {rack_count_total} racks and {crah_in_row_count} in-row CRAHs.")

# ---------------------------------------------------------------------------
# 5. Perimeter CRAHs (4 units, 1200x900x2000 mm, South wall)
# ---------------------------------------------------------------------------
peri_crahs = [
    ("CRAH-01", 1200.0, 450.0),
    ("CRAH-02", 9600.0, 450.0),
    ("CRAH-03", 17400.0, 450.0),
    ("CRAH-04", 25800.0, 450.0)
]
peri_shape = create_box_shape(1200.0, 900.0, 2000.0, z_offset=0.0)
for tag, cx, cy in peri_crahs:
    crah = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcUnitaryEquipment", name=tag)
    crah.Tag = tag
    crah.ObjectType = "PerimeterCRAH"
    crah.Representation = peri_shape
    set_placement(crah, cx, cy, 0.0, 180.0) # North facing
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[crah])

    pset = ifcopenshell.api.run("pset.add_pset", f, product=crah, name="Pset_DCM_CRAH")
    ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties={
        "Tag": tag,
        "Type": "Perimeter",
        "Capacity": "120 kW"
    })

# ---------------------------------------------------------------------------
# 6. PDUs (4 units, 762x813x1959 mm)
# ---------------------------------------------------------------------------
pdu_data = [
    ("PDU-01", 23400.0 + 762.0/2.0, 2400.0 + 813.0/2.0, 0.0, "SOUTH"),
    ("PDU-02", 22800.0 + 762.0/2.0, 5657.0 + 813.0/2.0, 180.0, "NORTH"),
    ("PDU-03", 22200.0 + 762.0/2.0, 7800.0 + 813.0/2.0, 0.0, "SOUTH"),
    ("PDU-04", 24000.0 + 762.0/2.0, 11057.0 + 813.0/2.0, 180.0, "NORTH"),
]
pdu_shape = create_box_shape(762.0, 813.0, 1959.0, z_offset=0.0)
for tag, cx, cy, rot, facing in pdu_data:
    pdu = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcElectricDistributionBoard", name=tag)
    pdu.Tag = tag
    pdu.Representation = pdu_shape
    set_placement(pdu, cx, cy, 0.0, rot)
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[pdu])

    pset = ifcopenshell.api.run("pset.add_pset", f, product=pdu, name="Pset_DCM_PDU")
    ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties={
        "Tag": tag,
        "Rating": "225 kVA",
        "InputVoltage": "480V",
        "OutputVoltage": "208/120V",
        "DedicatedSpaceHeight": 1800.0
    })

# ---------------------------------------------------------------------------
# 7. Containment CAC-BC (Rows B and C)
# ---------------------------------------------------------------------------
roof_panels = [
    (1800.0, 6600.0),
    (7800.0, 10800.0),
    (12600.0, 13400.0),
    (14600.0, 20600.0)
]
aisle_cy = 7135.0
roof_w = 1530.0
roof_thk = 55.5
roof_z_bot = 2000.0

for i, (x1, x2) in enumerate(roof_panels):
    length = x2 - x1
    cx = (x1 + x2) / 2.0
    panel_shape = create_box_shape(length, roof_w, roof_thk, z_offset=0.0)
    panel = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcCovering", name=f"CAC-BC_Roof_{i+1}", predefined_type="CEILING")
    panel.Representation = panel_shape
    set_placement(panel, cx, aisle_cy, roof_z_bot)
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[panel])

end_doors = [
    (1740.0, 1800.0),
    (10800.0, 10860.0),
    (12540.0, 12600.0),
    (20600.0, 20660.0)
]
door_w = 1330.0
door_h = 2055.5
door_shape = create_box_shape(60.0, door_w, door_h, z_offset=0.0)
for i, (x1, x2) in enumerate(end_doors):
    cx = (x1 + x2) / 2.0
    door = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcDoor", name=f"CAC-BC_Door_{i+1}")
    door.Representation = door_shape
    set_placement(door, cx, aisle_cy, 0.0)
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[door])

# ---------------------------------------------------------------------------
# 8. Sprinklers (104 total heads: 94 ceiling + 10 in-aisle) - Baked Python Literal
# ---------------------------------------------------------------------------
SPRINKLERS_DATA = [
    {"type": "CEILING", "x": 1273.9, "y": 23752.8, "z": 3024.6},
    {"type": "CEILING", "x": 3751.5, "y": 23752.8, "z": 3024.6},
    {"type": "CEILING", "x": 6264.3, "y": 23737.2, "z": 3024.6},
    {"type": "CEILING", "x": 8752.2, "y": 23750.9, "z": 3024.6},
    {"type": "CEILING", "x": 11253.0, "y": 23745.3, "z": 3024.6},
    {"type": "CEILING", "x": 13749.6, "y": 23743.0, "z": 3024.6},
    {"type": "CEILING", "x": 16248.8, "y": 23748.1, "z": 3024.6},
    {"type": "CEILING", "x": 1283.4, "y": 21252.7, "z": 3024.6},
    {"type": "CEILING", "x": 3753.5, "y": 21256.7, "z": 3024.6},
    {"type": "CEILING", "x": 6253.2, "y": 21247.3, "z": 3024.6},
    {"type": "CEILING", "x": 8746.4, "y": 21252.7, "z": 3024.6},
    {"type": "CEILING", "x": 11252.3, "y": 21245.5, "z": 3024.6},
    {"type": "CEILING", "x": 13749.3, "y": 21245.1, "z": 3024.6},
    {"type": "CEILING", "x": 16252.2, "y": 21254.4, "z": 3024.6},
    {"type": "CEILING", "x": 1284.1, "y": 18751.8, "z": 3024.6},
    {"type": "CEILING", "x": 3749.5, "y": 18749.3, "z": 3024.6},
    {"type": "CEILING", "x": 6252.5, "y": 18750.2, "z": 3024.6},
    {"type": "CEILING", "x": 8747.7, "y": 18751.7, "z": 3024.6},
    {"type": "CEILING", "x": 11252.0, "y": 18747.9, "z": 3024.6},
    {"type": "CEILING", "x": 13752.6, "y": 18744.9, "z": 3024.6},
    {"type": "CEILING", "x": 16252.2, "y": 18752.8, "z": 3024.6},
    {"type": "CEILING", "x": 1251.4, "y": 16253.0, "z": 3024.6},
    {"type": "CEILING", "x": 3750.4, "y": 16253.0, "z": 3024.6},
    {"type": "CEILING", "x": 6245.3, "y": 16253.0, "z": 3024.6},
    {"type": "CEILING", "x": 8752.7, "y": 16253.0, "z": 3024.6},
    {"type": "CEILING", "x": 11254.4, "y": 16253.0, "z": 3024.6},
    {"type": "CEILING", "x": 13754.7, "y": 16253.0, "z": 3024.6},
    {"type": "CEILING", "x": 16248.8, "y": 16253.0, "z": 3024.6},
    {"type": "CEILING", "x": 1282.8, "y": 13754.7, "z": 3024.6},
    {"type": "CEILING", "x": 3751.2, "y": 13750.3, "z": 3024.6},
    {"type": "CEILING", "x": 6248.6, "y": 13750.8, "z": 3024.6},
    {"type": "CEILING", "x": 8752.4, "y": 13754.7, "z": 3024.6},
    {"type": "CEILING", "x": 11252.7, "y": 13754.7, "z": 3024.6},
    {"type": "CEILING", "x": 13752.5, "y": 13754.7, "z": 3024.6},
    {"type": "CEILING", "x": 16254.6, "y": 13754.7, "z": 3024.6},
    {"type": "CEILING", "x": 18749.1, "y": 13754.7, "z": 3024.6},
    {"type": "CEILING", "x": 21251.6, "y": 13754.7, "z": 3024.6},
    {"type": "CEILING", "x": 23749.6, "y": 13754.7, "z": 3024.6},
    {"type": "CEILING", "x": 26252.0, "y": 13754.7, "z": 3024.6},
    {"type": "CEILING", "x": 1279.7, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 3749.5, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 6253.0, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 8748.2, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 11252.8, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 13752.7, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 16254.7, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 18751.2, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 21250.7, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 23751.9, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 26250.6, "y": 11252.9, "z": 3024.6},
    {"type": "CEILING", "x": 1280.9, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 3747.8, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 6250.3, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 8747.2, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 11251.2, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 13751.3, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 16252.0, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 18752.6, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 21251.3, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 23749.6, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 26252.2, "y": 8749.7, "z": 3024.6},
    {"type": "CEILING", "x": 1282.8, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 3751.8, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 6248.8, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 8752.7, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 11252.7, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 13753.8, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 16252.3, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 18752.3, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 21250.1, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 23751.3, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 26252.9, "y": 6251.2, "z": 3024.6},
    {"type": "CEILING", "x": 1279.8, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 3749.8, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 6251.1, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 8751.2, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 11252.0, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 13751.7, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 16248.8, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 18751.9, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 21253.2, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 23749.1, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 26252.8, "y": 3752.3, "z": 3024.6},
    {"type": "CEILING", "x": 1276.5, "y": 1251.4, "z": 3024.6},
    {"type": "CEILING", "x": 3753.1, "y": 1251.4, "z": 3024.6},
    {"type": "CEILING", "x": 6251.9, "y": 1251.4, "z": 3024.6},
    {"type": "CEILING", "x": 8751.3, "y": 1251.4, "z": 3024.6},
    {"type": "CEILING", "x": 11248.9, "y": 1251.4, "z": 3024.6},
    {"type": "CEILING", "x": 13751.8, "y": 1251.4, "z": 3024.6},
    {"type": "CEILING", "x": 16254.6, "y": 1251.4, "z": 3024.6},
    {"type": "CEILING", "x": 18751.9, "y": 1251.4, "z": 3024.6},
    {"type": "CEILING", "x": 21248.7, "y": 1251.4, "z": 3024.6},
    {"type": "CEILING", "x": 23751.8, "y": 1251.4, "z": 3024.6},
    {"type": "CEILING", "x": 26252.1, "y": 1251.4, "z": 3024.6},
    {"type": "IN_AISLE", "x": 2399.5, "y": 7135.0, "z": 1890.0},
    {"type": "IN_AISLE", "x": 4200.5, "y": 7135.0, "z": 1890.0},
    {"type": "IN_AISLE", "x": 6000.5, "y": 7135.0, "z": 1890.0},
    {"type": "IN_AISLE", "x": 8400.0, "y": 7135.0, "z": 1890.0},
    {"type": "IN_AISLE", "x": 10200.0, "y": 7135.0, "z": 1890.0},
    {"type": "IN_AISLE", "x": 13000.0, "y": 7135.0, "z": 1890.0},
    {"type": "IN_AISLE", "x": 15200.0, "y": 7135.0, "z": 1890.0},
    {"type": "IN_AISLE", "x": 17000.0, "y": 7135.0, "z": 1890.0},
    {"type": "IN_AISLE", "x": 18800.0, "y": 7135.0, "z": 1890.0},
    {"type": "IN_AISLE", "x": 20000.0, "y": 7135.0, "z": 1890.0}
]

spk_shape = create_cylinder_shape(15.0, 40.0, axis="Z", z_offset=0.0)
for idx, sp in enumerate(SPRINKLERS_DATA):
    tag = f"SPK-{idx+1:03d}"
    spk = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcFireSuppressionTerminal", name=tag)
    spk.Tag = tag
    spk.ObjectType = sp["type"]
    spk.Representation = spk_shape
    set_placement(spk, sp["x"], sp["y"], sp["z"])
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[spk])

    pset = ifcopenshell.api.run("pset.add_pset", f, product=spk, name="Pset_DCM_Sprinkler")
    ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties={
        "Tag": tag,
        "Type": sp["type"],
        "DeflectorElevation": sp["z"],
        "StandoffClearance": 460.0
    })

print(f"Authored {len(SPRINKLERS_DATA)} sprinkler heads.")

# ---------------------------------------------------------------------------
# 9. MEP Routing: Cable Tray (CT-1) - Tier 1: Z in [-185, -58] mm
# ---------------------------------------------------------------------------
ct_w = 683.0
ct_h = 127.0
ct_z_bot = -185.0

# Cable tray network segments:
# Single connected network:
# - Entry feeder butts at outer West face of West trunk: (0, 12000) to (258.5, 12000)
# - West North-South distribution trunk along X = 600 from Y = 12000 to Y = 3000
# - Row A full run along Y = 3000 from X = 941.5 to X = 20458.5
# - East North-South distribution trunk along X = 20800 from Y = 3000 to Y = 11335
# - Row D West branch: Y = 11335 from X = 941.5 to X = 11200 (stops before Cross Aisle)
# - Row D East branch: Y = 11335 from X = 12600 to X = 20458.5 (connects to East trunk)
# - Row C West branch: Y = 8400 from X = 941.5 to X = 10800 (stops before Cross Aisle)
# - Row C East branch: Y = 8400 from X = 12600 to X = 20458.5 (connects to East trunk)
# - Row B West branch: Y = 5935 from X = 941.5 to X = 11200 (stops before Cross Aisle)
# - Row B East branch: Y = 5935 from X = 12600 to X = 20458.5 (connects to East trunk)

ct_segments = [
    # (x1, y1, x2, y2, tag)
    (0.0, 12000.0, 258.5, 12000.0, "CT1_Entry"),
    (600.0, 3000.0, 600.0, 12000.0, "CT1_Trunk_West"),
    (941.5, 3000.0, 20458.5, 3000.0, "CT1_Row_A_Trunk"),
    (20800.0, 3000.0, 20800.0, 11335.0, "CT1_Trunk_East"),
    (941.5, 11335.0, 11200.0, 11335.0, "CT1_Row_D_West"),
    (12600.0, 11335.0, 20458.5, 11335.0, "CT1_Row_D_East"),
    (941.5, 8400.0, 10800.0, 8400.0, "CT1_Row_C_West"),
    (12600.0, 8400.0, 20458.5, 8400.0, "CT1_Row_C_East"),
    (941.5, 5935.0, 11200.0, 5935.0, "CT1_Row_B_West"),
    (12600.0, 5935.0, 20458.5, 5935.0, "CT1_Row_B_East"),
]

for x1, y1, x2, y2, tag in ct_segments:
    if x1 == x2: # runs along Y
        length = abs(y2 - y1)
        cx = x1
        cy = (y1 + y2) / 2.0
        sh = create_box_shape(ct_w, length, ct_h, z_offset=0.0)
    else: # runs along X
        length = abs(x2 - x1)
        cx = (x1 + x2) / 2.0
        cy = y1
        sh = create_box_shape(length, ct_w, ct_h, z_offset=0.0)

    tray = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcCableCarrierSegment", name=tag, predefined_type="CABLETRAYSEGMENT")
    tray.Tag = tag
    tray.ObjectType = "CableTray"
    tray.Representation = sh
    set_placement(tray, cx, cy, ct_z_bot)
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[tray])

# ---------------------------------------------------------------------------
# 10. MEP Routing: Busway (BW-1) - Tier 2: Z in [-335, -188] mm + Supports
# ---------------------------------------------------------------------------
bw_w = 128.0
bw_h = 147.0
bw_z_bot = -335.0

# Busway network:
# Feeder: (0, 12800) to (12036, 12800) - butts at West face of Cross Aisle trunk (X = 12036)
# Cross Aisle Trunk: along X = 12100 from Y = 12800 South to Y = 4200
# Row branches (butt at outer faces of trunk X = 12100 - 64 = 12036, X = 12100 + 64 = 12164):
# Row D: Y = 10200, West (1800 to 12036), East (12164 to 20000)
# Row C: Y = 9400, West (1800 to 12036), East (12164 to 20000)
# Row B: Y = 4800, West (1800 to 12036), East (12164 to 20000)
# Row A: Y = 4200, West (1800 to 12036), East (12164 to 20000)

bw_segments = [
    (0.0, 12800.0, 12036.0, 12800.0, "BW1_Feeder_North"),
    (12100.0, 4200.0, 12100.0, 12800.0, "BW1_Trunk_CrossAisle"),
    (1800.0, 10200.0, 12036.0, 10200.0, "BW1_Row_D_West"),
    (12164.0, 10200.0, 20000.0, 10200.0, "BW1_Row_D_East"),
    (1800.0, 9400.0, 12036.0, 9400.0, "BW1_Row_C_West"),
    (12164.0, 9400.0, 20000.0, 9400.0, "BW1_Row_C_East"),
    (1800.0, 4800.0, 12036.0, 4800.0, "BW1_Row_B_West"),
    (12164.0, 4800.0, 20000.0, 4800.0, "BW1_Row_B_East"),
    (1800.0, 4200.0, 12036.0, 4200.0, "BW1_Row_A_West"),
    (12164.0, 4200.0, 20000.0, 4200.0, "BW1_Row_A_East"),
]

for x1, y1, x2, y2, tag in bw_segments:
    if x1 == x2:
        length = abs(y2 - y1)
        cx = x1
        cy = (y1 + y2) / 2.0
        sh = create_box_shape(bw_w, length, bw_h, z_offset=0.0)
    else:
        length = abs(x2 - x1)
        cx = (x1 + x2) / 2.0
        cy = y1
        sh = create_box_shape(length, bw_w, bw_h, z_offset=0.0)

    busway = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcCableSegment", name=tag, predefined_type="BUSBARSEGMENT")
    busway.Tag = tag
    busway.ObjectType = "Busway"
    busway.Representation = sh
    set_placement(busway, cx, cy, bw_z_bot)
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[busway])

# Place Busway Supports (respecting 1500 mm max span)
sup_shape = create_box_shape(200.0, 40.0, 20.0, z_offset=0.0)
sup_idx = 1
for x1, y1, x2, y2, tag in bw_segments:
    if tag == "BW1_Trunk_CrossAisle":
        # Coordinated locations along X=12100 avoiding CHW pipe crossings at Y = 5935, 8400, 11335
        # All spans <= 1400 mm <= 1500 mm max span limit
        support_ys = [5400.0, 6800.0, 8000.0, 9400.0, 10700.0, 12000.0]
        for sy in support_ys:
            sup = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingElementProxy", name=f"Support_BW_{sup_idx:03d}")
            sup.ObjectType = "Support"
            sup.Representation = sup_shape
            set_placement(sup, x1, sy, bw_z_bot - 20.0)
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[sup])
            sup_idx += 1
    elif x1 == x2:
        span = abs(y2 - y1)
        num_sups = int(span // 1400.0)
        for s in range(1, num_sups + 1):
            sy = min(y1, y2) + s * 1400.0
            sup = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingElementProxy", name=f"Support_BW_{sup_idx:03d}")
            sup.ObjectType = "Support"
            sup.Representation = sup_shape
            set_placement(sup, x1, sy, bw_z_bot - 20.0)
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[sup])
            sup_idx += 1
    else:
        span = abs(x2 - x1)
        num_sups = int(span // 1400.0)
        for s in range(1, num_sups + 1):
            sx = min(x1, x2) + s * 1400.0
            sup = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingElementProxy", name=f"Support_BW_{sup_idx:03d}")
            sup.ObjectType = "Support"
            sup.Representation = sup_shape
            set_placement(sup, sx, y1, bw_z_bot - 20.0)
            ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[sup])
            sup_idx += 1

print(f"Authored Busway network and {sup_idx-1} supports.")

# ---------------------------------------------------------------------------
# 11. MEP Routing: Chilled Water (CHW-1) - Tier 3: Z in [-510, -341.7] mm + Drops
# ---------------------------------------------------------------------------
chw_od = 168.3 # clash diameter over 25.4 mm insulation
chw_rad = chw_od / 2.0
chw_z_center = -425.85

# CHW network:
# Feeder: (0, 12500) to (1315.85, 12500) - butts at West face of trunk (X = 1400 - 84.15 = 1315.85)
# West Trunk: along X = 1400 from Y = 12500 South to Y = 1284.15 - butts at North face of perimeter header (Y = 1200 + 84.15 = 1284.15)
# Row branches (butt at outer face of trunk X = 1400 + chw_rad = 1484.15):
# Row D: Y = 11335, (1484.15 to 21000)
# Row C: Y = 8400, (1484.15 to 21000)
# Row B: Y = 5935, (1484.15 to 21000)
# Row A: Y = 3000, (1484.15 to 21000)
# Perimeter CRAH Header: Y = 1200, (600 to 26000) (serves all 4 perimeter CRAHs at Y=450)

chw_segments = [
    (0.0, 12500.0, 1315.85, 12500.0, "CHW1_Feeder"),
    (1400.0, 1284.15, 1400.0, 12500.0, "CHW1_Trunk_NS"),
    (1484.15, 11335.0, 21000.0, 11335.0, "CHW1_Row_D"),
    (1484.15, 8400.0, 21000.0, 8400.0, "CHW1_Row_C"),
    (1484.15, 5935.0, 21000.0, 5935.0, "CHW1_Row_B"),
    (1484.15, 3000.0, 21000.0, 3000.0, "CHW1_Row_A"),
    (600.0, 1200.0, 26000.0, 1200.0, "CHW1_Perimeter_Header"),
]

for x1, y1, x2, y2, tag in chw_segments:
    if x1 == x2:
        length = abs(y2 - y1)
        cx = x1
        cy = min(y1, y2)
        sh = create_cylinder_shape(chw_rad, length, axis="Y")
    else:
        length = abs(x2 - x1)
        cx = min(x1, x2)
        cy = y1
        sh = create_cylinder_shape(chw_rad, length, axis="X")

    pipe = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcPipeSegment", name=tag, predefined_type="RIGIDSEGMENT")
    pipe.Tag = tag
    pipe.ObjectType = "ChilledWaterPipe"
    pipe.Representation = sh
    set_placement(pipe, cx, cy, chw_z_center)
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[pipe])

# Service Drops / Taps for CHW at each CRAH location
# Placed butting against the top outer face of the perimeter header pipe (Z = chw_z_center + chw_rad = -341.70 mm)
tap_shape = create_cylinder_shape(chw_rad * 0.5, 200.0, axis="Z")
tap_idx = 1
for ptag, pcx, pcy in peri_crahs:
    tap = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcFlowFitting", name=f"Tap_CHW_{ptag}")
    tap.ObjectType = "ServiceDrop_Tap"
    tap.Representation = tap_shape
    set_placement(tap, pcx, 1200.0, chw_z_center + chw_rad)
    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=[tap])
    tap_idx += 1

print(f"Authored Chilled Water network and {tap_idx-1} service drops/taps.")

# ---------------------------------------------------------------------------
# 12. Save IFC Model & Validate
# ---------------------------------------------------------------------------
print(f"Writing IFC model to {OUT_PATH}...")
f.write(OUT_PATH)
print("File written successfully.")

logger = ifcopenshell.validate.json_logger()
try:
    ifcopenshell.validate.validate(f, logger, express_rules=True)
    errs = [iss for iss in logger.statements if iss.get("level") == "error"]
    print(f"Express validation errors: {len(errs)}")
    if len(errs) > 0:
        for e in errs[:10]:
            print(e)
except Exception as e:
    print(f"Validation note: {e}")

# ---------------------------------------------------------------------------
# 13. Drawing-Note Reconciliation Log (output/reconciliation.json)
# ---------------------------------------------------------------------------
reconciliation = [
    {
        "sheet": "A-101",
        "note": "Overall room outline 27000 x 24000 mm with NE notch 8400 x 8400 mm",
        "application": "Enforced as access floor boundary profile and room footprint"
    },
    {
        "sheet": "A-101",
        "note": "Structural Grid: 7200 mm grid offset 150 mm from 600 mm floor tile grid (Columns at X,Y = 7050, 14250, 21450 mm)",
        "application": "Enforced; 8 columns placed at structural grid intersections (Column C3 falls outside in NE notch)"
    },
    {
        "sheet": "A-301",
        "note": "Clear height 2600 mm minimum headroom",
        "application": "Enforced as headroom rule; all MEP routes placed in under-floor plenum below finished floor"
    },
    {
        "sheet": "A-301",
        "note": "Soffit height +3050 mm",
        "application": "Enforced as top of structural columns"
    },
    {
        "sheet": "A-301",
        "note": "Access floor panel 35 mm thick, structural slab at -600 mm",
        "application": "Enforced; access floor modeled Z in [-35, 0] mm; under-floor void is Z in [-600, -35] mm"
    },
    {
        "sheet": "A-601",
        "note": "Cabinet Schedule: 94 racks total (44 C1, 44 C2, 2 N1, 4 N2), exact row sequences, facings, and tile bounds",
        "application": "Enforced; 94 racks placed with exact dimensions, tags, and 180 deg facing rotations about footprint centres"
    },
    {
        "sheet": "A-602",
        "note": "Containment CAC-BC: 4 roof panels 1530 mm wide, 55.5 mm thick, underside +2000 mm; 4 end doors 60 x 2055.5 mm",
        "application": "Enforced; 4 roof panels and 4 end doors modeled at exact row B/C cold aisle locations"
    },
    {
        "sheet": "A-602",
        "note": "Pathway Detail 4: Standoff falls below clear height - no overhead pathway zone in this hall; under-floor pathway zone 545 mm (slab -600 to panel -55)",
        "application": "Enforced; all three MEP services routed within disjoint vertical tiers inside the 545 mm under-floor void"
    },
    {
        "sheet": "E-101",
        "note": "PDU Schedule: 4 PDUs (225 kVA, 762x813x1959 mm); 1800 mm dedicated electrical space above each unit",
        "application": "Enforced; 4 PDUs placed; CHW routes strictly avoid PDU dedicated space [1959, 3759] mm"
    },
    {
        "sheet": "E-101",
        "note": "Busway BW-1: 128x147 mm; maximum support spacing 1500 mm",
        "application": "Enforced; BW-1 routed at Tier 2 (Z in [-335, -188] mm); supports placed at <= 1400 mm centres avoiding pipe crossings"
    },
    {
        "sheet": "M-101",
        "note": "Chilled Water CHW-1: DN100, 25.4 mm insulation counts in clash; serve all 16 CRAHs within 2500 mm",
        "application": "Enforced; CHW-1 routed at Tier 3 (Z in [-510, -341.7] mm, clash OD 168.3 mm); all CRAHs within 750 mm; butt joints at outer faces"
    },
    {
        "sheet": "F-101",
        "note": "Sprinkler Grid: 104 heads (94 ceiling heads at +3024.6 mm, 10 in-aisle heads at +1890 mm); 460 mm standoff clearance",
        "application": "Enforced; all 104 heads placed from baked literals; zero clash with MEP services"
    },
    {
        "sheet": "General",
        "note": "Code rule: 300 mm separation between cable tray and busway on at least one axis",
        "application": "Enforced; CT-1 and BW-1 plan projections do not intersect; horizontal separation >= 394.5 mm everywhere"
    }
]

rec_path = os.path.join(os.path.dirname(os.path.abspath(OUT_PATH)), "reconciliation.json")
with open(rec_path, "w") as rf:
    json.dump(reconciliation, rf, indent=2)
print(f"Reconciliation log written to {rec_path}.")

# ---------------------------------------------------------------------------
# 14. Diagnostic Reporting (Additional Requirements 1 - 6)
# ---------------------------------------------------------------------------
def calc_net_length(segs):
    return sum(abs(x2 - x1) + abs(y2 - y1) for x1, y1, x2, y2, tag in segs)

ct_len = calc_net_length(ct_segments)
bw_len = calc_net_length(bw_segments)
chw_len = calc_net_length(chw_segments)

print("\n" + "="*70)
print("ADDITIONAL REQUIREMENTS & DESIGN-QUALITY DIAGNOSTICS")
print("="*70)
print("1. Achieved Clearances:")
print("   - Sprinkler heads to highest service (Cable Tray at Z=-58.0 mm):")
print("     Ceiling heads (+3024.6 mm): 3082.6 mm vertical clearance (exceeds 460 mm standoff)")
print("     In-aisle heads (+1890.0 mm): 1948.0 mm vertical clearance (exceeds 460 mm standoff)")
print("   - PDU dedicated space (1800 mm above top of unit at Z=1959.0 mm):")
print("     CHW routes run entirely under-floor (Z <= -341.7 mm); vertical clearance >= 2300.7 mm")
print("   - Cable Tray to Busway separation:")
print("     Disjoint horizontal bands; minimum separation on XY axis >= 394.5 mm (exceeds 300 mm rule)")
print("\n2. Under-floor vs. Overhead Length Split:")
print(f"   - Cable Tray (CT-1): Under-floor = {ct_len:.1f} mm (100.0%), Overhead = 0.0 mm (0.0%)")
print(f"   - Busway (BW-1):     Under-floor = {bw_len:.1f} mm (100.0%), Overhead = 0.0 mm (0.0%)")
print(f"   - Chilled Water:     Under-floor = {chw_len:.1f} mm (100.0%), Overhead = 0.0 mm (0.0%)")
print("\n3. Service Elevation / Tier Assignment:")
print("   - Clear height band [0, 2600] mm: 100% kept clear of all service obstructions (headroom compliant)")
print("   - Under-floor void [-600, -35] mm: 3 tiered routing zones:")
print("     * Tier 1 (CT-1): Z in [-185.0, -58.0] mm (23.0 mm clear below floor panel)")
print("     * Tier 2 (BW-1): Z in [-335.0, -188.0] mm (3.0 mm clear below Tier 1)")
print("     * Tier 3 (CHW-1): Z in [-510.0, -341.7] mm (6.7 mm clear below Tier 2, 90.0 mm above slab)")
print("\n4. Supports / Hanger Elements:")
print(f"   - Busway BW-1: {sup_idx-1} supports modeled (ObjectType='Support') at <= 1400 mm span (limit 1500 mm)")
print("\n5. Service Drops / Terminations:")
print(f"   - Chilled Water CHW-1: {tap_idx-1} service drop taps modeled (ObjectType='ServiceDrop_Tap') at perimeter CRAHs")
print("\n6. Drawing-Note Reconciliation Log:")
print(f"   - Written to {rec_path} covering notes from all 7 sheets")
print("="*70)
