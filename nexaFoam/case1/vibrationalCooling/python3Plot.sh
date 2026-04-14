#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (nexaFoam), $ T_{vib} $ (nexaFoam)" nexaFoam_case1_cool.csv \
    --field "Temperature (K)" \
    --title "$ N_2 $ V-T Relaxation (Vib. Cooling)" \
    --output nexaFoam_case1_cooling.png
