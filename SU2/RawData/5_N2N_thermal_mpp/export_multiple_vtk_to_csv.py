
from paraview.simple import *
import os
import glob

# Disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# === CONFIGURATION ===
input_folder = "./"
output_folder = "./outputCSVs"
vtk_pattern = os.path.join(input_folder, "test_flow_*.vtk")

# Find all matching .vtk files
vtk_files = sorted(glob.glob(vtk_pattern))

for vtk_path in vtk_files:
    base_name = os.path.basename(vtk_path)
    name_no_ext = os.path.splitext(base_name)[0]
    output_csv = os.path.join(output_folder, f"{name_no_ext}.csv")

    # Load VTK file
    vtk_reader = LegacyVTKReader(registrationName=base_name, FileNames=[vtk_path])
    render_view = GetActiveViewOrCreate("RenderView")
    display = Show(vtk_reader, render_view, "UnstructuredGridRepresentation")

    # Set up transfer functions
    density_lut = GetColorTransferFunction("Density_0")
    density_pwf = GetOpacityTransferFunction("Density_0")

    display.Representation = "Surface"
    display.ColorArrayName = ["POINTS", "Density_0"]
    display.LookupTable = density_lut
    display.OSPRayScaleArray = "Density_0"
    display.OSPRayScaleFunction = "PiecewiseFunction"
    display.SelectOrientationVectors = "Momentum"
    display.ScaleFactor = 0.1
    display.SelectScaleArray = "Density_0"
    display.GlyphType = "Arrow"
    display.GlyphTableIndexArray = "Density_0"
    display.GaussianRadius = 0.005
    display.SetScaleArray = ["POINTS", "Density_0"]
    display.ScaleTransferFunction = "PiecewiseFunction"
    display.OpacityArray = ["POINTS", "Density_0"]
    display.OpacityTransferFunction = "PiecewiseFunction"
    display.DataAxesGrid = "GridAxesRepresentation"
    display.PolarAxes = "PolarAxesRepresentation"
    display.ScalarOpacityFunction = density_pwf
    display.ScalarOpacityUnitDistance = 0.4836542350243915
    display.OpacityArrayName = ["POINTS", "Density_0"]
    display.SelectInputVectors = ["POINTS", "Momentum"]

    # Convert point data to cell data
    cell_data = PointDatatoCellData(registrationName="PointDatatoCellData", Input=vtk_reader)
    cell_data.PointDataArraytoprocess = ["Density_0", "Density_1", "Density_2", "Density_3", "Density_4", "Energy", 
                                         "Energy_ve", "Mach", "Momentum", "Pressure", "Pressure_Coefficient", 
                                         "Temperature_tr", "Temperature_ve", "Velocity"]

    # Display in spreadsheet
    layout = CreateLayout(name="Layout")
    SetActiveView(None)
    spreadsheet = CreateView("SpreadSheetView")
    spreadsheet.FieldAssociation = "Cell Data"
    AssignViewToLayout(view=spreadsheet, layout=layout, hint=0)
    Show(cell_data, spreadsheet, "SpreadSheetRepresentation")

    # Export to CSV
    ExportView(output_csv, view=spreadsheet)

    # Cleanup
    Delete(spreadsheet)
    Delete(render_view)
    Delete(vtk_reader)
    Delete(cell_data)
    del spreadsheet, render_view, vtk_reader, cell_data
