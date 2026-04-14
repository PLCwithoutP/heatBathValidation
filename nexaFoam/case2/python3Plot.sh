#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (nexaFoam), $ T_{vib} $ (nexaFoam)" nexaFoam_case2.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - N $ V-T Relaxation" \
    --output nexaFoam_case2.png
