#!/usr/bin/env bash
set -euo pipefail
python3 world_model.py
pdflatex -interaction=nonstopmode world_ending_three_seconds.tex
pdflatex -interaction=nonstopmode world_ending_three_seconds.tex
