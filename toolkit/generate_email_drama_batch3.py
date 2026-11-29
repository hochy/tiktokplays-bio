#!/usr/bin/env python3
"""
Workplace Email Drama - Batch 3 Engine for FourLights (@fourlights_main)
Generates high-retention 1080x1920 MP4 vertical videos for Nov 15 - Nov 21 (Emails 15-21)
- Uses modern iOS Mail Client visual styling
- High-res Chrome headless rendering
- Natural dual/triple-voice narration with edge-tts
- Dynamic pacing & transitions
"""

import os
import sys
import subprocess
import json
import shutil
from pathlib import Path

OUT_DIR = Path("/home/jeremy/PhoneShare/email_drama_batch3")
OUT_DIR.mkdir(parents=True, exist_ok=True)

EDGE_TTS_BIN = "/home/jeremy/Documents/antigravity/keen-rutherford/toolkit/venv/bin/edge-tts"

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
  * {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  }
  body {
    width: 1080px;
    height: 1920px;
    background-color: #0B0B0E;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    padding: 60px 48px;
    color: #111;
  }
  
  /* Top Category Hook Badge */
  .category-pill {
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.25);
    backdrop-filter: blur(25px);
    color: #FFFFFF;
    font-size: 26px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    padding: 14px 34px;
    border-radius: 40px;
    margin-bottom: 36px;
    display: flex;
    align-items: center;
    gap: 12px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.5);
  }
  .category-pill .dot {
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background-color: #FF3B30;
  }

  /* Mail Client Card Container */
  .mail-card {
    width: 100%;
    max-width: 900px;
    background: #FFFFFF;
    border-radius: 36px;
    box-shadow: 0 30px 90px rgba(0, 0, 0, 0.6);
    overflow: hidden;
    display: flex;
    flex-direction: column;
  }

  /* Mail Header Bar */
  .mail-top-bar {
    background: #F7F7F8;
    border-bottom: 1px solid #E5E5EA;
    padding: 24px 36px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .app-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    font-size: 24px;
    font-weight: 600;
    color: #007AFF;
  }
  .app-brand svg {
    width: 28px;
    height: 28px;
    fill: #007AFF;
  }
  .slide-counter {
    font-size: 22px;
    font-weight: 700;
    color: #8E8E93;
    background: #E5E5EA;
    padding: 6px 18px;
    border-radius: 16px;
  }

  /* Metadata Section */
  .mail-meta {
    padding: 32px 36px 20px 36px;
    display: flex;
    gap: 20px;
  }
  .avatar {
    width: 76px;
    height: 76px;
    border-radius: 50%;
    background: linear-gradient(135deg, __BG1__, __BG2__);
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    font-weight: 700;
    flex-shrink: 0;
    box-shadow: 0 4px 14px rgba(0,0,0,0.15);
  }
  .meta-content {
    flex-grow: 1;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }
  .meta-row-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }
  .sender-name {
    font-size: 32px;
    font-weight: 700;
    color: #1C1C1E;
    letter-spacing: -0.5px;
  }
  .timestamp {
    font-size: 22px;
    color: #8E8E93;
    font-weight: 500;
  }
  .recipient-line {
    font-size: 22px;
    color: #3C3C43;
    font-weight: 500;
  }
  .recipient-line span {
    color: #8E8E93;
  }
  .cc-line {
    font-size: 20px;
    color: #8E8E93;
  }

  /* Subject Header */
  .subject-bar {
    padding: 0 36px 24px 36px;
    border-bottom: 2px solid #F2F2F7;
  }
  .subject-text {
    font-size: 34px;
    font-weight: 700;
    color: #000000;
    line-height: 1.25;
    letter-spacing: -0.6px;
  }

  /* Email Body */
  .mail-body {
    padding: 36px;
    font-size: 29px;
    line-height: 1.5;
    color: #2C2C2E;
    white-space: pre-wrap;
    word-break: break-word;
  }

  /* Bottom Swipe Hint */
  .swipe-hint {
    margin-top: 40px;
    display: flex;
    align-items: center;
    gap: 12px;
    color: #FFFFFF;
    font-size: 22px;
    font-weight: 600;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    opacity: 0.85;
  }
  .swipe-hint svg {
    width: 28px;
    height: 28px;
    fill: #FFFFFF;
  }
</style>
</head>
<body>

<div class="category-pill">
  <div class="dot"></div>
  __CATEGORY__
</div>

<div class="mail-card">
  <div class="mail-top-bar">
    <div class="app-brand">
      <svg viewBox="0 0 24 24"><path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/></svg>
      Inbox
    </div>
    <div class="slide-counter">__SLIDE_NUM__</div>
  </div>

  <div class="mail-meta">
    <div class="avatar">__INITIALS__</div>
    <div class="meta-content">
      <div class="meta-row-top">
        <div class="sender-name">__SENDER_NAME__</div>
        <div class="timestamp">__TIMESTAMP__</div>
      </div>
      <div class="recipient-line">To: <span>__RECIPIENT__</span></div>
      __CC_HTML__
    </div>
  </div>

  <div class="subject-bar">
    <div class="subject-text">__SUBJECT__</div>
  </div>

  <div class="mail-body">__BODY__</div>
</div>

<div class="swipe-hint">
  __SWIPE_TEXT__
  <svg viewBox="0 0 24 24"><path d="M8.59 16.59L13.17 12 8.59 7.41 10 6l6 6-6 6-1.41-1.41z"/></svg>
</div>

