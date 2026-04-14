#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (hy2Foam no VV)" hy2Foam_case3_Ttr_noVV.csv \
    --case "$ T_{tr} $ (nexaFoam no VV), $ T_{vib N_2} $ (nexaFoam no VV), $ T_{vib O_2} $ (nexaFoam no VV)" nexaFoam_case3_noVV.csv \
    --case "$ T_{vib N_2 } $ (hy2Foam no VV)" hy2Foam_case3_TvibN2_woVV.csv \
    --case "$ T_{vib O_2 } $ (hy2Foam no VV)" hy2Foam_case3_TvibO2_woVV.csv \
    --case "$ T_{tr} $ (SU2-NEMO Mutation++), $ T_{vib} $ (SU2-NEMO Mutation++)" su2_case3.csv \
    --case "$ T_{tr} $ (SU2-NEMO Native), $ T_{vib} $ (SU2-NEMO Native)" su2_case3_native.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - O_2 $ V-T Relaxation" \
    --output allComparison_noVV_case3.png
    
open allComparison_noVV_case3.png

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (hy2Foam VV)" hy2Foam_case3_Ttr_VV.csv \
    --case "$ T_{tr} $ (nexaFoam VV), $ T_{vib N_2} $ (nexaFoam VV), $ T_{vib O_2} $ (nexaFoam VV)" nexaFoam_case3_VV.csv \
    --case "$ T_{vib N_2 } $ (hy2Foam VV)" hy2Foam_case3_TvibN2_VV.csv \
    --case "$ T_{vib O_2 } $ (hy2Foam VV)" hy2Foam_case3_TvibO2_VV.csv \
    --case "$ T_{tr} $ (SU2-NEMO Mutation++), $ T_{vib} $ (SU2-NEMO Mutation++)" su2_case3.csv \
    --case "$ T_{tr} $ (SU2-NEMO Native), $ T_{vib} $ (SU2-NEMO Native)" su2_case3_native.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - O_2 $ V-T & V-V Relaxation" \
    --output allComparison_VV_case3.png
    
open allComparison_VV_case3.png
