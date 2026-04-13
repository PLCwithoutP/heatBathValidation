#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (hy2Foam)" hy2Foam_case4_Ttr.csv \
    --case "$ T_{vib} $ (hy2Foam)" hy2Foam_case4_Tvib.csv \
    --case "$ T_{tr} $ (dsmcFoam)" dsmcFoam_case4_Ttr.csv \
    --case "$ T_{vib} $ (dsmcFoam)" dsmcFoam_case4_Tvib.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - N $ V-T & C-V Relaxation" \
    --output hy2Foam_dsmcFoam_case4.png