</body>
</html>
"""

STORIES = [
    {
        "id": "email_15",
        "title": "The Mandatory Sunday 7 PM Alignment Call",
        "day": 15,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the VP sets up a mandatory Sunday 7 PM 'pre-week synergy sync'... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #toxicboss #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • SUNDAY SYNC",
                "slide_num": "1 / 3",
                "initials": "BR",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "Brad Rogers",
                "timestamp": "Sunday at 11:20 AM",
                "recipient": "Engineering Division <eng-all@nexustechnologies.io>",
                "cc": "None",
                "subject": "REQUIRED: Weekly Sunday Evening Pre-Sprint Alignment (7:00 PM CST)",
                "body": "Team,\n\nStarting tonight, all senior engineers and product managers are required to attend our new weekly Sunday 7:00 PM 'Pre-Sprint Alignment Sync' on Zoom.\n\nWhile I realize Sunday evenings are traditionally personal time, high-performance tech companies don't wait until 9 AM Monday to establish weekly velocity. Anyone who fails to join with camera on will forfeit their quarterly performance tier.\n\nSee everyone on Zoom at 7 sharp.\n\nBrad Rogers\nVice President of Product & Engineering",
                "swipe_text": "SWIPE FOR THE LEAD ENGINEER REPLY",
                "voice": "en-US-GuyNeural",
                "speech_text": "My vice president sent this email to sixty engineers on Sunday morning: Team, starting tonight, all senior engineers and product managers are required to attend our new weekly Sunday 7:00 PM Pre-Sprint Alignment Sync on Zoom. While I realize Sunday evenings are traditionally personal time, high-performance tech companies don't wait until 9 AM Monday to establish weekly velocity. Anyone who fails to join with camera on will forfeit their quarterly performance tier. See everyone on Zoom at 7 sharp. Brad Rogers, Vice President of Product and Engineering."
            },
            {
                "category": "WORKPLACE DRAMA • SUNDAY SYNC",
                "slide_num": "2 / 3",
                "initials": "AL",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Alex Lewis",
                "timestamp": "Sunday at 1:45 PM",
                "recipient": "Brad Rogers <b.rogers@nexustechnologies.io>",
                "cc": "Engineering Division <eng-all@nexustechnologies.io>, HR Compliance <hr-compliance@nexustechnologies.io>",
                "subject": "RE: REQUIRED: Weekly Sunday Evening Pre-Sprint Alignment (7:00 PM CST)",
                "body": "Brad,\n\nPer our collective employment contracts and state labor regulations, Sunday evening meetings constitute unscheduled emergency callout time.\n\nUnder section 9.4 of the employee handbook, mandatory off-hours callouts trigger a guaranteed 4-hour minimum billing rate at double time for all non-exempt staff, plus standby comp days for salaried leads. \n\nI have attached the emergency overtime payroll authorization for all 42 attendees ($14,700 total). Please sign and confirm billing approval before 6:30 PM so staff can log their hours.\n\nAlex Lewis\nStaff Infrastructure Architect",
                "swipe_text": "SWIPE FOR BRAD'S PANICKED RETRACTION",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied on Sunday afternoon, CC'ing the entire department and corporate human resources: Brad, per our collective employment contracts and state labor regulations, Sunday evening meetings constitute unscheduled emergency callout time. Under section 9.4 of the employee handbook, mandatory off-hours callouts trigger a guaranteed 4-hour minimum billing rate at double time for all non-exempt staff, plus standby comp days for salaried leads. I have attached the emergency overtime payroll authorization for all 42 attendees, totaling $14,700. Please sign and confirm billing approval before 6:30 PM so staff can log their hours. Alex Lewis, Staff Infrastructure Architect."
            },
            {
                "category": "WORKPLACE DRAMA • SUNDAY SYNC",
                "slide_num": "3 / 3",
                "initials": "BR",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "Brad Rogers",
                "timestamp": "Sunday at 3:12 PM",
                "recipient": "Engineering Division <eng-all@nexustechnologies.io>",
                "cc": "HR Compliance <hr-compliance@nexustechnologies.io>",
                "subject": "CANCELLATION: Sunday Alignment Call",
                "body": "Team,\n\nAfter reviewing internal scheduling protocols with human resources, tonight's 7:00 PM call has been cancelled. Sunday syncs are entirely discontinued.\n\nPlease enjoy the remainder of your weekend with your families. See everyone Monday morning at 9:00 AM.\n\nBrad Rogers",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-GuyNeural",
                "speech_text": "Brad replied ninety minutes later: Team, after reviewing internal scheduling protocols with human resources, tonight's 7:00 PM call has been cancelled. Sunday syncs are entirely discontinued. Please enjoy the remainder of your weekend with your families. See everyone Monday morning at 9:00 AM. Brad Rogers."
            }
        ]
    },
    {
        "id": "email_16",
        "title": "The 8-Minute Bathroom Break Audit",
        "day": 16,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the warehouse manager writes you up for taking an 8-minute restroom break... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacerevenge #laborlaws #osha #corporateemails #toxicboss",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • RESTROOM AUDIT",
                "slide_num": "1 / 3",
                "initials": "TC",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#5856D6",
                "sender_name": "Todd Carlson",
                "timestamp": "Monday at 10:14 AM",
                "recipient": "Elena Morales <e.morales@pinnaclelogistics.com>",
                "cc": "Shift Supervisors <shift-leads@pinnaclelogistics.com>",
                "subject": "OFFICIAL WARNING: Excessive Unproductive Time / Badge Swipe Gap",
                "body": "Elena,\n\nOur automated facility telemetry flagged an unauthorized 8-minute gap in your active packaging queue between 9:22 AM and 9:30 AM today.\n\nSecurity badge records show you were in the second-floor restroom. Company operational efficiency targets allocate a maximum of 4 minutes for unscheduled personal breaks. The remaining 4 minutes have been logged as time theft.\n\nSign the attached disciplinary write-up by end of shift.\n\nTodd Carlson\nOperations Floor Supervisor",
                "swipe_text": "SWIPE FOR ELENA'S LEGAL REBUTTAL",
                "voice": "en-US-GuyNeural",
                "speech_text": "My warehouse operations supervisor sent me this write-up on Monday morning: Elena, our automated facility telemetry flagged an unauthorized 8-minute gap in your active packaging queue between 9:22 AM and 9:30 AM today. Security badge records show you were in the second-floor restroom. Company operational efficiency targets allocate a maximum of 4 minutes for unscheduled personal breaks. The remaining 4 minutes have been logged as time theft. Sign the attached disciplinary write-up by end of shift. Todd Carlson, Operations Floor Supervisor."
            },
            {
                "category": "WORKPLACE DRAMA • RESTROOM AUDIT",
                "slide_num": "2 / 3",
                "initials": "EM",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Elena Morales",
                "timestamp": "Monday at 11:30 AM",
                "recipient": "Todd Carlson <t.carlson@pinnaclelogistics.com>",
                "cc": "Regional HR Director <hr-regional@pinnaclelogistics.com>, Legal Counsel <legal@pinnaclelogistics.com>",
                "subject": "RE: OFFICIAL WARNING: Excessive Unproductive Time / Badge Swipe Gap",
                "body": "Todd,\n\nI will not be signing this document.\n\nUnder OSHA sanitation standard 29 CFR 1910.141(c)(1)(i) and federal labor guidelines, employers are strictly prohibited from imposing unreasonable restrictions on employee restroom use or docking wages for standard biological necessities.\n\nFurthermore, the nearest accessible female restroom is 180 yards from Pack Station 4, requiring a 2-minute walk each way. \n\nI have forwarded your email and the badge telemetry logs to the state Department of Labor compliance division.\n\nElena Morales\nInventory Operations Specialist",
                "swipe_text": "SWIPE FOR HR'S IMMEDIATE INTERVENTION",
                "voice": "en-US-JennyNeural",
                "speech_text": "I replied on Monday afternoon, CC'ing the regional HR director and corporate legal counsel: Todd, I will not be signing this document. Under OSHA sanitation standard 29 CFR 1910.141 and federal labor guidelines, employers are strictly prohibited from imposing unreasonable restrictions on employee restroom use or docking wages for standard biological necessities. Furthermore, the nearest accessible female restroom is 180 yards from Pack Station 4, requiring a 2-minute walk each way. I have forwarded your email and the badge telemetry logs to the state Department of Labor compliance division. Elena Morales, Inventory Operations Specialist."
            },
            {
                "category": "WORKPLACE DRAMA • RESTROOM AUDIT",
                "slide_num": "3 / 3",
                "initials": "RH",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Rachel Hayes",
                "timestamp": "Monday at 1:15 PM",
                "recipient": "Elena Morales <e.morales@pinnaclelogistics.com>",
                "cc": "Todd Carlson <t.carlson@pinnaclelogistics.com>, Legal Counsel <legal@pinnaclelogistics.com>",
                "subject": "DISMISSAL OF WARNING & Policy Clarification",
                "body": "Elena,\n\nPlease disregard the warning notice sent by Todd Carlson. It has been permanently purged from your personnel file.\n\nPinnacle Logistics fully respects employee health and federal safety standards. All floor supervisors are undergoing mandatory retraining regarding break policies this afternoon.\n\nThank you for bringing this to executive attention.\n\nRachel Hayes\nRegional Vice President of Human Resources",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-AriaNeural",
                "speech_text": "Corporate HR stepped in two hours later: Elena, please disregard the warning notice sent by Todd Carlson. It has been permanently purged from your personnel file. Pinnacle Logistics fully respects employee health and federal safety standards. All floor supervisors are undergoing mandatory retraining regarding break policies this afternoon. Thank you for bringing this to executive attention. Rachel Hayes, Regional Vice President of Human Resources."
            }
        ]
    },
    {
        "id": "email_17",
        "title": "The Stolen Keurig K-Cup Invoice",
        "day": 17,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the office manager sends an invoice for taking an 'executive' coffee pod... 💀 Drop a follow for daily drama at 3 PM 💀 #officedrama #corporatelife #pettyrevenge #workplacehumor #breakroomdrama",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • COFFEE PODS",
                "slide_num": "1 / 3",
                "initials": "PW",
                "avatar_bg1": "#FF2D55",
                "avatar_bg2": "#FF3B30",
                "sender_name": "Pamela Wright",
                "timestamp": "Tuesday at 9:02 AM",
                "recipient": "Devon Miller <d.miller@solariscorp.com>",
                "cc": "Facilities Management <facilities@solariscorp.com>",
                "subject": "INVOICE: Unauthorized Use of Executive Beverage Supplies ($4.50)",
                "body": "Devon,\n\nSecurity footage from the 4th-floor breakroom this morning shows you taking a Starbucks French Roast K-Cup pod from the wooden carousel.\n\nAs stated in the office handbook, premium single-serve pods are reserved exclusively for Vice Presidents and visiting corporate clients. General staff are provided instant coffee grounds in the cabinet below the sink.\n\nI have issued a $4.50 invoice against your departmental expense ledger. Please remit payment via payroll deduction.\n\nPamela Wright\nDirector of Office Administration",
                "swipe_text": "SWIPE FOR DEVON'S ITEMIZE RECEIPT SMACKDOWN",
                "voice": "en-US-EmmaNeural",
                "speech_text": "My office manager sent me an invoice for four dollars and fifty cents on Tuesday morning: Devon, security footage from the 4th-floor breakroom this morning shows you taking a Starbucks French Roast K-Cup pod from the wooden carousel. As stated in the office handbook, premium single-serve pods are reserved exclusively for Vice Presidents and visiting corporate clients. General staff are provided instant coffee grounds in the cabinet below the sink. I have issued a $4.50 invoice against your departmental expense ledger. Please remit payment via payroll deduction. Pamela Wright, Director of Office Administration."
            },
            {
                "category": "WORKPLACE DRAMA • COFFEE PODS",
                "slide_num": "2 / 3",
                "initials": "DM",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#34C759",
                "sender_name": "Devon Miller",
                "timestamp": "Tuesday at 10:15 AM",
                "recipient": "Pamela Wright <p.wright@solariscorp.com>",
                "cc": "Chief Financial Officer <cfo@solariscorp.com>, Facilities Management <facilities@solariscorp.com>",
                "subject": "RE: INVOICE: Unauthorized Use of Executive Beverage Supplies ($4.50)",
                "body": "Pamela,\n\nI reviewed your invoice and cross-referenced my Costco purchasing history.\n\nOver the past six months, because facilities repeatedly forgot to order coffee, I personally purchased four 120-count variety boxes of Starbucks K-Cups out of pocket ($260 total) and stocked that exact wooden carousel so my team wouldn't have to drink powdered grounds.\n\nI have attached all four Costco receipts and security logs showing me carrying the boxes into the suite. \n\nSince Solaris Corp has consumed 479 of my personal pods without reimbursement, I have sent an invoice for $538.87 to the CFO's desk. You may deduct your $4.50 from my balance.\n\nDevon Miller\nSenior Financial Analyst",
                "swipe_text": "SWIPE FOR THE CFO'S IMMEDIATE RULING",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied an hour later, CC'ing our Chief Financial Officer: Pamela, I reviewed your invoice and cross-referenced my Costco purchasing history. Over the past six months, because facilities repeatedly forgot to order coffee, I personally purchased four 120-count variety boxes of Starbucks K-Cups out of pocket, spending $260 total, and stocked that exact wooden carousel so my team wouldn't have to drink powdered grounds. I have attached all four Costco receipts and security logs showing me carrying the boxes into the suite. Since Solaris Corp has consumed 479 of my personal pods without reimbursement, I have sent an invoice for $538.87 to the CFO's desk. You may deduct your $4.50 from my balance. Devon Miller, Senior Financial Analyst."
            },
            {
                "category": "WORKPLACE DRAMA • COFFEE PODS",
                "slide_num": "3 / 3",
                "initials": "WK",
                "avatar_bg1": "#5856D6",
                "avatar_bg2": "#AF52DE",
                "sender_name": "William Keller",
                "timestamp": "Tuesday at 11:00 AM",
                "recipient": "Devon Miller <d.miller@solariscorp.com>",
                "cc": "Pamela Wright <p.wright@solariscorp.com>, Facilities Management <facilities@solariscorp.com>",
                "subject": "RE: INVOICE: Coffee Reimbursement & Policy Termination",
                "body": "Devon,\n\nAccounts payable has processed an expedited wire of $538.87 to your direct deposit.\n\nPamela, effective immediately, the concept of 'executive-only coffee' is abolished. All coffee, espresso, and snacks in all breakrooms are available to all employees free of charge, funded by facilities overhead.\n\nStop auditing beverage consumption.\n\nWilliam Keller\nChief Financial Officer",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-GuyNeural",
                "speech_text": "Our CFO responded forty-five minutes later: Devon, accounts payable has processed an expedited wire of $538.87 to your direct deposit. Pamela, effective immediately, the concept of executive-only coffee is abolished. All coffee, espresso, and snacks in all breakrooms are available to all employees free of charge, funded by facilities overhead. Stop auditing beverage consumption. William Keller, Chief Financial Officer."
            }
        ]
    },
    {
        "id": "email_18",
        "title": "The Emergency PTO Cancellation on the Tarmac",
        "day": 18,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the boss emails you on the runway trying to cancel your 2-week approved vacation... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #toxicboss #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • RUNWAY PTO",
                "slide_num": "1 / 3",
                "initials": "GS",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "Grant Sullivan",
                "timestamp": "Wednesday at 2:48 PM",
                "recipient": "Samantha Chen <s.chen@vanguardgroup.io>",
                "cc": "None",
                "subject": "URGENT: Emergency PTO Revocation / Immediate Return Required",
                "body": "Samantha,\n\nA critical client RFP just came in for the Midwest regional pitch. The board needs our financial projections remodeled by tomorrow morning.\n\nDue to this business emergency, your two-week vacation is hereby revoked. You need to return to the office immediately to lead this sprint. If you are already at the airport, you must exit the flight and Uber back to headquarters.\n\nYour presence is required. Let me know when you arrive at your desk.\n\nGrant Sullivan\nManaging Director",
                "swipe_text": "SWIPE FOR SAMANTHA'S RUNWAY REPLY",
                "voice": "en-US-GuyNeural",
                "speech_text": "My managing director emailed me on Wednesday afternoon while I was sitting on an airplane: Samantha, a critical client RFP just came in for the Midwest regional pitch. The board needs our financial projections remodeled by tomorrow morning. Due to this business emergency, your two-week vacation is hereby revoked. You need to return to the office immediately to lead this sprint. If you are already at the airport, you must exit the flight and Uber back to headquarters. Your presence is required. Let me know when you arrive at your desk. Grant Sullivan, Managing Director."
            },
            {
                "category": "WORKPLACE DRAMA • RUNWAY PTO",
                "slide_num": "2 / 3",
                "initials": "SC",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Samantha Chen",
                "timestamp": "Wednesday at 2:56 PM",
                "recipient": "Grant Sullivan <g.sullivan@vanguardgroup.io>",
                "cc": "Human Resources <hr@vanguardgroup.io>, Chief Operating Officer <coo@vanguardgroup.io>",
                "subject": "RE: URGENT: Emergency PTO Revocation / Immediate Return Required",
                "body": "Grant,\n\nI am currently in seat 14A on Flight DL482 to Tokyo. The boarding doors closed six minutes ago and the plane is actively taxiing to Runway 27L.\n\nMy vacation was submitted in January, approved by you in Workday four months ago, and my cross-training handoff document was sent to the team on Friday. \n\nFederal aviation regulations prohibit passengers from exiting an aircraft once taxiing commences. I will be out of the country and completely unreachable until December 2nd.\n\nSamantha Chen\nPrincipal Portfolio Analyst",
                "swipe_text": "SWIPE FOR THE COO'S INTERVENTION",
                "voice": "en-US-AriaNeural",
                "speech_text": "I replied eight minutes later from my phone before turning on airplane mode: Grant, I am currently in seat 14A on Flight DL482 to Tokyo. The boarding doors closed six minutes ago and the plane is actively taxiing to Runway 27L. My vacation was submitted in January, approved by you in Workday four months ago, and my cross-training handoff document was sent to the team on Friday. Federal aviation regulations prohibit passengers from exiting an aircraft once taxiing commences. I will be out of the country and completely unreachable until December 2nd. Samantha Chen, Principal Portfolio Analyst."
            },
            {
                "category": "WORKPLACE DRAMA • RUNWAY PTO",
                "slide_num": "3 / 3",
                "initials": "MB",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Marcus Bennett",
                "timestamp": "Wednesday at 3:15 PM",
                "recipient": "Grant Sullivan <g.sullivan@vanguardgroup.io>",
                "cc": "Samantha Chen <s.chen@vanguardgroup.io>, Human Resources <hr@vanguardgroup.io>",
                "subject": "RE: URGENT: Emergency PTO Revocation",
                "body": "Grant,\n\nTelling an employee to deplane a commercial flight for a deck that isn't due for two weeks is unacceptable executive conduct.\n\nSamantha, have a wonderful and well-earned trip to Japan. Put your phone on do not disturb.\n\nGrant, my office. Right now.\n\nMarcus Bennett\nChief Operating Officer",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "Our Chief Operating Officer replied fifteen minutes later: Grant, telling an employee to deplane a commercial flight for a deck that isn't due for two weeks is unacceptable executive conduct. Samantha, have a wonderful and well-earned trip to Japan. Put your phone on do not disturb. Grant, my office. Right now. Marcus Bennett, Chief Operating Officer."
            }
        ]
    },
    {
        "id": "email_19",
        "title": "The $250 Team Secret Santa Minimum Requirement",
        "day": 19,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the director mandates a $250 minimum spend for the office Secret Santa... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #holidays #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • SECRET SANTA",
                "slide_num": "1 / 3",
                "initials": "CF",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#AF52DE",
                "sender_name": "Claire Foster",
                "timestamp": "Thursday at 11:15 AM",
                "recipient": "Product Marketing Team <pm-team@crestview.com>",
                "cc": "None",
                "subject": "HOLIDAY UPDATE: Mandatory Department Secret Santa Rules",
                "body": "Team,\n\nFor our upcoming holiday luncheon, we are doing our annual Secret Santa gift exchange! \n\nTo ensure everyone receives thoughtful, executive-quality presents, I have set a strict mandatory minimum spending limit of $250 per participant. Items like mugs, socks, or gift cards under $100 are strictly banned.\n\nPlease upload your purchase receipt to the shared drive by Friday so I can verify compliance.\n\nClaire Foster\nExecutive Director of Marketing",
                "swipe_text": "SWIPE FOR THE JUNIOR ANALYST REBELLION",
                "voice": "en-US-EmmaNeural",
                "speech_text": "Our executive marketing director sent this email to eighteen junior employees on Thursday: Team, for our upcoming holiday luncheon, we are doing our annual Secret Santa gift exchange! To ensure everyone receives thoughtful, executive-quality presents, I have set a strict mandatory minimum spending limit of $250 per participant. Items like mugs, socks, or gift cards under $100 are strictly banned. Please upload your purchase receipt to the shared drive by Friday so I can verify compliance. Claire Foster, Executive Director of Marketing."
            },
            {
                "category": "WORKPLACE DRAMA • SECRET SANTA",
                "slide_num": "2 / 3",
                "initials": "JT",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Jordan Taylor",
                "timestamp": "Thursday at 2:30 PM",
                "recipient": "Claire Foster <c.foster@crestview.com>",
                "cc": "Product Marketing Team <pm-team@crestview.com>, HR Benefits <hr-benefits@crestview.com>",
                "subject": "RE: HOLIDAY UPDATE: Mandatory Department Secret Santa Rules",
                "body": "Claire,\n\nMany of our associate specialists earn $22 an hour. A $250 mandatory gift represents roughly 15 hours of net take-home pay for junior staff.\n\nPer company ethics policy Section 8.3, employee gift exchanges must be strictly voluntary and capped at a maximum of $25 to avoid financial pressure or hierarchy exploitation.\n\nAs a department, the 14 junior associates have collectively agreed to opt out of the gift exchange. Instead, we have pooled $250 total and donated it in your honor to the regional food bank.\n\nJordan Taylor\nAssociate Marketing Specialist",
                "swipe_text": "SWIPE FOR HR'S POLICY OVERHAUL",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied on behalf of the junior team, CC'ing human resources: Claire, many of our associate specialists earn $22 an hour. A $250 mandatory gift represents roughly 15 hours of net take-home pay for junior staff. Per company ethics policy Section 8.3, employee gift exchanges must be strictly voluntary and capped at a maximum of $25 to avoid financial pressure or hierarchy exploitation. As a department, the 14 junior associates have collectively agreed to opt out of the gift exchange. Instead, we have pooled $250 total and donated it in your honor to the regional food bank. Jordan Taylor, Associate Marketing Specialist."
            },
            {
                "category": "WORKPLACE DRAMA • SECRET SANTA",
                "slide_num": "3 / 3",
                "initials": "DL",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Danielle Lewis",
                "timestamp": "Thursday at 4:10 PM",
                "recipient": "Product Marketing Team <pm-team@crestview.com>",
                "cc": "Claire Foster <c.foster@crestview.com>",
                "subject": "Official HR Notice: Holiday Policy Guidelines",
                "body": "Team,\n\nHR has reviewed the Secret Santa guidelines. Mandatory spending minimums are explicitly forbidden across all corporate divisions.\n\nThe company is matching the $250 food bank donation, and the department holiday luncheon will be 100% catered and paid for by corporate budget.\n\nNo employee is obligated to purchase any gifts.\n\nDanielle Lewis\nVice President of People Operations",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-JennyNeural",
                "speech_text": "The Vice President of People Operations stepped in two hours later: Team, HR has reviewed the Secret Santa guidelines. Mandatory spending minimums are explicitly forbidden across all corporate divisions. The company is matching the $250 food bank donation, and the department holiday luncheon will be 100% catered and paid for by corporate budget. No employee is obligated to purchase any gifts. Danielle Lewis, Vice President of People Operations."
            }
        ]
    },
    {
        "id": "email_20",
        "title": "The 'Unlimited PTO' 4-Day Denial Meltdown",
        "day": 20,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the startup advertises 'unlimited PTO' but denies your first 4-day request of the year... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #unlimitedpto #toxicboss #corporateemails",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • UNLIMITED PTO",
                "slide_num": "1 / 3",
                "initials": "KH",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "Kevin Hayes",
                "timestamp": "Friday at 10:05 AM",
                "recipient": "Zachary Wood <z.wood@hyperioncloud.com>",
                "cc": "None",
                "subject": "PTO REQUEST REJECTION: Nov 24 - Nov 27",
                "body": "Zachary,\n\nI am denying your requested time off for Thanksgiving week.\n\nWhile our employment package lists 'Unlimited PTO', that policy is designed as a recruitment incentive, not an entitlement to vanish during Q4 sprints. Taking 4 consecutive days off signals a lack of commitment to our startup growth goals.\n\nWe need all hands at their desks. Plan on being online.\n\nKevin Hayes\nDirector of Cloud Engineering",
                "swipe_text": "SWIPE FOR ZACHARY'S CONTRACT AUDIT",
                "voice": "en-US-GuyNeural",
                "speech_text": "My director rejected my Thanksgiving time off on Friday morning: Zachary, I am denying your requested time off for Thanksgiving week. While our employment package lists 'Unlimited PTO', that policy is designed as a recruitment incentive, not an entitlement to vanish during Q4 sprints. Taking 4 consecutive days off signals a lack of commitment to our startup growth goals. We need all hands at their desks. Plan on being online. Kevin Hayes, Director of Cloud Engineering."
            },
            {
                "category": "WORKPLACE DRAMA • UNLIMITED PTO",
                "slide_num": "2 / 3",
                "initials": "ZW",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Zachary Wood",
                "timestamp": "Friday at 11:20 AM",
                "recipient": "Kevin Hayes <k.hayes@hyperioncloud.com>",
                "cc": "People Operations <people@hyperioncloud.com>, Legal Team <legal@hyperioncloud.com>",
                "subject": "RE: PTO REQUEST REJECTION: Nov 24 - Nov 27",
                "body": "Kevin,\n\nAccording to company time-tracking records, I have taken exactly 0 days of PTO in the past 11 months while logging 210 hours of uncompensated weekend server maintenance.\n\nMy signed offer letter explicitly states 'Employees enjoy unrestricted flexible paid time off subject only to 14 days advance notice.' I gave 45 days advance notice, and my sprint deliverables are already merged into staging.\n\nIf 'Unlimited PTO' was deliberately misrepresented during recruitment as an unenforceable marketing slogan, I'd like People Operations and Legal to clarify whether this constitutes fraudulent inducement.\n\nZachary Wood\nSenior DevOps Lead",
                "swipe_text": "SWIPE FOR LEGAL & HR SHUTDOWN",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied on Friday afternoon, CC'ing People Operations and corporate legal: Kevin, according to company time-tracking records, I have taken exactly 0 days of PTO in the past 11 months while logging 210 hours of uncompensated weekend server maintenance. My signed offer letter explicitly states 'Employees enjoy unrestricted flexible paid time off subject only to 14 days advance notice.' I gave 45 days advance notice, and my sprint deliverables are already merged into staging. If Unlimited PTO was deliberately misrepresented during recruitment as an unenforceable marketing slogan, I'd like People Operations and Legal to clarify whether this constitutes fraudulent inducement. Zachary Wood, Senior DevOps Lead."
            },
            {
                "category": "WORKPLACE DRAMA • UNLIMITED PTO",
                "slide_num": "3 / 3",
                "initials": "TP",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Tara Peterson",
                "timestamp": "Friday at 1:45 PM",
                "recipient": "Zachary Wood <z.wood@hyperioncloud.com>",
                "cc": "Kevin Hayes <k.hayes@hyperioncloud.com>, Legal Team <legal@hyperioncloud.com>",
                "subject": "PTO APPROVED / Policy Reminder",
                "body": "Zachary,\n\nYour PTO for Thanksgiving week has been officially approved in Workday.\n\nHyperion Cloud's Unlimited PTO policy is a legally binding company benefit. Department managers do not have executive discretion to override offer letters or penalize staff for taking earned leave.\n\nEnjoy your holiday with your family.\n\nTara Peterson\nGeneral Counsel & VP of People",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-AriaNeural",
                "speech_text": "General Counsel stepped in two hours later: Zachary, your PTO for Thanksgiving week has been officially approved in Workday. Hyperion Cloud's Unlimited PTO policy is a legally binding company benefit. Department managers do not have executive discretion to override offer letters or penalize staff for taking earned leave. Enjoy your holiday with your family. Tara Peterson, General Counsel and Vice President of People."
            }
        ]
    },
    {
        "id": "email_21",
        "title": "The 11:30 PM Saturday Slack Escalation",
        "day": 21,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the senior partner sends angry emails because you didn't reply to a Saturday midnight Slack... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #toxicboss #consultinghumor #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • SATURDAY SLACK",
                "slide_num": "1 / 3",
                "initials": "RH",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#5856D6",
                "sender_name": "Richard Sterling",
                "timestamp": "Sunday at 7:10 AM",
                "recipient": "Connor Bradley <c.bradley@sterlingadvisory.com>",
                "cc": "Associate Pool <associates@sterlingadvisory.com>",
                "subject": "UNACCEPTABLE: Zero Responsiveness on Client Deal Channel",
                "body": "Connor,\n\nI messaged you on Slack last night at 11:34 PM regarding the valuation model adjustments for the Apex acquisition.\n\nYou did not respond. By 1:00 AM, the message was still marked unread. When you work at Sterling Advisory, you carry your phone at all times. A delayed response of over four hours is completely unacceptable in high-stakes consulting.\n\nI expect a full status report on my desk by noon today.\n\nRichard Sterling\nManaging Senior Partner",
                "swipe_text": "SWIPE FOR CONNOR'S RIGHT-TO-DISCONNECT SMACKDOWN",
                "voice": "en-US-GuyNeural",
                "speech_text": "My managing senior partner emailed me on Sunday morning at 7 AM: Connor, I messaged you on Slack last night at 11:34 PM regarding the valuation model adjustments for the Apex acquisition. You did not respond. By 1:00 AM, the message was still marked unread. When you work at Sterling Advisory, you carry your phone at all times. A delayed response of over four hours is completely unacceptable in high-stakes consulting. I expect a full status report on my desk by noon today. Richard Sterling, Managing Senior Partner."
            },
            {
                "category": "WORKPLACE DRAMA • SATURDAY SLACK",
                "slide_num": "2 / 3",
                "initials": "CB",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#34C759",
                "sender_name": "Connor Bradley",
                "timestamp": "Sunday at 10:15 AM",
                "recipient": "Richard Sterling <r.sterling@sterlingadvisory.com>",
                "cc": "Associate Pool <associates@sterlingadvisory.com>, Managing Committee <exec-committee@sterlingadvisory.com>",
                "subject": "RE: UNACCEPTABLE: Zero Responsiveness on Client Deal Channel",
                "body": "Richard,\n\nAt 11:34 PM on Saturday night, I was asleep.\n\nPer firm operating guidelines section 6.2 ('Work-Life Sustainability Protocol'), associates are not on call between Friday 7:00 PM and Monday 8:00 AM unless an active M&A transaction is in immediate live regulatory closing.\n\nThe Apex closing is scheduled for mid-January—nine weeks away. Demanding midnight responses for non-emergency routine models violates firm guidelines.\n\nI will review the model tomorrow morning during standard business hours.\n\nConnor Bradley\nSenior Financial Consultant",
                "swipe_text": "SWIPE FOR THE MANAGING COMMITTEE'S REBUKE",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied on Sunday morning, CC'ing the entire associate pool and the executive managing committee: Richard, at 11:34 PM on Saturday night, I was asleep. Per firm operating guidelines section 6.2, associates are not on call between Friday 7:00 PM and Monday 8:00 AM unless an active transaction is in immediate live regulatory closing. The Apex closing is scheduled for mid-January, nine weeks away. Demanding midnight responses for non-emergency routine models violates firm guidelines. I will review the model tomorrow morning during standard business hours. Connor Bradley, Senior Financial Consultant."
            },
            {
                "category": "WORKPLACE DRAMA • SATURDAY SLACK",
                "slide_num": "3 / 3",
                "initials": "ED",
                "avatar_bg1": "#5856D6",
                "avatar_bg2": "#AF52DE",
                "sender_name": "Eleanor Vance",
                "timestamp": "Sunday at 11:45 AM",
                "recipient": "Richard Sterling <r.sterling@sterlingadvisory.com>",
                "cc": "Connor Bradley <c.bradley@sterlingadvisory.com>, Managing Committee <exec-committee@sterlingadvisory.com>",
                "subject": "RE: Firm Communications Protocol / Partner Reminder",
                "body": "Richard,\n\nConnor is completely correct. Sending midnight Saturday messages and publicly berating associates on group distribution lists directly contravenes our retention standards.\n\nNo associate is required to submit work before Monday at 9:00 AM.\n\nLet associates rest on weekends.\n\nEleanor Vance\nChair of the Managing Committee",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-AriaNeural",
                "speech_text": "The Chair of the Managing Committee stepped in before noon: Richard, Connor is completely correct. Sending midnight Saturday messages and publicly berating associates on group distribution lists directly contravenes our retention standards. No associate is required to submit work before Monday at 9:00 AM. Let associates rest on weekends. Eleanor Vance, Chair of the Managing Committee."
            }
        ]
    }
]


def render_html_slide(slide_data, out_png):
    category = slide_data.get("category", "WORKPLACE DRAMA")
    slide_num = slide_data.get("slide_num", "1 / 3")
    initials = slide_data.get("initials", "HR")
    bg1 = slide_data.get("avatar_bg1", "#FF3B30")
    bg2 = slide_data.get("avatar_bg2", "#FF9500")
    sender_name = slide_data.get("sender_name", "Anonymous")
    timestamp = slide_data.get("timestamp", "Today at 9:00 AM")
    recipient = slide_data.get("recipient", "Team")
    cc = slide_data.get("cc", "None")
    subject = slide_data.get("subject", "Notice")
    body = slide_data.get("body", "")
    swipe_text = slide_data.get("swipe_text", "SWIPE FOR NEXT")
    
    cc_html = f'<div class="cc-line">Cc: <span>{cc}</span></div>' if cc and cc != "None" else ""
    
    html = HTML_TEMPLATE
    html = html.replace("__CATEGORY__", category)
    html = html.replace("__SLIDE_NUM__", slide_num)
    html = html.replace("__INITIALS__", initials)
    html = html.replace("__BG1__", bg1)
    html = html.replace("__BG2__", bg2)
    html = html.replace("__SENDER_NAME__", sender_name)
    html = html.replace("__TIMESTAMP__", timestamp)
    html = html.replace("__RECIPIENT__", recipient)
    html = html.replace("__CC_HTML__", cc_html)
    html = html.replace("__SUBJECT__", subject)
    html = html.replace("__BODY__", body)
    html = html.replace("__SWIPE_TEXT__", swipe_text)
    
    tmp_html = f"/tmp/email_{os.getpid()}_{hash(html) % 100000}.html"
    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(html)
        
    cmd = [
        "google-chrome",
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--window-size=1080,1920",
        f"--screenshot={out_png}",
        f"file://{tmp_html}"
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if os.path.exists(tmp_html):
        os.remove(tmp_html)


def generate_speech(text, voice, out_mp3):
    cmd = [
        EDGE_TTS_BIN,
        "--voice", voice,
        "--text", text,
        "--write-media", str(out_mp3)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def get_audio_duration(file_path):
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(file_path)
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return float(res.stdout.strip())


def render_story_video(story):
    story_id = story["id"]
    print(f"\n=======================================================")
    print(f"📧 Rendering Email Drama: {story_id} - {story['title']}")
    print(f"=======================================================")
    
    work_dir = OUT_DIR / f"temp_{story_id}"
    work_dir.mkdir(parents=True, exist_ok=True)
    
    slides = story["slides"]
    segment_files = []
    
    for idx, slide in enumerate(slides):
        slide_idx = idx + 1
        png_path = work_dir / f"slide_{slide_idx}.png"
        audio_path = work_dir / f"audio_{slide_idx}.mp3"
        seg_mp4 = work_dir / f"seg_{slide_idx}.mp4"
        
        # 1. Render PNG
        render_html_slide(slide, str(png_path))
        
        # 2. Render Audio
        generate_speech(slide["speech_text"], slide["voice"], str(audio_path))
        dur = get_audio_duration(str(audio_path)) + 0.8
        
        # 3. Create MP4 segment with subtle slow zoom
        vf = f"scale=1080:1920,zoompan=z='min(zoom+0.0003,1.03)':d={int(dur*30)}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,format=yuv420p"
        subprocess.run([
            "ffmpeg", "-y",
            "-loop", "1", "-t", str(dur), "-i", str(png_path),
            "-i", str(audio_path),
            "-vf", vf,
            "-c:v", "libx264", "-preset", "fast", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k",
            "-shortest", str(seg_mp4)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        segment_files.append(str(seg_mp4))
        print(f"  ✅ Slide {slide_idx}/{len(slides)} ready ({dur:.1f}s)")
        
    # 4. Concatenate segments
    concat_list = str(work_dir / "concat_list.txt")
    with open(concat_list, "w") as f:
        for seg in segment_files:
            f.write(f"file '{seg}'\n")
            
    final_output = OUT_DIR / f"{story_id}_{story['title'].lower().replace(' ', '_').replace('\'', '').replace('$', '').replace('-', '_')}.mp4"
    
    subprocess.run([
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0",
        "-i", concat_list,
        "-c", "copy",
        str(final_output)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    total_dur = get_audio_duration(str(final_output))
    print(f"🎉 Successfully rendered: {final_output.name} ({total_dur:.1f}s)")
    
    story_meta = {
        "id": story["id"],
        "title": story["title"],
        "file_path": str(final_output),
        "tiktok_caption": story["tiktok_caption"],
        "day": story["day"],
        "hour": story["hour"],
        "min": story["min"],
        "duration_seconds": round(total_dur, 1)
    }
    
    shutil.rmtree(work_dir, ignore_errors=True)
    return story_meta


def main():
    print(f"🚀 Starting Email Drama Batch 3 Engine (Emails 15-21)...")
    schedule_data = []
    
    for story in STORIES:
        meta = render_story_video(story)
        schedule_data.append(meta)
        
    sched_json_path = OUT_DIR / "email_drama_batch3_schedule.json"
    with open(sched_json_path, "w", encoding="utf-8") as f:
        json.dump(schedule_data, f, indent=2)
        
    print(f"\n=======================================================")
    print(f"✅ All 7 Email Drama Videos successfully rendered!")
    print(f"📁 Video Directory: {OUT_DIR}")
    print(f"📋 Schedule Plan: {sched_json_path}")
    print(f"=======================================================")


if __name__ == "__main__":
    main()
