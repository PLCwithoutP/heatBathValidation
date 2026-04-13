#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (nexaFoam), $ T_{vib} $ (nexaFoam)" nexaFoam_case1_heat.csv \
    --field "Temperature (K)" \
    --title "$ N_2 $ V-T Relaxation (Vib. Heating) " \
    --output nexaFoam_case1_heating.png
