#!/bin/bash

/bin/python3 plot_relax.py \
    --case "$ T $ (nexaFoam)" nexaFoam_case5.csv \
    --field "Temperature (K)" \
    --title "Air-5 Chemical Relaxation" \
    --output nexaFoam_case5.png
