#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (neTCLib), $ T_{vib} $ (neTCLib)" nexaFoam_case4_native.csv \
    --case "$ T_{tr} $ (Mutation++), $ T_{vib} $ (Mutation++)" nexaFoam_case4_mpp.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - N $ V-T & C-V Relaxation" \
    --output comparison_case4.png
