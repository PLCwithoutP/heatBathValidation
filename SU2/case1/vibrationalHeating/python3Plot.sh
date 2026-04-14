#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (SU2-NEMO Mutation++), $ T_{vib} $ (SU2-NEMO Mutation++)" su2_case1_heating.csv \
    --case "$ T_{tr} $ (SU2-NEMO Native), $ T_{vib} $ (SU2-NEMO Native)" su2_case1_native_heating.csv \
    --field "Temperature (K)" \
    --title "$ N_2 $ V-T Relaxation (Vib. Heating) " \
    --output su2_case1_heating.png
    
open su2_case1_heating.png
