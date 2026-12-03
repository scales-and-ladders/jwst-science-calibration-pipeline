# Imaging Mode Data Calibration: Part 1 - Ramps to Slopes

# Call the entire calwebb_detector1 pipeline (https://jwst-pipeline.readthedocs.io/en/latest/jwst/pipeline/calwebb_detector1.html#calwebb-detector1) on the file. 
# The pipeline is a wrapper which will string together all of the appropriate steps in the proper order. 
# The final output from this call is an uncalibrated slope image which is ready to go into the Stage 2 pipeline. "Uncalibrated" in this case means that the data are in units of DN/sec. 
# In Stage 2 the flux calibration will be applied, at which point the data will be in physical units (e.g. MJy/str) and referred to as "calibrated".
# See [Figure 1](https://jwst-docs.stsci.edu/jwst-science-calibration-pipeline-overview/stages-of-jwst-data-processing/calwebb_detector1) on the calwebb_detector1 algorithm page for a map of which steps are performed on NIR data and which are used for MIRI data.


# Imports

import os
os.environ["CRDS_PATH"] = "./crds"
os.environ["CRDS_SERVER_URL"] = "https://jwst-crds.stsci.edu"

from jwst.datamodels import dqflags
from jwst.pipeline import calwebb_detector1
from jwst.dq_init import DQInitStep
from jwst.saturation import SaturationStep
from jwst.superbias import SuperBiasStep
from jwst.ipc import IPCStep                                                                                    
from jwst.refpix import RefPixStep                                                                
from jwst.linearity import LinearityStep
from jwst.persistence import PersistenceStep
from jwst.dark_current import DarkCurrentStep
from jwst.jump import JumpStep
from jwst.ramp_fitting import RampFitStep
from jwst import datamodels
import jwst
print(jwst.__version__)

import glob


# Output dir

output_dir = './'


# Input data

#uncal_file = glob.glob("*_uncal.fits")[0]
#persist_file = glob.glob("*_trapsfilled.fits")[0]

uncalf = []

for file in glob.glob("*_uncal.fits"):
    uncalf.append(file)

uncalf.sort()

uncalf



trapf = []

for file in glob.glob("*_trapsfilled.fits"):
    trapf.append(file)

trapf.sort()

trapf

def process():
    for i, j in zip(uncalf, trapf):
        #print(i, j)
        uncal_file = i
        persist_file = j
        print(uncal_file)
        print(persist_file)
        stage1_detector1(uncal_file, persist_file)


def stage1_detector1(uncal_file, persist_file):
    input_file_base = os.path.basename(uncal_file).replace('uncal.fits', '')


# Pipeline

    detector1 = calwebb_detector1.Detector1Pipeline()

    detector1.output_dir = output_dir
    detector1.save_results = True

    detector1.refpix.use_side_ref_pixels = True
    detector1.linearity.save_results = True
    detector1.jump.rejection_threshold = 6

# Specify the name of the trapsfilled file, which contains the state of the charge traps at the end of the preceding exposure
    detector1.persistence.input_trapsfilled = persist_file

    run_output = detector1.run(uncal_file)






if __name__ == "__main__":
    process()


#End of code
