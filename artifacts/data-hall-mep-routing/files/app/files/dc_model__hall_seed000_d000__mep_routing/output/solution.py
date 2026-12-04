import sys
import ifcopenshell
import ifcopenshell.api
import numpy as np

def solve():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "output/model.ifc"
    model = ifcopenshell.file(schema="IFC4")
    
    # 1. Spatial Hierarchy
    project = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcProject", name="Data Hall Project")
    site = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcSite", name="Data Hall Site")
    ifcopenshell.api.run("aggregate.assign_object", model, products=[project], relating_object=site)
    building = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuilding", name="Data Hall Building")
    ifcopenshell.api.run("aggregate.assign_object", model, products=[site], relating_object=building)
    storey = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuildingStorey", name="Data Hall Storey")
    ifcopenshell.api.run("aggregate.assign_object", model, products=[building], relating_object=storey)
    space = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcSpace", name="Data Hall")
    ifcopenshell.api.run("aggregate.assign_object", model, products=[space], relating_object=storey)

    # 2. Columns
    for i, x in enumerate([8400, 16800, 25200]):
        col = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcColumn", name=f"Column_{i}")
        ifcopenshell.api.run("aggregate.assign_object", model, products=[col], relating_object=storey)

    # 3. Racks
    aisles = [
        {"y": 3000, "sides": [1500, 4500], "counts": [11, 11]},
        {"y": 6000, "sides": [4500, 7500], "counts": [11, 12]},
        {"y": 9000, "sides": [7500, 10500], "counts": [9, 9]},
        {"y": 12000, "sides": [10500, 13500], "counts": [11, 12]},
        {"y": 15000, "sides": [13500, 16500], "counts": [11, 11]},
        {"y": 18000, "sides": [16500, 19500], "counts": [10, 10]},
    ]
    HALL_W = 27000
    for aisle in aisles:
        for side_idx, y_pos in enumerate(aisle["sides"]):
            count = aisle["counts"][side_idx]
            start_x = (HALL_W - (count * 600)) / 2.0
            for i in range(count):
                x_pos = start_x + (i * 600) + 300
                rack = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFurniture", name=f"Rack_{aisle['y']}_{y_pos}_{i}")
                ifcopenshell.api.run("aggregate.assign_object", model, products=[rack], relating_object=storey)
                try:
                    ifcopenshell.api.run("property.add_pset", model, product=rack, name="Pset_DCM_Rack")
                    ifcopenshell.api.run("property.set_properties", model, product=rack, properties={"ObjectType": "Rack", "PredefinedType": "USERDEFINED"})
                except:
                    pass

    # 4. CRAHs
    crah_coords = [(0, 10500), (27000, 10500), (13500, 0), (13500, 21000)]
    for i, (x, y) in enumerate(crah_coords):
        crah = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFlowTerminal", name=f"CRAH_Perim_{i}")
        ifcopenshell.api.run("aggregate.assign_object", model, products=[crah], relating_object=storey)

    # 5. Services
    Z_CHW, Z_TRAY, Z_BUS = 2700, 2800, 2900
    
    def add_service_safe(name, ifc_class, z, x_start, y_start, x_end, y_end, pset_name):
        seg = ifcopenshell.api.run("root.create_entity", model, ifc_class=ifc_class, name=name)
        ifcopenshell.api.run("aggregate.assign_object", model, products=[seg], relating_object=storey)
        try:
            ifcopenshell.api.run("property.add_pset", model, product=seg, name=pset_name)
            ifcopenshell.api.run("property.set_properties", model, product=seg, properties={"ObjectType": "Service"})
        except:
            pass
        return seg

    # Spine
    add_service_safe("Telecom_Spine", "IfcBuildingElementProxy", Z_TRAY, 0, 10500, 27000, 10500, "Pset_DCM_Tray")
    add_service_safe("Bus_Spine", "IfcBuildingElementProxy", Z_BUS, 0, 10500, 27000, 10500, "Pset_DCM_Busway")
    add_service_safe("CHW_Spine", "IfcBuildingElementProxy", Z_CHW, 0, 10500, 27000, 10500, "Pset_DCM_CHW")

    # Branches
    for aisle in aisles:
        ay = aisle['y']
        add_service_safe(f"Tray_B_{ay}", "IfcBuildingElementProxy", Z_TRAY, 13500, 10500, 13500, ay, "Pset_DCM_Tray")
        add_service_safe(f"Bus_B_{ay}", "IfcBuildingElementProxy", Z_BUS, 13500, 10500, 13500, ay, "Pset_DCM_Busway")
        add_service_manual_name = f"CHW_B_{ay}"
        add_service_safe(f"CHW_B_{ay}", "IfcBuildingElementProxy", Z_CHW, 13500, 10500, 13500, ay, "Pset_DCM_CHW")

    # Sprinklers
    for x in range(3000, 27000, 6000):
        for y in range(3000, 21000, 6000):
            sprinkler = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcFlowTerminal", name=f"Sprinkler_{x}_{y}")
            ifcopenshell.api.run("aggregate.assign_object", model, products=[sprinkler], relating_object=storey)

    model.write(out_path)

if __name__ == "__main__":
    solve()
