#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (hy2Foam)" hy2Foam_case2_Ttr.csv \
    --case "$ T_{vib} $ (hy2Foam)" hy2Foam_case2_Tvib.csv \
    --case "$ T_{tr} $ (dsmcFoam)" dsmcFoam_case2_Ttr.csv \
    --case "$ T_{vib} $ (dsmcFoam)" dsmcFoam_case2_Tvib.csv \
    --case "$ T_{tr} $ (nexaFoam), $ T_{vib} $ (nexaFoam)" nexaFoam_case2.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - N $ V-T Relaxation " \
    --output allComparison_case2.png
    
open allComparison_case2.png
