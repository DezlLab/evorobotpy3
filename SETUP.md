## Installation

### VEnv installation

Install the repo `git clone link`.

Automatic install `./setup.sh` this does the following steps.

> Manual:
For this repo currently `python3.11` is needed
<br><br>
Then setup the venv. `python3.11 -m venv env`, it was tested with python3.11 (other versions might have issues).
<br><br>
Install external tools needed `python3.11-dev gcc g++ libgsl-dev swig`
<br><br>
Install python packages
`pip install -r requirements.txt
pip install -e . -e ./evorobotpy-envs`


## Tested setup
Ubuntu