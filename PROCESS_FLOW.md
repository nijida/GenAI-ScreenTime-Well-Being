# Screen Time Analysis Pipeline
**Objective**: Analyze daily screen time to identify reduction strategies

---

##  3-Phase Pipeline

\\\

  PHASE 1: EXTRACTION                                        

  Input: 27 Digital Wellbeing Screenshots                    
  Process: Extract raw metrics (no app names, pure data)     
  Output: screen_time_raw_data.json                          
   Daily totals (405 min, 156 unlocks)                    
   Social media totals (110 min, 87 unlocks)             
   Hourly breakdown (06:00-23:00)                         
   Day of week (Saturday)                                  
  Status:  COMPLETE                                        

                           

  PHASE 2: ANALYSIS                                          

  Input: screen_time_raw_data.json                           
  Analysis Template: Social media focused                    
   Identify usage patterns (hourly, daily)                
   Find critical time windows (15:00-16:00!)             
   Assess sleep impact (current vs. optimal)              
   Generate 5 prioritized recommendations                 
  Output: analysis_results.json                              
  Status:  COMPLETE                                        

                           

  PHASE 3: REPORTING                                         

  Inputs: analysis_results.json + raw data                   
  Formats:                                                   
   SCREEN_TIME_REDUCTION_PLAN.md (action items)           
   SCREEN_TIME_DATA_EXTRACTION.md (data reference)        
  Status:  COMPLETE                                        

\\\

---

##  Current Output Files

| File | Purpose | Format |
|------|---------|--------|
| **screen_time_raw_data.json** | Raw metrics (95 lines) | JSON |
| **analysis_results.json** | Analysis + recommendations | JSON |
| **SCREEN_TIME_REDUCTION_PLAN.md** | Action-focused plan | Markdown |
| **SCREEN_TIME_DATA_EXTRACTION.md** | Data reference | Markdown |

---

##  Key Findings

\\\
CRITICAL PATTERN:
  15:00-16:00 = 47 of 48 minutes (98% lost to social media!)

TARGET REDUCTIONS:
   Total screen: 405  <350 min (-13%)
   Social media: 110  <80 min (-27%)
   Device unlocks: 156  <120 (-23%)

TOP 3 ACTIONS:
  1  Disable notifications 14:00-16:00 (recover 40 min)
  2  Hard cutoff 22:00 (sleep improvement 7285)
  3  Batch check social media (reduce fragmentation)
\\\

---

##  Technical Stack

- **Language**: Python 3 (script ready: analyze_wellbeing.py)
- **Data Format**: JSON (raw metrics, no inferred data)
- **Analysis**: Template-based (extensible for GPT-5 integration)
- **Output**: Markdown + JSON

---

##  Execution Status

| Phase | Status | Key Output |
|-------|--------|-----------|
| Extraction |  DONE | 95-line JSON with pure metrics |
| Analysis |  DONE | 5 prioritized recommendations |
| Reporting |  DONE | 2 markdown reports |

**Next Steps**: Implement 3 high-priority actions to achieve targets
