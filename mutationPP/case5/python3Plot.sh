#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T $ (neTCLib)" nexaFoam_case5.csv \
    --case "$ T $ (Mutation++)" nexaFoam_mpp_case5.csv \
    --field "Temperature (K)" \
    --title "Air-5 Chemical Relaxation for nexaFoam" \
    --output nexaFoam_case5.png
