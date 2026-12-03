#!/bin/bash

# Call pipeline

#e.g. bash 8_show_jwst_images.sh /Users/fionagilbert/Workspace/JW6/jwst-data-calibration/mastDownload_bak/JWST

echo "Starting 8_show_jwst_images.sh ..."

conda init zsh
source ~/.zshrc

conda activate jwst-data-calibration

#pip list

cd $1

dirs=($(find $1 -type d  -maxdepth 1))
for dir in "${dirs[@]}";do
  cd "$dir"
  echo $PWD "Should be folder"
  echo "show-jwst-image.py..."
  python3 ../../../show-jwst-images.py $dir $2
  echo "show-jwst-image.py."
done


conda deactivate

echo "Finished 8_show_jwst_pipeline.sh."


#End of code