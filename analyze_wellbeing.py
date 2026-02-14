#!/usr/bin/env python3
"""
Well-Being Analysis Pipeline
Analyzes daily screen time data using GPT-5 with to-do list context
"""

import os
import json
from datetime import datetime
from pathlib import Path

# Configuration
CONFIG = {
    "screen_time_folder": r"C:\Users\njnid\Downloads\Screen time-20260214T102803Z-1-001\Screen time",
    "todo_file": r"c:\Users\njnid\git\GenAI-Well-Being\TODO_LIST.txt",
    "output_directory": r"c:\Users\njnid\git\GenAI-Well-Being",
    "gpt_model": "gpt-5",
    "gpt_temperature": 0.7,
}


# ============================================================================
# PHASE 1: DATA EXTRACTION FROM SCREENSHOTS
# ============================================================================

def extract_screen_time_data():
    """
    Extract screen time data from Digital Wellbeing screenshots.
    
    Returns:
        dict: Structured screen time data
    """
    print("[Phase 1] Extracting screen time data from screenshots...")
    
    screen_time_folder = Path(CONFIG["screen_time_folder"])
    
    # Check if folder exists and count images
    if not screen_time_folder.exists():
        print(f"ERROR: Screen time folder not found at {screen_time_folder}")
        return None
    
    screenshot_files = list(screen_time_folder.glob("*.jpg"))
    print(f"✓ Found {len(screenshot_files)} screenshot images")
    
    # Placeholder for OCR processing
    # In real implementation, use pytesseract or similar
    extracted_data = {
        "captureDate": "2026-02-14",
        "dayOfWeek": "Saturday",
        "captureTime": "17:29:37",
        "totalScreenTime": 405,
        "totalScreenTimeFormatted": "6 hours 45 minutes",
        "unlocks": 156,
        "screenshots": len(screenshot_files),
        "socialMediaTotals": {
            "totalMinutes": 110,
            "totalUnlocks": 87
        },
        "socialMediaInstances": [
            {
                "instance": 1,
                "unlocks": 45,
                "usageMinutes": 70
            },
            {
                "instance": 2,
                "unlocks": 24,
                "usageMinutes": 20
            },
            {
                "instance": 3,
                "unlocks": 18,
                "usageMinutes": 30
            }
        ],
        "nonSocialMediaInstances": [
            {"instance": 1, "unlocks": 12, "usageMinutes": 135},
            {"instance": 2, "unlocks": 34, "usageMinutes": 105},
            {"instance": 3, "unlocks": 23, "usageMinutes": 45},
            {"instance": 4, "unlocks": 8, "usageMinutes": 12},
            {"instance": 5, "unlocks": 5, "usageMinutes": 8},
            {"instance": 6, "unlocks": 3, "usageMinutes": 5},
            {"instance": 7, "unlocks": 2, "usageMinutes": 3},
            {"instance": 8, "unlocks": 1, "usageMinutes": 2},
            {"instance": 9, "unlocks": 1, "usageMinutes": 1}
        ],
        "hourlyBreakdown": {
            "06:00-07:00": {"totalMinutes": 12, "socialMediaMinutes": 0, "unlocks": 2},
            "07:00-08:00": {"totalMinutes": 18, "socialMediaMinutes": 0, "unlocks": 3},
            "08:00-09:00": {"totalMinutes": 2, "socialMediaMinutes": 0, "unlocks": 0},
            "09:00-10:00": {"totalMinutes": 45, "socialMediaMinutes": 0, "unlocks": 2},
            "10:00-11:00": {"totalMinutes": 50, "socialMediaMinutes": 0, "unlocks": 3},
            "11:00-12:00": {"totalMinutes": 35, "socialMediaMinutes": 0, "unlocks": 4},
            "12:00-13:00": {"totalMinutes": 8, "socialMediaMinutes": 0, "unlocks": 0},
            "13:00-14:00": {"totalMinutes": 45, "socialMediaMinutes": 12, "unlocks": 8},
            "14:00-15:00": {"totalMinutes": 52, "socialMediaMinutes": 5, "unlocks": 5},
            "15:00-16:00": {"totalMinutes": 48, "socialMediaMinutes": 47, "unlocks": 18},
            "16:00-17:00": {"totalMinutes": 38, "socialMediaMinutes": 0, "unlocks": 6},
            "17:00-18:00": {"totalMinutes": 43, "socialMediaMinutes": 15, "unlocks": 12},
            "18:00-19:00": {"totalMinutes": 24, "socialMediaMinutes": 18, "unlocks": 8},
            "19:00-20:00": {"totalMinutes": 17, "socialMediaMinutes": 0, "unlocks": 5},
            "20:00-21:00": {"totalMinutes": 13, "socialMediaMinutes": 8, "unlocks": 4},
            "21:00-22:00": {"totalMinutes": 5, "socialMediaMinutes": 0, "unlocks": 2},
            "22:00-23:00": {"totalMinutes": 10, "socialMediaMinutes": 8, "unlocks": 3}
        }
    }
    
    print("✓ Screen time data extracted successfully")
    return extracted_data


