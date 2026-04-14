#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (nexaFoam), $ T_{vib} $ (nexaFoam)" nexaFoam_case4.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - N $ V-T & C-V Relaxation" \
    --output nexaFoam_case4.png
