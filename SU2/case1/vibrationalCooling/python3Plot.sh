#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (SU2-NEMO Mutation++), $ T_{vib} $ (SU2-NEMO Mutation++)" su2_case1_cooling.csv \
    --case "$ T_{tr} $ (SU2-NEMO Native), $ T_{vib} $ (SU2-NEMO Native)" su2_case1_native_cooling.csv \
    --field "Temperature (K)" \
    --title "$ N_2 $ V-T Relaxation (Vib. Cooling) " \
    --output su2_case1_cooling.png
    
open su2_case1_cooling.png
