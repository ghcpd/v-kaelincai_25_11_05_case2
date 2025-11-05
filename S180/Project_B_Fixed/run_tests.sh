#!/usr/bin/env bash
set -e
python -m pip install -r requirements.txt
python tests/test_post_compat.py
