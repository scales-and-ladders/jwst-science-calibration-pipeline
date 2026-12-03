# Imaging Mode Data Calibration: Part 2 - Calibrated Slope Images

# The Stage 2 pipeline (https://jwst-pipeline.readthedocs.io/en/stable/jwst/pipeline/calwebb_image2.html) applies instrumental corrections and calibrations to the slope images output from Stage 1. 
# This includes background subtraction, the creation of a full World Coordinate System (WCS) for the data, application of the flat field, and flux calibration.

# In addition to the steps above, the Stage 2 pipeline will also run the [resample](https://jwst-pipeline.readthedocs.io/en/stable/jwst/resample/main.html) step on the calibrated images, in order to remove the effects of instrument distortion. 
# This step outputs files with the suffix `*_i2d.fits*` that contain "rectified" images. However, these files are meant only for user examination of the data. It is the `*_cal.fits*` files that are passed on to Stage 3 of the pipeline.

 
# Imports
from pathlib import Path

import os
os.environ["CRDS_PATH"] = "./crds"
os.environ["CRDS_SERVER_URL"] = "https://jwst-crds.stsci.edu"

# The entire calwebb_image2 pipeline
from jwst.pipeline import calwebb_image2

# Individual steps that make up calwebb_image2
from jwst.background import BackgroundStep
from jwst.assign_wcs import AssignWcsStep
from jwst.flatfield import FlatFieldStep
from jwst.photom import PhotomStep
from jwst.resample import ResampleStep
from jwst import datamodels

import jwst
print(jwst.__version__)

import glob

import json


def setup(): 
    global uncalf, asn_stage2, output_dir
    # Output dir

    output_dir = './'


    # Input data

    # Get uncal file
    #uncal_file = glob.glob("*_uncal.fits")

    uncalf = []

    for file in glob.glob("*_uncal.fits"):
        uncalf.append(file)
        os.remove(file)
        Path(file).touch()


    uncalf.sort()

    uncalf


    #Get proposal ID and obs for ASN
    forasn = uncalf[0]
    proposal = forasn[0:7]
    obs = forasn[7:10]
    obs = "o" + obs
    forasn = proposal + "-" + obs

    # Get ASN files for stage 2
    asn_stage2 = []

    asn2 = forasn + '_*image2*_asn.json'

    for file in glob.glob(asn2):
        asn_stage2.append(file)


    ruf('*_linearity.fits')
    ruf('*_trapsfilled.fits')
    ruf('*_rateints.fits')

    return uncalf, asn_stage2, output_dir



def ruf(filergx):
    for file in glob.glob(filergx):
        print('removing'+filergx)
        os.remove(file)
        print('removing'+filergx)

def uncal(uncalf, asn_stage2):
    for i in uncalf:
        asn(i, asn_stage2)
      

def asn(uncalf, asn_stage2):
# Check which of ASN files is correct for stage 2
    for i in asn_stage2:
        with open(i) as f:
            d = json.load(f)
            f = d['products']
            for j in f:
                m = j['members']
                for k in m:
                    print(k['expname'])
                    rates = rateints_file = k['expname'].replace('rate.fits', 'uncal.fits')
                    print('rates', rates)
                    print('uncal', uncalf[0])
                    if rates == uncalf:
                        asn_file2 = i
                        print(asn_file2)
                        stage2_detector2(asn_file2)


def stage2_detector2(asn_file2):

# Open the file and load into json object
    asn_file = os.path.join(output_dir, asn_file2)

# Param is not needed
# image2_param_reffile = os.path.join(output_dir, 'image2_pipeline_params.asdf')


# Pipeline

# Create an instance of the pipeline class
    image2 = calwebb_image2.Image2Pipeline()

# Set some parameters that pertain to the entire pipeline
    image2.output_dir = output_dir
    image2.save_results = True

# Set some parameters that pertain to some of the individual steps
    image2.resample.pixfrac = 1.0    # this is the default. Set here as an example

# Call the run() method
    image2.run(asn_file)


if __name__ == "__main__":
    setup()
    uncal(uncalf, asn_stage2)


#End of code