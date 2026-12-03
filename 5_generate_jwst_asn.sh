#!/bin/bash

#Generate asn files

#e.g. bash generate_jwst_asn.sh /Users/fionagilbert/Workspace/JW6/jwst-data-calibration/mastDownload_bak/JWST


echo "Starting 5_generate_jwst_asn.sh ..."


conda init zsh
source ~/.zshrc

conda activate jwst-data-calibration

#pip list

i=0
dirs=($(find $1 -type d  -maxdepth 1))
for dir in "${dirs[@]}";do
  echo $PWD
  cd "$dir"
  echo $PWD
  if [ "$PWD" = "$1" ]; then
    echo "Skipping folder"
    continue
  fi
  if [ "$i" -eq 0 ]; then
    firstdir="$PWD"
    asn_generate *_pool.csv --all-candidates
    ((i+=1))
  else
    cp "$firstdir"/*_asn.json "$PWD"
  fi
done


conda deactivate


echo "Finished 5_generate_jwst_asn.sh."


#End of code