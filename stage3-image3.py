
# Imaging Mode Data Calibration: Part 3 - Observation Level Calibrations

# The [Stage 3 pipeline](https://jwst-pipeline.readthedocs.io/en/stable/jwst/pipeline/calwebb_image3.html) takes one or more calibrated slope images (`*_cal.fits` files) and combines them into a final mosaic image. 
# It then creates a source catalog from this mosaic. Several steps are performed in order to prepare the data for the mosaic creation. 
# These steps largely mirror what is done by [DrizzlePac](https://www.stsci.edu/scientific-community/software/drizzlepac.html) software when working with HST data. 

# First, using common sources found across the input images, the WCS of each image is refined. Background levels are then matched across the inputs. 
#Spurious sources (e.g. cosmic rays that were not flagged in the `jump` step during Stage 1 processing) are removed by comparing each individual input image to a median image. 
# The indivudal images are combined into a single mosaic image. A source catalog is created based on the mosaic image. 
# And finally, the individual exposures are updated using the information from the preceding steps. 
# New versions of the individual calibrated slope images (`*_cal.fits` files) are produced that contain matched backgrounds, flagged spurious sources, and improved WCS objects. 
# Also, updated [resampled](https://jwst-pipeline.readthedocs.io/en/stable/jwst/resample/main.html) images (`_i2d.fits` files) are created which all contain the final undistorted sky projection that is present in the mosaic image.


# Imports
from pathlib import Path

import os
os.environ["CRDS_PATH"] = "./crds"
os.environ["CRDS_SERVER_URL"] = "https://jwst-crds.stsci.edu"

# The entire calwebb_image3 pipeline
from jwst.pipeline import calwebb_image3

# Individual steps that make up calwebb_image3
from jwst.tweakreg import TweakRegStep
from jwst.skymatch import SkyMatchStep
from jwst.outlier_detection import OutlierDetectionStep
from jwst.resample import ResampleStep
from jwst.source_catalog import SourceCatalogStep
from jwst import datamodels
from jwst.associations import asn_from_list
from jwst.associations.lib.rules_level3_base import DMS_Level3_Base

import jwst
print(jwst.__version__)
print(dir(jwst.pipeline.Image3Pipeline))

import json
import glob


def setup():
    global funcalo, funcalf, funcallo, funcallf, output_dir
    # Output dir

    output_dir = './'


    # Inputs

    #Get uncal file
    uncal = glob.glob("*_uncal.fits")

    long='long_uncal.fits'
    uncal_lf=[]
    uncal_f=[]

    for i in uncal:  # iterating on a copy since removing will mess things up
        if long in i:
            uncal_lf.append(i)
        else:
            uncal_f.append(i)



    funcalo=[]
    funcalf=[]
    for i in uncal_f:
        if i[14:19] not in funcalo:
            funcalo.append(i[14:19])
            funcalf.append(i)

    print(funcalo)
    print(funcalf)


    funcallo=[]
    funcallf=[]
    for i in uncal_lf:
        if i[14:19] not in funcallo:
            funcallo.append(i[14:19])
            funcallf.append(i)

    print(funcallo)
    print(funcallf)

    ruf('*_i2d.fits')
    ruf('*_rate.fits')
    
    return funcalo, funcalf, funcallo, funcallf, output_dir


def ruf(filergx):
    for file in glob.glob(filergx):
        os.remove(file)


def iterate_uncals(ito):
  for i in ito:
      uncal_file=i
      print(uncal_file)
      print('stage3......................')
      stage3(uncal_file)


def stage3(uncal_file):
    #Get proposal ID and obs for ASN
    forasn = uncal_file
    proposal = forasn[0:7]
    obs = forasn[7:10]
    obs = "o" + obs
    forasn = proposal + "-" + obs

    #Get ASN files for stage 3
    asn_stage3 = []

    asn3 = forasn + '_*image3*_asn.json'
    
    print(asn3)

    for file in glob.glob(asn3):
        asn_stage3.append(file)

    print(asn_stage3)


    #Check which of ASN files is correct for stage 3
    for i in asn_stage3:
        with open(i) as f:
            d = json.load(f)
            f = d['products']
            for j in f:
                m = j['members']
                for k in m:
                    print(k['expname'])
                    rates = rateints_file = k['expname'].replace('cal.fits', 'uncal.fits')
                    print('rates', rates)
                    print('uncal', uncal_file)
                    asn_file3=''
                    if rates == uncal_file:
                        asn_file3 = i
                        print(asn_file3)
                        print('mmmmmmaaaattttcccchhh')
                        pipeline(asn_file3)

    
def pipeline(asn_file3):
    # Open the file and load into json object
    asn_file = os.path.join(output_dir, asn_file3)
    print('ppppppiiipeeeeee')


    # Pipeline

    # Create an instance of the pipeline class
    image3 = calwebb_image3.Image3Pipeline()

    # Set some parameters that pertain to the entire pipeline
    image3.output_dir = output_dir
    image3.save_results = True

    # Set some parameters that pertain to some of the individual steps
    image3.tweakreg.snr_threshold = 10.0  # 5.0 is the default
    image3.tweakreg.kernel_fwhm = 2.302  # 2.5 is the default
    image3.tweakreg.brightest = 20  # 100 is the default
    image3.source_catalog.kernel_fwhm = 2.302  # pixels
    image3.source_catalog.snr_threshold = 10.

    # Call the run() method
    image3.run(asn_file)





if __name__ == "__main__":
    #stage3(uncal_long_file)
    #stage3(uncal_file)
    setup()
    iterate_uncals(funcallf)
    iterate_uncals(funcalf)

# End of code