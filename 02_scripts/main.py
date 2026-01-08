# File: main.py
# Purpose: Main file to define general settings and
#          to run python-files
# Author:
# First version:
# Current version:

# OVERVIEW
#   This script generates tables and figures for the paper:
#       <PROJECT> <AUTHOR>

#   All raw data are stored in /01_data/01_orig
#   All tables are outputted to /03_results/02_tables
#   All figures are outputted to /03_results/03_figures

# SOFTWARE REQUIREMENTS
#   Analyses run on ... using Python version ... and ....

# TO PERFORM A CLEAN RUN, DELETE THE FOLLOWING TWO FOLDERS:
#   /03_processed
#   /04_results
#   ...
# Or use the clean.bat Batch script

# Ideally the project should run when clone to some other location
# outside X:\Dataroom

# Import libraries
import os
import logging
import platform
from pathlib import Path

# import config variables
from config import PROJECT_DIR, DATA_DIR, SRC_DIR, RESULTS_DIR,PUBL_DIR, ORIG_DIR, EXTERNAL_DIR, INTERIM_DIR, FINAL_DIR, LOG_DIR, TABLES_DIR, FIG_DIR

# Import scripts to execute
from process_raw_data import process_raw_data
from clean_data import clean_data
from regressions import regressions
from make_tables_figures import make_tables_and_figures


def check_initial_directories():
    """Do the initital check for directories so we can start the log file"""
    for p in [DATA_DIR, SRC_DIR, RESULTS_DIR,PUBL_DIR, ORIG_DIR, EXTERNAL_DIR, INTERIM_DIR, FINAL_DIR, LOG_DIR, TABLES_DIR, FIG_DIR]:
        if not os.path.exists(p):
            os.makedirs(p, exist_ok=True)

def start_logfile():
    """ Set up the logfile"""

    log_file = LOG_DIR / 'dataroom.log'
    # settings for log file. Log file will be overwritten
    logging.basicConfig(filename=log_file,
                        format='%(asctime)s %(levelname)s: %(message)s',
                        datefmt='%Y-%m-%d %H:%M:%S',
                        level=logging.INFO,
                        filemode="w")
    logging.info('Started')


def show_stats():
    """Show statistics of the environment"""

    logging.info(f"Python version:   {platform.python_version()}")
    logging.info(f"Machine Type:     {platform.machine()}")
    logging.info(f"Architecture:     {platform.architecture()[0]}")
    logging.info(f"Processor:        {platform.processor()}")
    logging.info(f"OS:               {platform.system()}")
    logging.info(f"Node:             {platform.node()}")
    logging.info(f"Project location: {PROJECT_DIR}")


def main():
    # initialization
    check_initial_directories()
    start_logfile()
    show_stats()

    # run scripts
    process_raw_data()
    clean_data()
    regressions()
    make_tables_and_figures()

    logging.info('Finished')


if __name__ == '__main__':
    main()
