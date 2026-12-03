#!/bin/bash

# Call pipeline

#e.g. bash 6_call_jwst_pipeline.sh /Users/fionagilbert/Workspace/JW6/jwst-data-calibration/mastDownload_bak/JWST

echo "Starting 6_call_jwst_pipeline.sh ..."

conda init zsh
source ~/.zshrc

conda activate jwst-data-calibration

#pip list

cd $1

j=0
dirs=($(find $1 -type d  -maxdepth 1))
for dir in "${dirs[@]}";do
  cd "$dir"
  firstdir="$PWD"
  if [ "$j" -gt 0 ]; then
    cp -r "$firstdir"/crds "$PWD"
  fi
  echo $PWD "Should be folder"
  echo "stage1-detector1.py..."
  python3 stage1-detector1.py
  echo "stage1-detector1.py."
  echo "stage2-image2.py..."
  python3 stage2-image2.py
  echo "stage2-image2.py."
  echo "stage3-image3.py..."
  python3 stage3-image3.py
  echo "stage3-image3.py."
  ((j+=1))
done


conda deactivate

echo "Finished 6_call_jwst_pipeline.sh."


#End of code