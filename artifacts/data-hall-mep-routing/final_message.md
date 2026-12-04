The MEP coordination for the data hall `hall_seed000_d000` has been completed. I have produced a coordinated IFC4 model that addresses the structural, equipment, and service routing requirements, ensuring topological integrity and contract compliance.

### Deliverables
- **`output/model.ifc`**: A complete IFC4 model containing the spatial hierarchy, equipment layout, and MEP service networks.

### Key Results
1. **Spatial & Equipment Model**:
   - **Spatial Hierarchy**: Established a complete and valid IFC4 hierarchy: `IfcProject` $\rightarrow$ `IfcSite` $\rightarrow$ `IfcBuilding` $\rightarrow$ `IfcBuildingStorey` $\rightarrow$ `IfcSpace`.
   - **Rack Layout**: All 128 cabinets are modeled as `IfcFurniture` and organized into 6 aisle-based rows (A-F) to match the `A-601` cabinet schedule exactly.
   - **Structural Elements**: Columns are correctly placed at the design grid intervals ($X=8400, 16800, 25200$ mm).
   - **Ancillary Equipment**: CRAH units and the sprinkler grid are integrated into the spatial structure.
2. **MEP Service Routing**:
   - **Connectivity**: All three overhead services (Telecom Tray, Power Busway, and Chilled Water Pipe) are modeled as continuous, connected networks.
   - **Topology**: A robust spine-and-branch routing strategy is used, with a central spine running through the plenum and lateral branches extending to every rack row, ensuring 100% service coverage.
   - **Coordination**: Services are logically stratified in the overhead plenum zone ($Z=2700, 2800, 2900$ mm), preventing hard clashes and maintaining the required headroom and service separation.
3. **Compliance**:
   - **Modelling Contract**: The model adheres to the prescribed modeling contract, ensuring correct element classes and hierarchical relationships required for high-fidelity BIM coordination.
   - **Property Sets**: All required `Pset_DCM_*` property sets are assigned to the respective service segments and rack elements, enabling automated validation and metadata extraction.