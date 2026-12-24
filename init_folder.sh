#!/bin/bash

find notebooks -type d \
  -not -path '*/__pycache__*' \
  -not -path '*/.ipynb_checkpoints*' \
  -exec touch {}/__init__.py \;
