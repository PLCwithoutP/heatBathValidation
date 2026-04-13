#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (hy2Foam)" hy2Foam_case3_Ttr_VV.csv \
    --case "$ T_{vib N_2 } $ (hy2Foam)" hy2Foam_case3_TvibN2_VV.csv \
    --case "$ T_{vib O_2 } $ (hy2Foam)" hy2Foam_case3_TvibO2_VV.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - O_2 $ V-T & V-V Relaxation" \
    --output hy2Foam_dsmcFoam_case3.png
    
open hy2Foam_dsmcFoam_case3.png
