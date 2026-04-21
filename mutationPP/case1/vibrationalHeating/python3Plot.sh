#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (neTCLib), $ T_{vib} $ (neTCLib)" nexaFoam_case1_heat.csv \
    --case "$ T_{tr} $ (Mutation++), $ T_{vib} $ (Mutation++)" nexaFoam_mpp_case1_heat.csv \
    --field "Temperature (K)" \
    --title "$ N_2 $ V-T Relaxation for nexaFoam " \
    --output nexaFoam_case1_heating.png
