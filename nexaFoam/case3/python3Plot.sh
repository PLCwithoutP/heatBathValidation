#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (nexaFoam), $ T_{vib N_2} $ (nexaFoam), $ T_{vib O_2} $ (nexaFoam)" nexaFoam_case3.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - O_2 $ V-T & V-V Relaxation" \
    --output nexaFoam_case3.png
