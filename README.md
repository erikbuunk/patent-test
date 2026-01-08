# dataroom-python

This Python framework is based on the original Stata setup for the Dataroom.

## Instructions

You can clone this project by clicking on the `Use this template` button on the top right.

You do not have to fit your project exactly to this structure. Use it as a starting point. After cloning you can adjust everything to your liking (remove/add scripts/directories).

## Directory structure on X

`X:\Dataroom\` followed by a folder per doctoral student in the format"

```
<year>_<username>
```

For example: `2021_buue`

Then a replicable folder for every chapter:

```
<year>_<username>_Ch<n>_<name>
```

For example: `2021_buue_Ch1_Dataroom`

# Installation

- Optional: create a virtual or conda environment and activate this environment
- `pip install -r requirements.txt` to install the libraries

# Running the project

In the `02_scripts` directory you should edit `config.py`.

If you use credentials for databases or API calls make sure it is not stored on Github or any other public location. Add the file to `.gitignore`

Start the code:

```bash
cd 02_scripts
python main.py
```