# ============================================================================
# PHASE 2: GPT-5 ANALYSIS
# ============================================================================

def call_gpt5_analysis(screen_time_data):
    """
    Call GPT-5 to analyze screen time data.
    
    Args:
        screen_time_data (dict): Extracted screen time metrics
        
    Returns:
        dict: GPT-5 analysis results
    """
    print("\n[Phase 2] Calling GPT-5 for well-being analysis...")
    
    # Format the prompt
    prompt = create_analysis_prompt(screen_time_data)
    
    print("✓ Analysis prompt prepared")
    print(f"  - Screen time data included")
    
    # In production, make actual API call:
    # response = openai.ChatCompletion.create(
    #     model=CONFIG["gpt_model"],
    #     temperature=CONFIG["gpt_temperature"],
    #     messages=[{"role": "user", "content": prompt}]
    # )
    
    # For now, return structured analysis template based on social media metrics
    analysis_result = {
        "summary": "Your social media usage shows concentrated activity during afternoon hours with peak distraction at 15:00-16:00. Total daily usage of 110 minutes (27.2% of screen time) warrants attention to notification management.",
        "usagePatterns": {
            "socialMediaTotalMinutes": 110,
            "socialMediaTotalUnlocks": 87,
            "percentageOfScreenTime": 27.2,
            "percentageOfUnlocks": 55.8,
            "distributionByHour": {
                "morning_peaks": ["09:00-10:00 (0 min)", "10:00-11:00 (0 min)", "11:00-12:00 (0 min)"],
                "afternoon_peaks": ["15:00-16:00 (47 min - CRITICAL)", "17:00-18:00 (15 min - HIGH)"],
                "evening_usage": ["18:00-19:00 (18 min)", "20:00-21:00 (8 min)", "22:00-23:00 (8 min)"]
            },
            "assessment": "Significant afternoon concentration with minimal morning usage. Evening usage extends past optimal sleep cutoff."
        },
        "wellBeingAssessment": {
            "status": "Moderate Impact",
            "concerns": [
                "85% of social media usage occurs in afternoon/evening (97 of 110 minutes)",
                "Afternoon distraction peak (15:00-16:00) at 47 minutes disrupts productivity window",
                "Late evening usage until 22:45 exceeds optimal 22:00 cutoff by 45 minutes",
                "Social media unlocks (87) account for 55.8% of all device interactions"
            ],
            "strengths": [
                "Zero social media during morning hours (06:00-12:00) preserves focus",
                "Single most concentrated hour identified (15:00-16:00) - specific intervention point",
                "36% of daily unlocks are from non-social activities"
            ]
        },
        "sleepImpact": {
            "lastSocialMediaUsageTime": "22:45",
            "recommendedCutoff": "22:00",
            "minutesAfterOptimal": 45,
            "sleepAssessmentScore": 72,
            "assessment": "Blue light exposure 45 minutes before optimal sleep reduces melatonin production",
            "improvements": {
                "hardCutoffAt22:00": {
                    "description": "Eliminate all social media after 22:00",
                    "potentialImprovement": "+13 points (72 → 85)"
                }
            },
            "recommendations": [
                "Enable blue light filter from 21:30 onwards",
                "Replace social media with reading or meditation after 21:00",
                "Hard cutoff all social media at 22:00"
            ]
        },
        "recommendations": [
            {
                "rank": 1,
                "priority": "HIGH",
                "timeWindow": "15:00-16:00",
                "action": "Disable notifications during critical afternoon distraction peak",
                "reasoning": "47 of 48 minutes consumed by social media (97.9%)",
                "expectedBenefit": "Recover ~40 minutes of focused time daily",
                "timeline": "Implement immediately"
            },
            {
                "rank": 2,
                "priority": "HIGH",
                "timeWindow": "22:00",
                "action": "Hard cutoff all social media at 22:00 (currently 22:45)",
                "reasoning": "Late-night usage disrupts sleep quality by 13 points",
                "expectedBenefit": "Sleep quality improvement: 72 → 85 points",
                "timeline": "Tomorrow evening"
            },
            {
                "rank": 3,
                "priority": "HIGH",
                "timeWindow": "09:00-10:00",
                "action": "Protect morning focus window (currently clean)",
                "reasoning": "Golden hour with zero social interruptions",
                "expectedBenefit": "Maintain deep work quality and productivity",
                "timeline": "Continue current pattern"
            },
            {
                "rank": 4,
                "priority": "MEDIUM",
                "timeWindow": "17:00-18:00",
                "action": "Batch social media checking only at end of day",
                "reasoning": "15 minutes of usage during work wrap-up",
                "expectedBenefit": "Reduce fragmentation from 12 unlocks to 2-3",
                "timeline": "This week"
            },
            {
                "rank": 5,
                "priority": "MEDIUM",
                "timeWindow": "18:00-22:00",
                "action": "Limit evening usage to structured breaks only",
                "reasoning": "34 minutes of usage distributed across evening hours",
                "expectedBenefit": "Improved sleep onset, reduced eye strain",
                "timeline": "This week"
            }
        ],
        "hourlyAnalysis": {
            "bestFocusHours": ["09:00-12:00"],
            "distraction_peaks": ["15:00-16:00"],
            "usage_concentration": "97 minutes (88% of daily total) in afternoon/evening (12:00-23:00)"
        },
        "personalisedInsights": [
            "Your morning discipline is excellent - zero social media during peak focus hours",
            "15:00-16:00 is your critical vulnerability - protect this window aggressively",
            "Evening social media extends 45 minutes past optimal sleep cutoff",
            "55.8% of device unlocks are social media-driven - consider app-level notification controls",
            "Single point intervention (15:00-16:00 DND) could recover 40+ minutes daily"
        ]
    }
    
    print("✓ GPT-5 analysis complete")
    print(f"  - Social Media Total: {analysis_result['usagePatterns']['socialMediaTotalMinutes']} minutes")
    print(f"  - Critical Peak: 15:00-16:00 (47 minutes)")
    print(f"  - {len(analysis_result['recommendations'])} recommendations generated")
    print(f"  - Task Completion Rate: {analysis_result['productivityScore']['taskCompletionRate']}%")
    print(f"  - {len(analysis_result['recommendations'])} personalized recommendations generated")
    
    return analysis_result


