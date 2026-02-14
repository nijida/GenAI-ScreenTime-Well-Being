# GenAI Well-Being

A smart screen time analysis system that uses AI to generate personalized digital wellness insights and reduction strategies based on your actual usage data.

## Overview

GenAI Well-Being analyzes your daily screen time patterns and creates actionable reduction plans. By processing Digital Wellbeing screenshots, it identifies critical usage windows, social media trends, and provides evidence-based recommendations to improve your digital wellness.

## Features

- **Automated Data Extraction** – Extracts screen time metrics from Digital Wellbeing screenshots
- **AI-Powered Analysis** – Uses GPT-5 to generate personalized insights and patterns
- **Contextual Understanding** – Incorporates your personal to-do list and schedule for realistic recommendations
- **Actionable Reports** – Generates three detailed output documents:
  - Analysis results with key insights
  - Data extraction reference
  - Screen time reduction plan with prioritized action items

## How It Works

The system uses a three-phase pipeline:

1. **Phase 1: Extraction** – Processes screenshots and extracts raw metrics (daily totals, hourly breakdown, app-specific usage)
2. **Phase 2: Analysis** – Identifies patterns, critical time windows, and sleep impacts
3. **Phase 3: Reporting** – Generates structured reports and actionable recommendations

## Project Structure
├── analyze_wellbeing.py # Main pipeline script
├── screen_time_raw_data.json # Extracted screen time metrics
├── analysis_results.json # AI-generated insights and recommendations
├── SCREEN_TIME_REDUCTION_PLAN.md # Action items and strategies
├── SCREEN_TIME_DATA_EXTRACTION.md # Data reference guide
├── PROCESS_FLOW.md # Pipeline documentation
└── TODO_LIST.txt # Personal schedule and wellness goals


## Getting Started

1. Export Digital Wellbeing screenshots from your phone
2. Update the `screen_time_folder` path in `analyze_wellbeing.py`
3. Run the analysis pipeline:
   ```bash
   python analyze_wellbeing.py
4. Review the generated reports to understand your screen time patterns
5. Follow the reduction plan for improved digital wellness
   
## Requirements
Python 3.x
OpenAI API access (GPT-5)
Digital Wellbeing screenshots from your Android device
Output
The system generates three key documents:

analysis_results.json – Structured data with insights, patterns, and recommendations
SCREEN_TIME_REDUCTION_PLAN.md – Prioritized action items with specific strategies
SCREEN_TIME_DATA_EXTRACTION.md – Reference data from extracted metrics
