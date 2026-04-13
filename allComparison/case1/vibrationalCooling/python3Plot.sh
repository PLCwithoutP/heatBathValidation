#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (hy2Foam)" hy2Foam_case1_vibCooling_Ttr.csv \
    --case "$ T_{vib} $ (hy2Foam)" hy2Foam_case1_vibCooling_Tvib.csv \
    --case "$ T_{tr} $ (dsmcFoam)" dsmcFoam_case1_vibCooling_Ttr.csv \
    --case "$ T_{vib} $ (dsmcFoam)" dsmcFoam_case1_vibCooling_Tvib.csv \
    --case "$ T_{tr} $ (nexaFoam), $ T_{vib} $ (nexaFoam)" nexaFoam_case1_cool.csv \
    --field "Temperature (K)" \
    --title "$ N_2 $ V-T Relaxation (Vib. Cooling) " \
    --output allCompare_case1_cooling.png
    
open allCompare_case1_cooling.png
