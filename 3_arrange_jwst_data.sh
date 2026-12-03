#!/bin/bash

# Checks for proposals with more than 2 obs

#e.g. bash 3_arrange_jwst_data.sh /Users/fionagilbert/Workspace/JW6/jwst-data-calibration/mastDownload_bak/JWST

echo "Starting 3_arrange_jwst_data.sh ..."

dirs=($(find $1 -type d  -maxdepth 1))
for dir in "${dirs[@]}";do
  echo $PWD "This is the $PWD, should be JWST."
  cd "$dir" 
  echo $PWD "This should be a folder."
  f=$PWD
  echo $f "This should be same folder."
  g=$( echo "$f" | cut -d"/" -f9 | cut -c1-13 )
  echo $g "This should be proposal and obs."
  cd ../
  b=0
  z=$( ls | grep $g | wc -l)
  echo $b
  echo $z "This is the number of folders with the proposal and obs."
 if [ $z -gt $b ]; then
    mkdir $g
    cd "$dir"
    cp * ../$g
    cd -
    rm -r "$dir"
  fi
done


echo "Finished 3_arrange_jwst_data.sh"


#End of code