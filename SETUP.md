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
This was tested on `Pop!_OS 22.04` and `ubuntu 25.04`

## Commands used
Train a policy here the added `es_ant.ini` example is used, train the policy via this command `mkdir _ant` then `python bin/es.py -f es_ant.ini -o _ant`

First move into the policy folder e.g. `cd /_ant`,oad a trained robot `python bin/es.py -f es_ant.ini -s 1 -p -g bestgS1.npy -o _ant
`