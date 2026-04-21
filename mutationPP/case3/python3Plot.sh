#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (Mutation++), $ T_{vib N_2} $ (Mutation++), $ T_{vib O_2} $ (Mutation++)" nexaFoam_case3_noVV_mpp.csv \
    --case "$ T_{tr} $ (neTCLib), $ T_{vib N_2} $ (neTCLib), $ T_{vib O_2} $ (neTCLib)" nexaFoam_case3_noVV.csv \
    --field "Temperature (K)" \
    --title "$ N_2 - O_2 $ V-T & V-V Relaxation for nexaFoam" \
    --output mutationPP_case3.png
