#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T_{tr} $ (SU2-NEMO Mutation++), $ T_{vib} $ (SU2-NEMO Mutation++)" su2_case3.csv \
    --case "$ T_{tr} $ (SU2-NEMO Native), $ T_{vib} $ (SU2-NEMO Native)" su2_case3_native.csv \
    --field "Temperature (K)" \
    --title "$ N_2-O_2 $ V-T & V-V Relaxation " \
    --output su2_case3.png
    
open su2_case3.png