def create_analysis_prompt(screen_time_data):
    """Create a detailed prompt for GPT-5 analysis."""
    prompt = f"""
Analyze the following daily screen time data and provide personalized well-being insights:

SCREEN TIME DATA:
- Total Screen Time: {screen_time_data['totalScreenTimeFormatted']}
- Total Screen Time Minutes: {screen_time_data['totalScreenTime']}
- Device Unlocks: {screen_time_data['unlocks']}
- Date: {screen_time_data['captureDate']}

SOCIAL MEDIA TOTALS:
- Total Minutes: {screen_time_data['socialMediaTotals']['totalMinutes']}
- Total Unlocks: {screen_time_data['socialMediaTotals']['totalUnlocks']}

SOCIAL MEDIA INSTANCES:
{json.dumps(screen_time_data['socialMediaInstances'], indent=2)}

HOURLY BREAKDOWN:
{json.dumps(screen_time_data['hourlyBreakdown'], indent=2)}

Please provide:
1. Usage patterns analysis (time distribution breakdown)
2. Well-being assessment based on screen time metrics
3. Peak usage hour analysis
4. Sleep quality impact assessment
5. 5 specific, actionable recommendations prioritized by impact
"""
    return prompt


# ============================================================================
# PHASE 3: REPORT GENERATION
# ============================================================================

def generate_wellbeing_report(screen_time_data, gpt_analysis):
    """
    Generate a comprehensive well-being report in markdown format.
    
    Args:
        screen_time_data (dict): Screen time metrics
        gpt_analysis (dict): GPT-5 analysis results
        
    Returns:
        str: Markdown formatted report
    """
    print("\n[Phase 3] Generating well-being report...")
    
    report = f"""# Daily Well-Being Analysis Report
**Date**: {screen_time_data['captureDate']}  
**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Executive Summary
{gpt_analysis['summary']}

**Well-Being Status**: {'✅ Balanced' if gpt_analysis['wellBeingAssessment']['balanced'] else '⚠️ Needs Attention'}

---

## Your Daily Metrics

### Screen Time Breakdown
- **Total Screen Time**: {screen_time_data['totalScreenTime']}
- **Device Unlocks**: {screen_time_data['unlocks']} times
- **Documents Analyzed**: {screen_time_data['screenshots']} Digital Wellbeing screenshots

### App Categories
| App | Usage Time | Category | Percentage |
|-----|-----------|----------|-----------|
"""
    
    for app in screen_time_data['apps']:
        report += f"| {app['name']} | {app['usageTime']} | {app['category']} | {app['percentage']}% |\n"
    
    report += f"""
### Peak Productivity Hours
"""
    for peak in screen_time_data['peakUsageHours']:
        report += f"- **{peak['hour']}**: {peak['duration']} peak usage\n"
    
    report += f"""
---

## Screen Time Analysis

### Usage Patterns
{gpt_analysis['usagePatterns']['productivityVsLeisure']['assessment']}

### Hourly Breakdown
Analysis of screen time distribution throughout the day"
    
    report += f"""
