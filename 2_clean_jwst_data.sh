#!/bin/bash

# Removes dirs without trapsfillled, uncal and pool

#e.g. bash clean_jwst_data.sh /Users/file_countgilbert/Workspace/JW6/jwst-data-calibration/mastDownload_bak/JWST

echo "Starting 2_clean_jwst_data.sh ..."

cleanData() {
    for i in "$1"/*;do # for all in the root 
        if [ -f "$i" ]; then # if a file exists
            echo "$i"
        elif [ -d "$i" ]; then # if a directroy exists
            file_count=$(ls "$i" | wc "-l" | tr -d ' ')
            if [[ $file_count == "3" ]]; then
                echo "******file_count is 3****"
                cleanData "$i" # call clean_data inside it (recursion)
            else
              rm -r "$i"
            fi   
        fi
    done 
}
cleanData $1 # e.g.: ./cleanData.sh .


echo "Finished 2_clean_jwst_data.sh"


#End of code