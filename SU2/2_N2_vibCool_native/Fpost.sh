#!/bin/bash

echo "Post-processing starts..."

cd /home/mf/Desktop/codeProjects/cfdPostProcessScripts/su2

echo "Converting .vtk to .csv files..."
/home/mf/InstallationFiles/paraview_build/ParaView-5.11.2-MPI-Linux-Python3.9-x86_64/bin/pvpython export_multiple_vtk_to_csv_multipleInput.py

echo "Creating plots and merged csv files..."
./bin/python3 plotData_multipleInputs.py

echo "Post-processing is completed."
