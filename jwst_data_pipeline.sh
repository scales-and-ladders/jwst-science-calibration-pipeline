#!/bin/bash

# JWST Data Pipeline

#e.g. bash jwst_data_pipeline.sh 01245

echo "Starting jwst_data_pipeline.sh ..."

#pip list

echo "1_get_jwst_data.sh starting..."
bash ./1_get_jwst_data.sh $1
echo "1_get_jwst_data.sh complete."

echo "2_clean_jwst_data.sh starting..."
bash ./2_clean_jwst_data.sh $PWD/mastDownload/JWST
echo "2_clean_jwst_data.sh complete."

echo "3_arrange_jwst_data.sh starting..."
bash ./3_arrange_jwst_data.sh $PWD/mastDownload/JWST
echo "3_arrange_jwst_data.sh complete."

echo "4_copy_jwst_pipelinecode.sh starting..."
bash ./4_copy_jwst_pipelinecode.sh $PWD/mastDownload/JWST
echo "4_copy_jwst_pipelinecode.sh complete."

echo "5_generate_jwst_asn.sh starting..."
bash ./5_generate_jwst_asn.sh $PWD/mastDownload/JWST
echo "5_generate_jwst_asn.sh complete."

echo "6_call_jwst_pipeline.sh starting..."
bash ./6_call_jwst_pipeline.sh $PWD/mastDownload/JWST
echo "6_call_jwst_pipeline.sh complete."

# echo "7_bucket_jwst_data.sh starting..."
# bash ./7_bucket_jwst_data.sh $PWD/mastDownload/JWST
# echo "7_bucket_jwst_data.sh complete."

echo "8_show_jwst_images.sh starting..."
bash ./8_show_jwst_images.sh $PWD/mastDownload/JWST $PWD
echo "8_show_jwst_images.sh complete."

# echo "Step 9 email-jwst-image.py starting..."
# python3 ./email-jwst-images.py
# echo "Step 9 email-jwst-image.py complete."

echo "Finished jwst_data_pipeline.sh."


#End of code