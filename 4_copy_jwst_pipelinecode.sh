#!/bin/bash

# Code needs to run in same folder as input data, so copying it there

#e.g. bash 4_copy_jwst_pipelinecode.sh /Users/fionagilbert/Workspace/JW6/jwst-data-calibration/mastDownload_bak/JWST


echo "Starting 4_copy_jwst_pipelinecode.sh ..."


dirs=($(find $1 -type d  -maxdepth 1))
for dir in "${dirs[@]}";do
  echo $PWD
  cd "$dir"
  echo $PWD
  cp ../../../stage1-detector1.py ./
  cp ../../../stage2-image2.py ./
  cp ../../../stage3-image3.py ./
done


echo "Finished 4_copy_jwst_pipelinecode.sh"


#End of code