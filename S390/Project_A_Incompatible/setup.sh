#!/usr/bin/env bash
python -m pip install --upgrade pip
pip install -r requirements.txt
# Install Playwright browsers
python -m playwright install
