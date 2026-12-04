"""Autonomous MEP Routing and Coordination Model Generator for Data Hall
dc_model: hall_seed000_d000
Generates IFC4 coordination background and clash-free MEP services.
"""

import sys
import os
import re
import numpy as np
import ifcopenshell
import ifcopenshell.api

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "output/model.ifc"

def create_model(out_path):
    # 1. Project & Spatial Structure
    model = ifcopenshell.api.run("project.create_file")
    project = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcProject", name="Meridian Data Center Phase 1")
    ifcopenshell.api.run("unit.assign_unit", model, length={"is_metric": True, "raw": "MILLIMETRE"})

    context = ifcopenshell.api.run("context.add_context", model, context_type="Model")
    body = ifcopenshell.api.run("context.add_context", model, context_type="Model", context_identifier="Body", target_view="MODEL_VIEW", parent=context)

    site = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcSite", name="Site")
    building = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuilding", name="Building")
    storey = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuildingStorey", name="Data Hall 1")

    ifcopenshell.api.run("aggregate.assign_object", model, relating_object=project, products=[site])
    ifcopenshell.api.run("aggregate.assign_object", model, relating_object=site, products=[building])
    ifcopenshell.api.run("aggregate.assign_object", model, relating_object=building, products=[storey])

    # Reusable Profile / Representation Helper
    # SI unit scale = 0.001 for millimeters.
    # ifcopenshell.api.geometry.add_profile_representation expects depth in METRES!
    def make_box_rep(x_dim, y_dim, z_depth_mm):
        prof = model.createIfcRectangleProfileDef(ProfileType="AREA", XDim=float(x_dim), YDim=float(y_dim))
        return ifcopenshell.api.run("geometry.add_profile_representation", model, context=body, profile=prof, depth=float(z_depth_mm)/1000.0)

    def make_cylinder_rep(radius_mm, z_depth_mm):
        prof = model.createIfcCircleProfileDef(ProfileType="AREA", Radius=float(radius_mm))
        return ifcopenshell.api.run("geometry.add_profile_representation", model, context=body, profile=prof, depth=float(z_depth_mm)/1000.0)

    # 2. Access Floor Slab (Z in [-35, 0] mm)
    rep_floor = make_box_rep(27000.0, 21000.0, 35.0)
    floor = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcSlab", predefined_type="FLOOR", name="AccessFloor")
    floor.ObjectType = "AccessFloor"
    ifcopenshell.api.run("geometry.assign_representation", model, product=floor, representation=rep_floor)
    ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[floor])
    # Centered at (13500, 10500), bottom at -35 mm
    m_floor = np.eye(4)
    m_floor[0, 3] = 13.5
    m_floor[1, 3] = 10.5
    m_floor[2, 3] = -0.035
    ifcopenshell.api.run("geometry.edit_object_placement", model, product=floor, matrix=m_floor)
    pset_fl = ifcopenshell.api.run("pset.add_pset", model, product=floor, name="Pset_DCM_AccessFloor")
    ifcopenshell.api.run("pset.edit_pset", model, pset=pset_fl, properties={"Thickness": 35.0, "PlenumDepth": 865.0, "ClearVoid": 845.0})

    # 3. Structural Columns (6 total, 500x500x3600 mm, Z in [0, 3600] mm)
    col_centers = [
        ("COL-01", 8400.0, 8400.0), ("COL-02", 16800.0, 8400.0), ("COL-03", 25200.0, 8400.0),
        ("COL-04", 8400.0, 16800.0), ("COL-05", 16800.0, 16800.0), ("COL-06", 25200.0, 16800.0)
    ]
    for tag, cx, cy in col_centers:
        rep_col = make_box_rep(500.0, 500.0, 3600.0)
        col = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcColumn", predefined_type="COLUMN", name=tag)
        col.ObjectType = "Column"
        ifcopenshell.api.run("geometry.assign_representation", model, product=col, representation=rep_col)
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[col])
        mc = np.eye(4)
        mc[0, 3] = cx / 1000.0
        mc[1, 3] = cy / 1000.0
        mc[2, 3] = 0.0
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=col, matrix=mc)
        pset_col = ifcopenshell.api.run("pset.add_pset", model, product=col, name="Pset_DCM_Column")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset_col, properties={"Width": 500.0, "Depth": 500.0, "Height": 3600.0})

    # 4. Perimeter CRAH Units (4 total, 1200x900x2000 mm, Z in [0, 2000] mm, facing NORTH)
    perim_crahs = [
        ("CRAH-01", 1200.0, 450.0),
        ("CRAH-02", 9600.0, 450.0),
        ("CRAH-03", 17400.0, 450.0),
        ("CRAH-04", 25800.0, 450.0)
    ]
    for tag, cx, cy in perim_crahs:
        rep_perim_crah = make_box_rep(1200.0, 900.0, 2000.0)
        cu = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcUnitaryEquipment", predefined_type="USERDEFINED", name=tag)
        cu.ObjectType = "CRAH"
        ifcopenshell.api.run("geometry.assign_representation", model, product=cu, representation=rep_perim_crah)
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[cu])
        m_cu = np.eye(4)
        m_cu[0, 3] = cx / 1000.0
        m_cu[1, 3] = cy / 1000.0
        m_cu[2, 3] = 0.0
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=cu, matrix=m_cu)
        pset_cu = ifcopenshell.api.run("pset.add_pset", model, product=cu, name="Pset_DCM_CRAH")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset_cu, properties={
            "UnitType": "Perimeter", "Facing": "NORTH", "Width": 1200.0, "Depth": 900.0, "Height": 2000.0, "CapacityKW": 100.0
        })

    # 5. Row Setouts: Cabinets (128) and In-Row CRAHs (18)
    # ANSI/BICSI 002 6.6.4.3: Common east edge of cross aisle is at X = 11400.0 mm (A-101 Note 5)
    rows_data = {
        'A': (3000.0, 'SOUTH', '4C1 CU 3C1 N1 3C1 CU CA 6C1 SP CU 5C1'),
        'B': (6000.0, 'NORTH', '4C1 CU 5C1 2N1 CU CA 7C1 SP CU 5C1'),
        'C': (8400.0, 'SOUTH', '3C1 CU 6C1 2-600 CU CA N1 4C1 CU SP C1 2-600 3C1'),
        'D': (11400.0, 'NORTH', '4C1 CU 3C1 2N1 2C1 CU CA 7C1 SP CU 5C1'),
        'E': (13800.0, 'SOUTH', '4C1 CU 5C1 N1 C1 CU CA 6C1 SP CU 5C1'),
        'F': (16800.0, 'NORTH', '4C1 CU 5C1 2-600 CU CA 2N1 5C1 SP -600 CU 4C1'),
    }

    for r_id, (y_center, facing, seq) in rows_data.items():
        tokens = seq.split()
        ca_idx = tokens.index('CA')
        before_ca = tokens[:ca_idx]
        after_ca = tokens[ca_idx+1:]

        cab_idx = 1
        cu_idx = 1
        is_south = (facing == 'SOUTH')

        # West side of cross aisle: accumulation starts at X = 1800.0 mm
        x = 1800.0
        for tok in before_ca:
            m = re.match(r'(\d+)?([A-Z0-9\-]+)', tok)
            cnt = int(m.group(1)) if m.group(1) else 1
            k = m.group(2)
            w = 800.0 if k in ('N1', '-800') else 600.0

            for _ in range(cnt):
                cx = x + w / 2.0
                cy = y_center
                mat_elem = np.array([
                    [-1.0 if is_south else 1.0, 0.0, 0.0, cx / 1000.0],
                    [0.0, -1.0 if is_south else 1.0, 0.0, cy / 1000.0],
                    [0.0, 0.0, 1.0, 0.0],
                    [0.0, 0.0, 0.0, 1.0]
                ])

                if k in ('C1', 'N1'):
                    tag = f"RACK-{r_id}{cab_idx:02d}"
                    cab = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFurniture", predefined_type="USERDEFINED", name=tag)
                    cab.ObjectType = "Rack"
                    rep = make_box_rep(800.0 if k == 'N1' else 600.0, 1200.0, 2000.0)
                    ifcopenshell.api.run("geometry.assign_representation", model, product=cab, representation=rep)
                    ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[cab])
                    ifcopenshell.api.run("geometry.edit_object_placement", model, product=cab, matrix=mat_elem)
                    pset_r = ifcopenshell.api.run("pset.add_pset", model, product=cab, name="Pset_DCM_Rack")
                    ifcopenshell.api.run("pset.edit_pset", model, pset=pset_r, properties={
                        "Row": r_id, "CabinetType": k, "Facing": facing, "Width": w, "Depth": 1200.0, "Height": 2000.0
                    })
                    cab_idx += 1
                elif k == 'CU':
                    tag = f"CRAH-{r_id}{cu_idx:02d}"
                    cu = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcUnitaryEquipment", predefined_type="USERDEFINED", name=tag)
                    cu.ObjectType = "CRAH"
                    rep_cu = make_box_rep(600.0, 1200.0, 2000.0)
                    ifcopenshell.api.run("geometry.assign_representation", model, product=cu, representation=rep_cu)
                    ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[cu])
                    ifcopenshell.api.run("geometry.edit_object_placement", model, product=cu, matrix=mat_elem)
                    pset_cu = ifcopenshell.api.run("pset.add_pset", model, product=cu, name="Pset_DCM_CRAH")
                    ifcopenshell.api.run("pset.edit_pset", model, pset=pset_cu, properties={
                        "UnitType": "In-Row", "Row": r_id, "Facing": facing, "Width": w, "Depth": 1200.0, "Height": 2000.0, "CapacityKW": 50.0
                    })
                    cu_idx += 1
                x += w

        # East side of cross aisle: common east boundary is X = 11400.0 mm (A-101 Note 5)
        x = 11400.0
        for tok in after_ca:
            m = re.match(r'(\d+)?([A-Z0-9\-]+)', tok)
            cnt = int(m.group(1)) if m.group(1) else 1
            k = m.group(2)
            w = 800.0 if k in ('N1', '-800') else 600.0

            for _ in range(cnt):
                cx = x + w / 2.0
                cy = y_center
                mat_elem = np.array([
                    [-1.0 if is_south else 1.0, 0.0, 0.0, cx / 1000.0],
                    [0.0, -1.0 if is_south else 1.0, 0.0, cy / 1000.0],
                    [0.0, 0.0, 1.0, 0.0],
                    [0.0, 0.0, 0.0, 1.0]
                ])

                if k in ('C1', 'N1'):
                    tag = f"RACK-{r_id}{cab_idx:02d}"
                    cab = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFurniture", predefined_type="USERDEFINED", name=tag)
                    cab.ObjectType = "Rack"
                    rep = make_box_rep(800.0 if k == 'N1' else 600.0, 1200.0, 2000.0)
                    ifcopenshell.api.run("geometry.assign_representation", model, product=cab, representation=rep)
                    ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[cab])
                    ifcopenshell.api.run("geometry.edit_object_placement", model, product=cab, matrix=mat_elem)
                    pset_r = ifcopenshell.api.run("pset.add_pset", model, product=cab, name="Pset_DCM_Rack")
                    ifcopenshell.api.run("pset.edit_pset", model, pset=pset_r, properties={
                        "Row": r_id, "CabinetType": k, "Facing": facing, "Width": w, "Depth": 1200.0, "Height": 2000.0
                    })
                    cab_idx += 1
                elif k == 'CU':
                    tag = f"CRAH-{r_id}{cu_idx:02d}"
                    cu = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcUnitaryEquipment", predefined_type="USERDEFINED", name=tag)
                    cu.ObjectType = "CRAH"
                    rep_cu = make_box_rep(600.0, 1200.0, 2000.0)
                    ifcopenshell.api.run("geometry.assign_representation", model, product=cu, representation=rep_cu)
                    ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[cu])
                    ifcopenshell.api.run("geometry.edit_object_placement", model, product=cu, matrix=mat_elem)
                    pset_cu = ifcopenshell.api.run("pset.add_pset", model, product=cu, name="Pset_DCM_CRAH")
                    ifcopenshell.api.run("pset.edit_pset", model, pset=pset_cu, properties={
                        "UnitType": "In-Row", "Row": r_id, "Facing": facing, "Width": w, "Depth": 1200.0, "Height": 2000.0, "CapacityKW": 50.0
                    })
                    cu_idx += 1
                x += w

    # 6. PDUs (6 total, 762x813x1959 mm)
    pdu_list = [
        ("PDU-01", "A", 21381.0, 2806.5, "SOUTH"),
        ("PDU-02", "B", 21981.0, 6193.5, "NORTH"),
        ("PDU-03", "C", 21381.0, 8206.5, "SOUTH"),
        ("PDU-04", "D", 21981.0, 11593.5, "NORTH"),
        ("PDU-05", "E", 21381.0, 13606.5, "SOUTH"),
        ("PDU-06", "F", 21981.0, 16993.5, "NORTH"),
    ]
    for tag, r_id, cx, cy, facing in pdu_list:
        rep_pdu = make_box_rep(762.0, 813.0, 1959.0)
        pdu = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcElectricDistributionBoard", predefined_type="USERDEFINED", name=tag)
        pdu.ObjectType = "PDU"
        ifcopenshell.api.run("geometry.assign_representation", model, product=pdu, representation=rep_pdu)
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[pdu])
        is_s = (facing == "SOUTH")
        m_pdu = np.array([
            [-1.0 if is_s else 1.0, 0.0, 0.0, cx / 1000.0],
            [0.0, -1.0 if is_s else 1.0, 0.0, cy / 1000.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0]
        ])
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=pdu, matrix=m_pdu)
        pset_p = ifcopenshell.api.run("pset.add_pset", model, product=pdu, name="Pset_DCM_PDU")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset_p, properties={
            "Row": r_id, "Facing": facing, "Width": 762.0, "Depth": 813.0, "Height": 1959.0
        })

    # 7. Cold Aisle Containment Roofs & Doors (A-602 Schedule & A-101 Note 5)
    # Schedule A-602: 2 roof panels per aisle (stopping/restarting at cross aisle), 1400 mm wide, 55.5 mm thick, underside at 2000 mm.
    # 4 end doors per aisle (8 total), size 60 mm thick x 1200 mm clear aisle width x 2055.5 mm high.
    roof_configs = [
        ("CAC-BC-Roof-W", 7200.0, 1800.0, 10000.0), # West panel: 8200 mm long, center 5900 mm
        ("CAC-BC-Roof-E", 7200.0, 11400.0, 19800.0), # East panel: 8400 mm long, center 15600 mm
        ("CAC-DE-Roof-W", 12600.0, 1800.0, 10000.0), # West panel: 8200 mm long, center 5900 mm
        ("CAC-DE-Roof-E", 12600.0, 11400.0, 19800.0), # East panel: 8400 mm long, center 15600 mm
    ]
    for tag, cy, x_start, x_end in roof_configs:
        length = x_end - x_start
        cx = (x_start + x_end) / 2.0
        rep_roof = make_box_rep(length, 1400.0, 55.5)
        roof = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcCovering", predefined_type="USERDEFINED", name=tag)
        roof.ObjectType = "ContainmentRoof"
        ifcopenshell.api.run("geometry.assign_representation", model, product=roof, representation=rep_roof)
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[roof])
        mr = np.eye(4)
        mr[0, 3] = cx / 1000.0
        mr[1, 3] = cy / 1000.0
        mr[2, 3] = 2.0 # elevation of underside: 2000 mm
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=roof, matrix=mr)
        pset_c = ifcopenshell.api.run("pset.add_pset", model, product=roof, name="Pset_DCM_Containment")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset_c, properties={
            "Aisle": "CAC-BC" if "BC" in tag else "CAC-DE",
            "AisleWidth": 1200.0, "RoofWidth": 1400.0, "Thickness": 55.5, "UndersideElevation": 2000.0
        })

    # 8 Doors (4 per aisle: West end, Cross-Aisle West, Cross-Aisle East, East end)
    # Width = 1200.0 mm (fits clear cold aisle Y in [6600, 7800] or [12000, 13200]), Thickness = 60.0 mm, Height = 2055.5 mm
    door_positions = [
        # CAC-BC (Y = 7200 mm)
        ("CAC-BC-Door-W", 1770.0, 7200.0),     # X in [1740, 1800] mm, flush with west end of aisle
        ("CAC-BC-Door-CA-W", 10030.0, 7200.0), # X in [10000, 10060] mm, west side of cross aisle break
        ("CAC-BC-Door-CA-E", 11370.0, 7200.0), # X in [11340, 11400] mm, east side of cross aisle break
        ("CAC-BC-Door-E", 19830.0, 7200.0),    # X in [19800, 19860] mm, flush with east end of aisle
        # CAC-DE (Y = 12600 mm)
        ("CAC-DE-Door-W", 1770.0, 12600.0),
        ("CAC-DE-Door-CA-W", 10030.0, 12600.0),
        ("CAC-DE-Door-CA-E", 11370.0, 12600.0),
        ("CAC-DE-Door-E", 19830.0, 12600.0),
    ]
    for tag, dx, dy in door_positions:
        rep_door = make_box_rep(60.0, 1200.0, 2055.5)
        door = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcDoor", predefined_type="DOOR", name=tag)
        door.ObjectType = "ContainmentDoor"
        ifcopenshell.api.run("geometry.assign_representation", model, product=door, representation=rep_door)
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[door])
        md = np.eye(4)
        md[0, 3] = dx / 1000.0
        md[1, 3] = dy / 1000.0
        md[2, 3] = 0.0
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=door, matrix=md)
        pset_d = ifcopenshell.api.run("pset.add_pset", model, product=door, name="Pset_DCM_Containment")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset_d, properties={
            "Aisle": "CAC-BC" if "BC" in tag else "CAC-DE",
            "Width": 1200.0, "Thickness": 60.0, "Height": 2055.5
        })

    # 8. Sprinklers (63 ceiling heads at Z=3574.6 mm, 16 aisle heads under CAC roofs at Z=1890.0 mm)
    spk_id = 1
    for sy in [1500.0, 4500.0, 7500.0, 10500.0, 13500.0, 16500.0, 19500.0]:
        for sx in [1500.0, 4500.0, 7500.0, 10500.0, 13500.0, 16500.0, 19500.0, 22500.0, 25500.0]:
            rep_ceil_spk = make_cylinder_rep(25.0, 25.4) # from 3574.6 to 3600.0
            spk = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFireSuppressionTerminal", predefined_type="SPRINKLER", name=f"SPK-C-{spk_id:02d}")
            spk.ObjectType = "Sprinkler"
            ifcopenshell.api.run("geometry.assign_representation", model, product=spk, representation=rep_ceil_spk)
            ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[spk])
            mspk = np.eye(4)
            mspk[0, 3] = sx / 1000.0
            mspk[1, 3] = sy / 1000.0
            mspk[2, 3] = 3.5746 # deflector elevation
            ifcopenshell.api.run("geometry.edit_object_placement", model, product=spk, matrix=mspk)
            pset_s = ifcopenshell.api.run("pset.add_pset", model, product=spk, name="Pset_DCM_Sprinkler")
            ifcopenshell.api.run("pset.edit_pset", model, pset=pset_s, properties={"Location": "Ceiling", "Elevation": 3574.6})
            spk_id += 1

    # 16 In-Aisle Sprinkler Heads (4 in west panel, 4 in east panel per aisle)
    a_spk_id = 1
    for ay in [7200.0, 12600.0]:
        for ax in [2825.0, 4875.0, 6925.0, 8975.0, 12450.0, 14550.0, 16650.0, 18750.0]:
            rep_aisle_spk = make_cylinder_rep(25.0, 110.0) # from 1890.0 to 2000.0
            spk = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFireSuppressionTerminal", predefined_type="SPRINKLER", name=f"SPK-A-{a_spk_id:02d}")
            spk.ObjectType = "Sprinkler"
            ifcopenshell.api.run("geometry.assign_representation", model, product=spk, representation=rep_aisle_spk)
            ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[spk])
            mspk = np.eye(4)
            mspk[0, 3] = ax / 1000.0
            mspk[1, 3] = ay / 1000.0
            mspk[2, 3] = 1.890
            ifcopenshell.api.run("geometry.edit_object_placement", model, product=spk, matrix=mspk)
            pset_s = ifcopenshell.api.run("pset.add_pset", model, product=spk, name="Pset_DCM_Sprinkler")
            ifcopenshell.api.run("pset.edit_pset", model, pset=pset_s, properties={"Location": "In-Aisle", "Elevation": 1890.0})
            a_spk_id += 1

    # -------------------------------------------------------------
    # 9. MEP ROUTING IMPLEMENTATION
    # -------------------------------------------------------------
    def add_x_segment(ifc_cls, pred_type, obj_type, name, prof_w, prof_h, x_start, x_end, y_center, z_center, pset_name, pset_props, is_cylinder=False):
        length = x_end - x_start
        assert length > 0
        if is_cylinder:
            prof = model.createIfcCircleProfileDef(ProfileType="AREA", Radius=float(prof_w)/2.0)
        else:
            prof = model.createIfcRectangleProfileDef(ProfileType="AREA", XDim=float(prof_w), YDim=float(prof_h))
        rep = ifcopenshell.api.run("geometry.add_profile_representation", model, context=body, profile=prof, depth=float(length)/1000.0)
        seg = ifcopenshell.api.run("root.create_entity", model, ifc_class=ifc_cls, predefined_type=pred_type, name=name)
        seg.ObjectType = obj_type
        ifcopenshell.api.run("geometry.assign_representation", model, product=seg, representation=rep)
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[seg])
        mat = np.array([
            [0.0, 0.0, 1.0, x_start / 1000.0],
            [1.0, 0.0, 0.0, y_center / 1000.0],
            [0.0, 1.0, 0.0, z_center / 1000.0],
            [0.0, 0.0, 0.0, 1.0]
        ])
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=seg, matrix=mat)
        pset = ifcopenshell.api.run("pset.add_pset", model, product=seg, name=pset_name)
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties=pset_props)
        return seg

    def add_y_segment(ifc_cls, pred_type, obj_type, name, prof_w, prof_h, x_center, y_start, y_end, z_center, pset_name, pset_props, is_cylinder=False):
        length = y_end - y_start
        assert length > 0
        if is_cylinder:
            prof = model.createIfcCircleProfileDef(ProfileType="AREA", Radius=float(prof_w)/2.0)
        else:
            prof = model.createIfcRectangleProfileDef(ProfileType="AREA", XDim=float(prof_w), YDim=float(prof_h))
        rep = ifcopenshell.api.run("geometry.add_profile_representation", model, context=body, profile=prof, depth=float(length)/1000.0)
        seg = ifcopenshell.api.run("root.create_entity", model, ifc_class=ifc_cls, predefined_type=pred_type, name=name)
        seg.ObjectType = obj_type
        ifcopenshell.api.run("geometry.assign_representation", model, product=seg, representation=rep)
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[seg])
        mat = np.array([
            [1.0,  0.0, 0.0, x_center / 1000.0],
            [0.0,  0.0, 1.0, y_start / 1000.0],
            [0.0, -1.0, 0.0, z_center / 1000.0],
            [0.0,  0.0, 0.0, 1.0]
        ])
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=seg, matrix=mat)
        pset = ifcopenshell.api.run("pset.add_pset", model, product=seg, name=pset_name)
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties=pset_props)
        return seg

    # -------------------------------------------------------------
    # SERVICE 1: TELECOM CABLE TRAY (CT-1)
    # Profile: 683 x 127 mm. Elevation: Z_center = -400.0 mm (under-floor plenum Z in [-900, -55] mm per ANSI/TIA-942-B / Detail 2/A-301)
    # -------------------------------------------------------------
    ct_w, ct_h = 683.0, 127.0
    ct_z = -400.0
    ct_trunk_x = 1450.0

    # Entry run: from X=0 to outer face of trunk (X=1108.5) at Y=9900
    add_x_segment("IfcCableCarrierSegment", "CABLETRAYSEGMENT", "CableTray", "CT-ENTRY",
                  ct_w, ct_h, 0.0, ct_trunk_x - ct_w/2.0, 9900.0, ct_z,
                  "Pset_DCM_CableTray", {"Service": "Telecom", "System": "CT-1", "Width": ct_w, "Height": ct_h})

    # Main Trunk: from Y=3000 to Y=17600 at X=1450
    add_y_segment("IfcCableCarrierSegment", "CABLETRAYSEGMENT", "CableTray", "CT-TRUNK",
                  ct_w, ct_h, ct_trunk_x, 3000.0, 17600.0, ct_z,
                  "Pset_DCM_CableTray", {"Service": "Telecom", "System": "CT-1", "Width": ct_w, "Height": ct_h})

    # Row branches: butt at outer face of trunk (X = 1450 + 341.5 = 1791.5)
    ct_branches = [
        ("CT-ROW-A", 3000.0, 19200.0),
        ("CT-ROW-B", 6000.0, 19800.0),
        ("CT-ROW-C", 9200.0, 19200.0), # clears Row C columns at Y=8400
        ("CT-ROW-D", 11400.0, 19800.0),
        ("CT-ROW-E", 13800.0, 19200.0),
        ("CT-ROW-F", 17600.0, 20200.0), # clears Row F columns at Y=16800
    ]
    for tag, y_pos, x_end in ct_branches:
        add_x_segment("IfcCableCarrierSegment", "CABLETRAYSEGMENT", "CableTray", tag,
                      ct_w, ct_h, ct_trunk_x + ct_w/2.0, x_end, y_pos, ct_z,
                      "Pset_DCM_CableTray", {"Service": "Telecom", "System": "CT-1", "Width": ct_w, "Height": ct_h})

    # -------------------------------------------------------------
    # SERVICE 2: POWER BUSWAY (BW-1)
    # Profile: 128 x 147 mm. Elevation: Z_center = 2693.5 mm (Z in [2620, 2767] mm)
    # -------------------------------------------------------------
    bw_w, bw_h = 128.0, 147.0
    bw_z = 2693.5
    bw_trunk_x = 500.0

    # Entry run: from X=0 to outer face of trunk (X=436) at Y=9100 (394.5 mm clear to CT-ENTRY)
    add_x_segment("IfcCableSegment", "BUSBARSEGMENT", "Busway", "BW-ENTRY",
                  bw_w, bw_h, 0.0, bw_trunk_x - bw_w/2.0, 9100.0, bw_z,
                  "Pset_DCM_Busway", {"Service": "Electrical", "System": "BW-1", "Width": bw_w, "Height": bw_h})

    # Main Trunk: from Y=2200 to Y=16000 at X=500
    add_y_segment("IfcCableSegment", "BUSBARSEGMENT", "Busway", "BW-TRUNK",
                  bw_w, bw_h, bw_trunk_x, 2200.0, 16000.0, bw_z,
                  "Pset_DCM_Busway", {"Service": "Electrical", "System": "BW-1", "Width": bw_w, "Height": bw_h})

    # Row branches: butt at outer face of trunk (X = 500 + 64 = 564.0)
    bw_branches = [
        ("BW-ROW-A", 2200.0, 19200.0),
        ("BW-ROW-B", 5200.0, 19800.0),
        ("BW-ROW-C", 7600.0, 19200.0), # clears Row C columns at Y=8400
        ("BW-ROW-D", 10600.0, 19800.0),
        ("BW-ROW-E", 13000.0, 19200.0),
        ("BW-ROW-F", 16000.0, 20200.0), # clears Row F columns at Y=16800
    ]
    for tag, y_pos, x_end in bw_branches:
        add_x_segment("IfcCableSegment", "BUSBARSEGMENT", "Busway", tag,
                      bw_w, bw_h, bw_trunk_x + bw_w/2.0, x_end, y_pos, bw_z,
                      "Pset_DCM_Busway", {"Service": "Electrical", "System": "BW-1", "Width": bw_w, "Height": bw_h})

    # -------------------------------------------------------------
    # SERVICE 3: CHILLED WATER (CHW-1) - DUAL SERVICE & REVERSE RETURN
    # Main: DN100 (insulated OD 168.3 mm). Branch: DN50 (insulated OD 114.3 mm).
    # Elevation: Z_center = 2868.5 mm (Z in [2784.35, 2952.65] mm)
    # Reverse Return Loop:
    # - Supply Main on West side (X = 950) distributes to all rows
    # - In-row headers run West -> East across all rows to East collector
    # - Return Main on East side (X = 20300) collects all rows and runs South to Y = 1200
    # - Gallery header at Y = 1200 connects to all 4 perimeter CRAHs and returns to West entry!
    # -------------------------------------------------------------
    chw_od_main = 168.3
    chw_od_branch = 114.3
    chw_z = 2868.5

    # West Supply Trunk: X = 950.0 (bounds [865.85, 1034.15])
    chw_s_trunk_x = 950.0
    # East Return Trunk: X = 20300.0 (bounds [20215.85, 20384.15]) - placed clear of Row F end (X=20200) and PDUs (X=21000)
    chw_r_trunk_x = 20300.0

    # 1. Supply Entry: from X=0 to outer face of Supply Trunk (X = 950 - 84.15 = 865.85) at Y=9900
    add_x_segment("IfcPipeSegment", "RIGIDSEGMENT", "Pipe", "CHWS-ENTRY",
                  chw_od_main, chw_od_main, 0.0, chw_s_trunk_x - chw_od_main/2.0, 9900.0, chw_z,
                  "Pset_DCM_Pipe", {"Service": "ChilledWater", "System": "CHW-1", "PipeType": "Supply", "NominalSize": "DN100", "OuterDiameter": chw_od_main}, is_cylinder=True)

    # 2. Supply West Trunk: runs North-South at X=950 from Y=2900 to Y=17500
    add_y_segment("IfcPipeSegment", "RIGIDSEGMENT", "Pipe", "CHWS-TRUNK-W",
                  chw_od_main, chw_od_main, chw_s_trunk_x, 2900.0, 17500.0, chw_z,
                  "Pset_DCM_Pipe", {"Service": "ChilledWater", "System": "CHW-1", "PipeType": "Supply", "NominalSize": "DN100", "OuterDiameter": chw_od_main}, is_cylinder=True)

    # 3. Row Headers (DN50): run from West Trunk outer face (X = 950 + 84.15 = 1034.15) to East Trunk outer face (X = 20300 - 84.15 = 20215.85)
    row_headers = [
        ("CHW-ROW-A", 2900.0),
        ("CHW-ROW-B", 5900.0),
        ("CHW-ROW-C", 9100.0), # clears Row C columns at Y=8400
        ("CHW-ROW-D", 11300.0),
        ("CHW-ROW-E", 13700.0),
        ("CHW-ROW-F", 17500.0), # clears Row F columns at Y=16800
    ]
    for tag, y_pos in row_headers:
        add_x_segment("IfcPipeSegment", "RIGIDSEGMENT", "Pipe", tag,
                      chw_od_branch, chw_od_branch, chw_s_trunk_x + chw_od_main/2.0, chw_r_trunk_x - chw_od_main/2.0, y_pos, chw_z,
                      "Pset_DCM_Pipe", {"Service": "ChilledWater", "System": "CHW-1", "PipeType": "Distribution", "NominalSize": "DN50", "OuterDiameter": chw_od_branch}, is_cylinder=True)

    # 4. East Return Trunk (DN100): runs North-South at X=20300 from Y=1200 to Y=17500
    add_y_segment("IfcPipeSegment", "RIGIDSEGMENT", "Pipe", "CHWR-TRUNK-E",
                  chw_od_main, chw_od_main, chw_r_trunk_x, 1200.0, 17500.0, chw_z,
                  "Pset_DCM_Pipe", {"Service": "ChilledWater", "System": "CHW-1", "PipeType": "Return", "NominalSize": "DN100", "OuterDiameter": chw_od_main}, is_cylinder=True)

    # 5. Extension to CRAH-04: at Y=1200, from X=20300 to X=25800
    add_x_segment("IfcPipeSegment", "RIGIDSEGMENT", "Pipe", "CHW-PERIM-EAST",
                  chw_od_main, chw_od_main, chw_r_trunk_x + chw_od_main/2.0, 25800.0, 1200.0, chw_z,
                  "Pset_DCM_Pipe", {"Service": "ChilledWater", "System": "CHW-1", "PipeType": "Perimeter", "NominalSize": "DN100", "OuterDiameter": chw_od_main}, is_cylinder=True)

    # 6. Perimeter Return Header (DN100): runs West along Y=1200 from X=20300 - 84.15 = 20215.85 to X = 750 + 84.15 = 834.15
    chw_r_west_x = 750.0
    add_x_segment("IfcPipeSegment", "RIGIDSEGMENT", "Pipe", "CHW-PERIM-WEST",
                  chw_od_main, chw_od_main, chw_r_west_x + chw_od_main/2.0, chw_r_trunk_x - chw_od_main/2.0, 1200.0, chw_z,
                  "Pset_DCM_Pipe", {"Service": "ChilledWater", "System": "CHW-1", "PipeType": "Return", "NominalSize": "DN100", "OuterDiameter": chw_od_main}, is_cylinder=True)

    # 7. West Return Trunk (DN100): runs North-South at X=750 from Y=1200 to Y=9700
    add_y_segment("IfcPipeSegment", "RIGIDSEGMENT", "Pipe", "CHWR-TRUNK-W",
                  chw_od_main, chw_od_main, chw_r_west_x, 1200.0, 9700.0, chw_z,
                  "Pset_DCM_Pipe", {"Service": "ChilledWater", "System": "CHW-1", "PipeType": "Return", "NominalSize": "DN100", "OuterDiameter": chw_od_main}, is_cylinder=True)

    # 8. Return Entry Run: from X=0 to outer face of West Return Trunk (X = 750 - 84.15 = 665.85) at Y=9700
    add_x_segment("IfcPipeSegment", "RIGIDSEGMENT", "Pipe", "CHWR-ENTRY",
                  chw_od_main, chw_od_main, 0.0, chw_r_west_x - chw_od_main/2.0, 9700.0, chw_z,
                  "Pset_DCM_Pipe", {"Service": "ChilledWater", "System": "CHW-1", "PipeType": "Return", "NominalSize": "DN100", "OuterDiameter": chw_od_main}, is_cylinder=True)

    # Write IFC4 File
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    model.write(out_path)
    print(f"Model successfully authored and written to {out_path}")

if __name__ == "__main__":
    create_model(OUT_PATH)
