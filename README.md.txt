# What is this repository about
RuuviTag can export data in csv format. This small script reads all the files in one pandas dataframe and outputs min and max values for selected columns.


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

## Modify the DIRECTORY_IN (path to your Polar data export folder) and DIRECTORY_OUT (path to where you want converted files to appear in) in the .py file.

## Run script
```
python polar_to_gpx_converter_hack.py
```

## After this, install a GPS visualization software.
Recommendation: Viking, see links:
https://sourceforge.net/projects/viking/
https://viking-gps.github.io/

## Instructions for Viking:
File > Open > *select all tracks you want to visualize*
Then, right click Top Layer > New Layer > Map > *select map*
To see notes, click on a training session > Properties > Metadata.