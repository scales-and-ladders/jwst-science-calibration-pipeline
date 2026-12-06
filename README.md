![James Webb Space Telescope](images/mast-processed-collage.png)

Some of the JWST science images produced during the project: Southern Ring Nebula, Pillars of Creation, Deep Field, Cartwheel Galaxy, Carina Nebula, and Saturn. 


# JWST Science Calibration Pipeline

**UNOFFICIAL** personal repo on JWST science data calibration pipeline. It is not affiliated in any way with JWST, NASA, ESA, or CSA. It was developed as part of a collaborative IBM engineering project, but is not an official publication.

## About the Project

In 2023, we were a team of IBMers from the DevSecOps Practice who spent a year, outside consultancy hours, exploring the James Webb Space Telescope (JWST) Science Calibration Pipeline.

The project brought together DevOps, cloud infrastructure and data processing. The aim was to demonstrate how DevOps practices and IBM Cloud infrastructure could support the processing of publicly available JWST data.

It was an IBM technical exploration and learning exercise, rather than a client delivery.

## My Involvement

My involvement focused on the Python and data-processing side of the project.

I worked on retrieving JWST data, understanding the FITS files and processing them through the different stages of the Science Calibration Pipeline to produce science images.

This involved using Python, Astroquery and the publicly available JWST pipeline software to retrieve, process and examine the data and its outputs.

It was a real learning experience, involving plenty of investigation, experimentation and trial and error along the way!

## The Team

The project team was:

- Sian Brannan (Team Lead)
- Jasmine Chan
- Chris Cooke (Team Sponsor)
- Fiona Gilbert
- Purnima Kalisetty
- James Knight
- Joshua Rose

On 6 December 2023, we presented our results to the DevSecOps Practice at York Road, London.

## The Presentation

The presentation documents the work carried out during the project, from retrieving the original JWST data through to producing the final science images.

The DevOps and infrastructure sections have been omitted from this publication, as it focuses specifically on the data-processing side of the project.

It covers the three stages of the Science Calibration Pipeline, the Python processing, intermediate outputs, data volumes and examples of the resulting images.

[View the JWST Science Calibration Pipeline presentation](presentation/JWST_Science_Calibration_Pipeline_Presentation.pdf)

## Repository Contents

The repository contains the original shell scripts and Python code used for data retrieval, processing and visualisation.

### Environment Setup

| Script | Purpose |
|---|---|
| `jwst-startup.sh` | Installs and configures Anaconda and creates the Python environment required by the project, including the JWST pipeline and JDAViz. |

### Main Pipeline Script

| Script | Purpose |
|---|---|
| `jwst_data_pipeline.sh` | Main entry point. Accepts a JWST proposal ID and coordinates the workflow, calling the data retrieval, data preparation and processing scripts, followed by image visualisation. The IBM Cloud bucket and email steps are commented out. |

### Workflow Bash Scripts

| Script | Purpose |
|---|---|
| `1_get_jwst_data.sh` | Activates the Conda environment and runs `get_jwst_data.py`, passing the proposal ID as an argument. |
| `2_clean_jwst_data.sh` | Checks the downloaded data directories for the expected `uncal`, `trapsfilled` and `pool` files. Directories that do not contain exactly the expected three entries are removed. |
| `3_arrange_jwst_data.sh` | Checks the downloaded observation directories and uses the observation information in the directory structure to organise and move files into the project folder structure. |
| `4_copy_jwst_pipelinecode.sh` | Copies the Stage 1, Stage 2 and Stage 3 Python processing scripts into the relevant data directories. |
| `5_generate_jwst_asn.sh` | Activates the Conda environment, generates JWST association JSON files from the pool CSV files in the first data directory, and copies the generated association files into the remaining directories. These files group exposures together for processing. |
| `6_call_jwst_pipeline.sh` | Activates the Conda environment and loops through the observation directories, copying the CRDS reference files from the first directory into subsequent directories before calling the Stage 1, Stage 2 and Stage 3 Python scripts in sequence. |
| `8_show_jwst_images.sh` | Activates the Conda environment, loops through the observation directories and calls `show-jwst-images.py` to generate HTML reports of the processed images. |

The IBM Cloud bucket script used by the original project has not been included in this repository.

### Python Scripts

| Script | Purpose |
|---|---|
| `get_jwst_data.py` | Uses Astroquery to query the MAST archive for JWST NIRCam imaging observations matching a proposal ID. Filters the returned products for UNCAL files and downloads them. |
| `stage1-detector1.py` | Runs the JWST `Detector1Pipeline` from `calwebb_detector1` to process the uncalibrated detector data. Uses the corresponding persistence data and produces rate products. |
| `stage2-image2.py` | Runs the JWST `Image2Pipeline` from `calwebb_image2` to apply instrument-mode calibrations to the observations. |
| `stage3-image3.py` | Runs the JWST `Image3Pipeline` from `calwebb_image3` to align and combine calibrated observations, producing final science images, source catalogues and segmentation maps. |
| `show-jwst-images.py` | Uses Astropy and Matplotlib to display the final science images, segmentation maps and source catalogues. Generates HTML reports containing embedded images and catalogue information. |

## How to Run

The original project used a Conda environment called `jwst-data-calibration`, together with the relevant JWST pipeline software and reference files.

The main script accepts a JWST proposal ID:

```bash
bash jwst_data_pipeline.sh 01245
```

For example, `01245` retrieves data for Didymos.

**Important:** In this archived version, the bucket and email steps have been commented out in the main script.

## Disclaimer

This repository preserves code from the 2023 project.

The scripts have been kept in their original form, with some project-specific details removed, rather than rewritten or refactored. They have not been comprehensively tested against current versions of the JWST software. The repository includes the original environment setup script, although the environment and dependencies may need updating before the scripts can be run.

The code was written to facilitate a trial-and-error approach. With the benefit of having completed the project, I can see that, if I were doing it again, it could be written more efficiently and productionised, with better error handling and other improvements.

The purpose of this repository is to document the work, share what I learned and provide an insight into the process of retrieving and processing JWST data.

## Acknowledgements

A big thank you to everyone in the Cookie's Tech Tips 2023 team for their support and contributions throughout the project, including the DevOps and infrastructure work, automation and image enhancement. All these contributions played an important part in bringing the project together.

Special thanks to Sian Brannan and Chris Cooke for the original idea and for driving the project forward. Thanks also to Chris for his sponsorship and securing the funding that supported the work.

Finally, thanks to the JWST Helpdesk for their patience in answering all my questions and helping me work through the challenges of processing the data.