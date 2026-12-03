#!/bin/bash

# Get jwst data for proposal id

#e.g. bash 1_get_jwst_data.sh 01245

echo "Starting 1_get_jwst_data.sh ..."

conda init zsh
source ~/.zshrc

conda activate jwst-data-calibration

#pip list

echo "get_jwst_data.py starting..."
python3 get_jwst_data.py "$1"
echo "get_jwst_data.py complete."

conda deactivate

echo "Finished 1_get_jwst_data.sh."


#End of code