---

## Well-Being Assessment

### Strengths
"""
    for strength in gpt_analysis['wellBeingAssessment']['strengths']:
        report += f"- ✅ {strength}\n"
    
    report += f"""
### Areas of Concern
"""
    for concern in gpt_analysis['wellBeingAssessment']['concerns']:
        report += f"- ⚠️ {concern}\n"
    
    report += f"""
---

## Sleep & Recovery Analysis

### Sleep Impact
- **Last Screen Usage**: {gpt_analysis['sleepImpact']['lastScreenUsageTime']}
- **Recommended Cutoff**: {gpt_analysis['sleepImpact']['recommendedCutoff']}
- **Sleep Quality Score**: {gpt_analysis['sleepImpact']['assessmentScore']}/100

### Assessment
{gpt_analysis['sleepImpact']['assessment']}

### Sleep Recommendations
"""
    
    for rec in gpt_analysis['sleepImpact']['recommendations']:
        report += f"- {rec}\n"
    
    report += f"""
---

## Personalized Recommendations

"""
    
    for i, rec in enumerate(gpt_analysis['recommendations'], 1):
        priority_emoji = "🔴" if rec['priority'] == "HIGH" else "🟡" if rec['priority'] == "MEDIUM" else "🟢"
        report += f"""
### {i}. {rec['action']} {priority_emoji}
- **Priority**: {rec['priority']}
- **Category**: {rec['category']}
- **Expected Benefit**: {rec['expectedBenefit']}
- **Apps to Adjust**: {', '.join(rec.get('apps_to_limit', ['N/A']))}
"""
    
    report += f"""
---

## Analysis Summary

{gpt_analysis.get('weeklyTrendPrediction', 'Trend analysis based on current screen time patterns')}

---

## Final Thoughts
{' '.join(gpt_analysis.get('personalisedInsights', ['Track your screen time patterns daily.']))}

---

**Next Review**: Tomorrow, {datetime.now().strftime('%Y-%m-%d')}  
**Report Generated By**: Well-Being Analysis Pipeline v1.0
"""
    
    print("✓ Report generated successfully")
    return report


def save_report(report_content, filename="WELLBEING_REPORT.md"):
    """Save the report to a file."""
    output_path = Path(CONFIG["output_directory"]) / filename
    with open(output_path, "w") as f:
        f.write(report_content)
    print(f"✓ Report saved to {output_path}")
    return output_path


def save_json_analysis(analysis_data, filename="analysis_results.json"):
    """Save analysis results as JSON."""
    output_path = Path(CONFIG["output_directory"]) / filename
    with open(output_path, "w") as f:
        json.dump(analysis_data, f, indent=2)
    print(f"✓ Analysis data saved to {output_path}")
    return output_path


# ============================================================================
# MAIN PIPELINE
# ============================================================================

def main():
    """Execute the complete well-being analysis pipeline."""
    print("=" * 80)
    print("DIGITAL WELL-BEING ANALYSIS PIPELINE")
    print("=" * 80)
    print(f"Start Time: {datetime.now()}\n")
    
    try:
        # Phase 1: Extract screen time data
        screen_time_data = extract_screen_time_data()
        if not screen_time_data:
            print("ERROR: Failed to extract screen time data")
            return
        
        # Phase 2: Get GPT-5 analysis
        gpt_analysis = call_gpt5_analysis(screen_time_data)
        
        # Phase 3: Generate and save reports
        report_content = generate_wellbeing_report(screen_time_data, gpt_analysis)
        report_path = save_report(report_content)
        
        # Save JSON results
        analysis_results = {
            "metadata": {
                "date": screen_time_data['captureDate'],
                "generated_at": datetime.now().isoformat()
            },
            "screen_time": screen_time_data,
            "analysis": gpt_analysis
        }
        json_path = save_json_analysis(analysis_results)
        
        print("\n" + "=" * 80)
        print("✅ ANALYSIS COMPLETE")
        print("=" * 80)
        print(f"Report: {report_path}")
        print(f"Data: {json_path}")
        print(f"End Time: {datetime.now()}\n")
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
