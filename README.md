# SDG Global Development Tracker

[![Live App](https://img.shields.io/badge/Live_App-Shiny.io-3b82f6)](https://cmstats.shinyapps.io/sdg_analysis1/)
[![Python](https://img.shields.io/badge/Python-3.10-3776AB)](https://www.python.org/)

## Overview
Interactive dashboard analyzing SDG progress for all 193 UN member states. ARIMA-based forecasting.

## Features
- 193 countries coverage
- ARIMA time-series forecasting
- Cross-country comparison tools

## Files
- `dash_app.py` - Main Dash application
- `requirements.txt` - Python dependencies
- `SDG_cleaned.csv` - Processed dataset

## Local Setup
```bash
pip install -r requirements.txt
python dash_app.py
