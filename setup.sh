#!/bin/bash

##best practice (very pedantic) for stop on fail and run from everywhere e.g. evropy3/setup.sh also works
set -euo pipefail
cd "$(dirname "$0")"

echo "setup.sh :: os deps py3.11 etc."
sudo apt-get update
sudo apt-get install -y software-properties-common
sudo add-apt-repository -y ppa:deadsnakes/ppa
sudo apt-get update
sudo apt-get install -y python3.11 python3.11-venv python3.11-dev \
    gcc g++ libgsl-dev swig \
    libopenmpi-dev openmpi-bin

echo "setup.sh :: venv"
python3.11 -m venv env
source env/bin/activate

echo "setup.sh :: python packages"
pip install --upgrade pip
pip install -r requirements.txt
pip install -e . -e ./evorobotpy-envs

echo "setup.sh :: build net cython lib"
cd lib
../env/bin/python setupevonet.py build_ext --inplace
cp net*.so ../bin
cd ..

echo "setup.sh :: done"