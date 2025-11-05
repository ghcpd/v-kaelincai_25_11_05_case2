#!/usr/bin/env bash
python -m pip install -r Project_A_Incompatible/requirements.txt
python -m pip install -r Project_B_Fixed/requirements.txt
python -m playwright install
