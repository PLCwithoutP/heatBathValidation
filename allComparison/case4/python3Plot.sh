#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (hy2Foam)" hy2Foam_case4_Ttr.csv \
    --case "$ T_{vib} $ (hy2Foam)" hy2Foam_case4_Tvib.csv \
    --case "$ T_{tr} $ (dsmcFoam)" dsmcFoam_case4_Ttr.csv \
    --case "$ T_{vib} $ (dsmcFoam)" dsmcFoam_case4_Tvib.csv \
    --case "$ T_{tr} $ (nexaFoam), $ T_{vib} $ (nexaFoam)" nexaFoam_case4.csv \
    --case "$ T_{tr} $ (SU2-NEMO Mutation++), $ T_{vib} $ (SU2-NEMO Mutation++)" su2_case4.csv \
    --case "$ T_{tr} $ (SU2-NEMO Native), $ T_{vib} $ (SU2-NEMO Native)" su2_case4_native.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - N $ V-T & C-V Relaxation" \
    --output allComparison_case4.png
    
open allComparison_case4.png
