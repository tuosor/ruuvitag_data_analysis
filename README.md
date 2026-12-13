# What is this repository about
RuuviTag can export data in csv format. This small script reads all the files in one pandas dataframe and outputs min and max values for selected columns.
Implemented on Python version 3.11.3, on 64-bit Windows 10.


## First, fire up your cmd.
Change to your directory (replace *your directory here* below) and create virtual environment.
```
cd *your directory here*
python -m venv venv
.\venv\Scripts\activate
```

## Install requirements
```
pip install -r requirements.txt
```

## Modify the "data_folder_path" value in the Python script to where you placed to RuuviTag csv files

## Run script
```
python ruuvitag_analysis.py
```

## DONE
