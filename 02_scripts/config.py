from pathlib import Path
import os

# this is an initial setup to get started
# feel free to adjust

# project root will be determined by the location of this config file
PROJECT_DIR= Path(os.path.dirname(os.path.realpath(__file__))).parent
DATA_DIR = PROJECT_DIR / "01_data" # location of data files
SRC_DIR = PROJECT_DIR / "02_scripts" # location of scripts
RESULTS_DIR = PROJECT_DIR / "03_results" # locations of results
PUBL_DIR = PROJECT_DIR / "04_publication" # location of pdf/latex if needed

# data directories
ORIG_DIR = DATA_DIR / "01_orig" # Orignal data collected
EXTERNAL_DIR =  DATA_DIR / "02_external" # other outside / external data sources (01, and 02 can be combined)
INTERIM_DIR = DATA_DIR /"03_intermediate" # temporary and intermediate files and results
FINAL_DIR =  DATA_DIR / "04_final" # final data sets

# result direcoties
LOG_DIR = RESULTS_DIR / "01_log" # log files
TABLES_DIR = RESULTS_DIR / "02_tables" # table outputs
FIG_DIR = RESULTS_DIR / "03_figures" # figure outpus
