#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (neTCLib), $ T_{vib} $ (neTCLib)" nexaFoam_case2.csv \
    --case "$ T_{tr} $ (Mutation++), $ T_{vib} $ (Mutation++)" nexaFoam_mpp_case2.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - N $ V-T Relaxation for nexaFoam" \
    --output nexaFoam_case2.png
    
open nexaFoam_case2.png
