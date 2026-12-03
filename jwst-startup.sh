#!/bin/bash

#Startup script for Cookie's Tech Tips

echo "Starting jwst data calibration environment set-up..."

cd $HOME

#Need to check the right one for the bare-metal server here: https://repo.anaconda.com/archive/
http_code=$(curl -O https://repo.anaconda.com/archive/Anaconda3-2023.03-MacOSX-arm64.sh)
if [ 200 -ne $http_code ]; then
    echo "failed "
    exit 1
fi


bash Anaconda3-2023.03-MacOSX-arm64.sh -b -p $HOME/anaconda3

conda config --set auto_activate_base false

conda --version

conda init zsh
source ~/.zshrc

conda create -y -n jwst-data-calibration python=3.9
conda activate jwst-data-calibration

pip install jwst
pip install jdaviz

echo "Finished jwst data calibration environment set-up."

#End of script