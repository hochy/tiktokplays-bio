import os
import sys
import subprocess
import json
import shutil
from pathlib import Path

OUT_DIR = Path("/home/jeremy/PhoneShare/email_drama_batch2")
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
    color: #8E8E93;
    font-size: 24px;
    font-weight: 600;
  }
  .app-brand svg {
    width: 28px;
    height: 28px;
    fill: #007AFF;
  }
  .slide-counter {
    background: #E5E5EA;
    color: #3A3A3C;
    font-size: 22px;
    font-weight: 700;
    padding: 6px 18px;
    border-radius: 20px;
  }

  /* Email Metadata Section */
  .mail-meta {
    padding: 30px 40px 22px 40px;
    border-bottom: 1px solid #F2F2F7;
    display: flex;
    align-items: flex-start;
    gap: 22px;
  }
  .avatar {
    width: 78px;
    height: 78px;
    border-radius: 50%;
    background: linear-gradient(135deg, __AVATAR_BG1__, __AVATAR_BG2__);
    color: #FFFFFF;
    font-size: 30px;
    font-weight: 700;
    display: flex;
    justify-content: center;
    align-items: center;
    flex-shrink: 0;
    box-shadow: 0 6px 16px rgba(0,0,0,0.15);
  }
  .meta-content {
    flex-grow: 1;
    display: flex;
    flex-direction: column;
    gap: 5px;
  }
  .meta-row-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }
  .sender-name {
    font-size: 32px;
    font-weight: 700;
    color: #000000;
    letter-spacing: -0.5px;
  }
  .timestamp {
    font-size: 22px;
    font-weight: 500;
    color: #8E8E93;
  }
  .recipient-line {
    font-size: 24px;
    color: #636366;
  }
  .recipient-line span {
    color: #007AFF;
    font-weight: 500;
  }
  .cc-line {
    font-size: 21px;
    color: #8E8E93;
    margin-top: 2px;
  }
  .cc-line span {
    color: #3A3A3C;
    font-weight: 500;
  }

  /* Subject Line */
  .subject-bar {
    padding: 20px 40px;
    border-bottom: 2px solid #F2F2F7;
  }
  .subject-text {
    font-size: 34px;
    font-weight: 800;
    color: #1C1C1E;
    line-height: 1.25;
    letter-spacing: -0.5px;
  }

  /* Body Content */
  .mail-body {
    padding: 36px 40px;
    font-size: 29px;
    line-height: 1.5;
    color: #2C2C2E;
    white-space: pre-wrap;
    font-weight: 400;
  }

  /* Call To Action Footer */
  .swipe-hint {
    margin-top: 40px;
    display: flex;
    align-items: center;
    gap: 14px;
    color: #FFFFFF;
    font-size: 26px;
    font-weight: 600;
    opacity: 0.9;
    letter-spacing: 0.5px;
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
        "id": "email_08",
        "title": "The Mandatory Saturday 5K",
        "day": 8,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the VP makes a Saturday 6 AM charity run mandatory for promotion readiness... 💀 Drop a follow so you don't miss tomorrow's drama at 3 PM 💀 #workplacedrama #corporatelife #toxicboss #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • SATURDAY 5K",
                "slide_num": "1 / 3",
                "initials": "DK",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "Derek Kline",
                "timestamp": "Thursday at 4:18 PM",
                "recipient": "Regional Marketing Team <marketing@apexmedia.com>",
                "cc": "None",
                "subject": "SATURDAY: Annual Apex 5K Charity Fun Run (MANDATORY ATTENDANCE)",
                "body": "Team,\n\nThis Saturday at 6:00 AM sharp is our annual Apex 5K Charity Run downtown. Attendance is technically volunteer-driven on paper, but leadership considers full physical participation a vital test of cultural alignment and promotion readiness.\n\nAnyone who fails to check in at the registration tent by 6:15 AM will have their Q4 professional commitment evaluation docked accordingly. We are a family, and families show up together on Saturdays.\n\nSee everyone on the pavement bright and early.\n\nDerek Kline\nSenior Vice President of Marketing",
                "swipe_text": "SWIPE FOR THE EMPLOYEE REPLY",
                "voice": "en-US-GuyNeural",
                "speech_text": "My vice president sent this email to forty people on Thursday afternoon: Team, this Saturday at 6:00 AM sharp is our annual Apex 5K Charity Run downtown. Attendance is technically volunteer-driven on paper, but leadership considers full physical participation a vital test of cultural alignment and promotion readiness. Anyone who fails to check in at the registration tent by 6:15 AM will have their Q4 professional commitment evaluation docked accordingly. We are a family, and families show up together on Saturdays. See everyone on the pavement bright and early. Derek Kline, Senior Vice President of Marketing."
            },
            {
                "category": "WORKPLACE DRAMA • SATURDAY 5K",
                "slide_num": "2 / 3",
                "initials": "MR",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Marcus Reid",
                "timestamp": "Friday at 9:05 AM",
                "recipient": "Derek Kline <d.kline@apexmedia.com>",
                "cc": "Regional Marketing Team <marketing@apexmedia.com>, HR Inquiries <hr@apexmedia.com>",
                "subject": "RE: SATURDAY: Annual Apex 5K Charity Fun Run (MANDATORY ATTENDANCE)",
                "body": "Derek,\n\nPer company policy section 4.2 and state labor standards, unpaid weekend events cannot be designated as mandatory nor tied directly to performance appraisals or promotion eligibility.\n\nI have pre-arranged family commitments this Saturday and will not be attending. Additionally, three hourly marketing coordinators on this thread have asked whether Saturday's 6:00 AM attendance constitutes overtime pay at 1.5 times their hourly rate.\n\nCould HR please clarify the compensation structure before coordinators arrive tomorrow?\n\nMarcus Reid\nLead Product Marketing Specialist",
                "swipe_text": "SWIPE FOR HR LEADERSHIP RESPONSE",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied on Friday morning, CC'ing the entire team and corporate human resources: Derek, per company policy section 4.2 and state labor standards, unpaid weekend events cannot be designated as mandatory nor tied directly to performance appraisals or promotion eligibility. I have pre-arranged family commitments this Saturday and will not be attending. Additionally, three hourly marketing coordinators on this thread have asked whether Saturday's 6:00 AM attendance constitutes overtime pay at 1.5 times their hourly rate. Could HR please clarify the compensation structure before coordinators arrive tomorrow? Marcus Reid, Lead Product Marketing Specialist."
            },
            {
                "category": "WORKPLACE DRAMA • SATURDAY 5K",
                "slide_num": "3 / 3",
                "initials": "VL",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Victoria Lang",
                "timestamp": "Friday at 1:40 PM",
                "recipient": "Regional Marketing Team <marketing@apexmedia.com>",
                "cc": "Derek Kline <d.kline@apexmedia.com>, Legal Counsel <legal@apexmedia.com>",
                "subject": "OFFICIAL RETRACTION: Saturday Charity Run Attendance Policy",
                "body": "All Marketing Staff,\n\nHuman Resources and Corporate Legal have reviewed Mr. Kline's earlier directive. To be unequivocally clear: Saturday's 5K run is strictly voluntary. Non-attendance will have zero bearing on evaluations, bonuses, or promotion advancement.\n\nManagement is strictly prohibited from tracking or conditioning professional standing on off-the-clock weekend charity participation.\n\nMr. Kline has been scheduled for mandatory leadership compliance retraining on Monday morning.\n\nVictoria Lang\nChief People Officer",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-JennyNeural",
                "speech_text": "Four hours later, the Chief People Officer replied with legal counsel: All marketing staff, Human Resources and Corporate Legal have reviewed Mr. Kline's earlier directive. To be unequivocally clear: Saturday's 5K run is strictly voluntary. Non-attendance will have zero bearing on evaluations, bonuses, or promotion advancement. Management is strictly prohibited from tracking or conditioning professional standing on off-the-clock weekend charity participation. Mr. Kline has been scheduled for mandatory leadership compliance retraining on Monday morning. Victoria Lang, Chief People Officer."
            }
        ]
    },
    {
        "id": "email_09",
        "title": "The Mouse Jiggler Audit",
        "day": 9,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When IT audits your mouse activity during an emergency production outage... 💀 Drop a follow so you don't miss tomorrow's drama at 3 PM 💀 #workplacedrama #remotework #micromanagement #corporateemails #programmerhumor",
        "slides": [
            {
                "category": "REMOTE WORK • KEYSTROKE SURVEILLANCE",
                "slide_num": "1 / 3",
                "initials": "TL",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#5856D6",
                "sender_name": "Todd Larson",
                "timestamp": "Wednesday at 4:45 PM",
                "recipient": "Nathan Chen <n.chen@cloudpulse.io>",
                "cc": "None",
                "subject": "NOTICE OF IRREGULAR WORK ACTIVITY: Keystroke Gap Audit 11/04",
                "body": "Nathan,\n\nOur automated endpoint surveillance telemetry flagged a 38-minute anomaly on your workstation today between 1:15 PM and 1:53 PM. Our sensor detected continuous cursor movement without corresponding keyboard entries.\n\nUsing hardware or software simulation devices like mouse jigglers to simulate active presence while away from your desk is grounds for immediate termination. You are being issued a formal written disciplinary infraction and 45 minutes of docked salary.\n\nExplain this discrepancy by 9:00 AM tomorrow.\n\nTodd Larson\nDirector of IT Compliance & Workplace Security",
                "swipe_text": "SWIPE FOR THE ENGINEER'S REBUTTAL",
                "voice": "en-US-GuyNeural",
                "speech_text": "The IT compliance director sent me this formal warning at four forty-five: Nathan, our automated endpoint surveillance telemetry flagged a 38-minute anomaly on your workstation today between 1:15 PM and 1:53 PM. Our sensor detected continuous cursor movement without corresponding keyboard entries. Using hardware or software simulation devices like mouse jigglers to simulate active presence while away from your desk is grounds for immediate termination. You are being issued a formal written disciplinary infraction and 45 minutes of docked salary. Explain this discrepancy by 9:00 AM tomorrow. Todd Larson, Director of IT Compliance."
            },
            {
                "category": "REMOTE WORK • KEYSTROKE SURVEILLANCE",
                "slide_num": "2 / 3",
                "initials": "NC",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#34C759",
                "sender_name": "Nathan Chen",
                "timestamp": "Wednesday at 5:12 PM",
                "recipient": "Todd Larson <t.larson@cloudpulse.io>",
                "cc": "Samantha Vance (CTO) <s.vance@cloudpulse.io>, Engineering War Room",
                "subject": "RE: NOTICE OF IRREGULAR WORK ACTIVITY: Keystroke Gap Audit 11/04",
                "body": "Todd,\n\nBetween 1:15 PM and 1:53 PM, our primary database cluster suffered a catastrophic replication failure threatening $400,000 in active customer transactions.\n\nI was actively running the incident response war room on an emergency bridge with CTO Samantha Vance. During those 38 minutes, I was reviewing live Grafana telemetry charts—which explains why my mouse was hovering across metrics while listening on voice audio.\n\nAttached are the GitHub commits showing I pushed 1,200 lines of hotfix code to production at 1:54 PM that restored customer checkout.\n\nNathan Chen\nPrincipal Infrastructure Architect",
                "swipe_text": "SWIPE FOR THE CTO INTERVENTION",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied within twenty minutes, CC'ing our Chief Technology Officer: Todd, between 1:15 PM and 1:53 PM, our primary database cluster suffered a catastrophic replication failure threatening four hundred thousand dollars in active customer transactions. I was actively running the incident response war room on an emergency bridge with CTO Samantha Vance. During those 38 minutes, I was reviewing live Grafana telemetry charts—which explains why my mouse was hovering across metrics while listening on voice audio. Attached are the GitHub commits showing I pushed twelve hundred lines of hotfix code to production at 1:54 PM that restored customer checkout. Nathan Chen, Principal Infrastructure Architect."
            },
            {
                "category": "REMOTE WORK • KEYSTROKE SURVEILLANCE",
                "slide_num": "3 / 3",
                "initials": "SV",
                "avatar_bg1": "#FF2D55",
                "avatar_bg2": "#FF9500",
                "sender_name": "Samantha Vance",
                "timestamp": "Wednesday at 5:35 PM",
                "recipient": "Todd Larson <t.larson@cloudpulse.io>",
                "cc": "Nathan Chen <n.chen@cloudpulse.io>, Executive Committee",
                "subject": "RE: NOTICE OF IRREGULAR WORK ACTIVITY: Keystroke Gap Audit 11/04",
                "body": "Todd,\n\nNathan literally saved the company half a million dollars this afternoon while you were calculating cursor movements.\n\nThe disciplinary infraction is expunged immediately. Furthermore, IT surveillance tracking on the entire core engineering department is suspended indefinitely pending an executive audit.\n\nIf you ever attempt to dock the pay of an engineer who is single-handedly saving production during an active Sev-1 outage again, you will be the one explaining your productivity to HR.\n\nSamantha Vance\nChief Technology Officer",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-JennyNeural",
                "speech_text": "Our CTO responded twenty minutes later: Todd, Nathan literally saved the company half a million dollars this afternoon while you were calculating cursor movements. The disciplinary infraction is expunged immediately. Furthermore, IT surveillance tracking on the entire core engineering department is suspended indefinitely pending an executive audit. If you ever attempt to dock the pay of an engineer who is single-handedly saving production during an active Sev-1 outage again, you will be the one explaining your productivity to HR. Samantha Vance, Chief Technology Officer."
            }
        ]
    },
    {
        "id": "email_10",
        "title": "The Stolen Lunch Fingerprint Threat",
        "day": 10,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the office manager threatens camera audits over a gluten-free lemon bar... 💀 Drop a follow so you don't miss tomorrow's drama at 3 PM 💀 #workplacedrama #officepolitics #corporatelife #breakroomdrama #toxicworkplace",
        "slides": [
            {
                "category": "OFFICE POLITICS • BREAKROOM AUDIT",
                "slide_num": "1 / 3",
                "initials": "BM",
                "avatar_bg1": "#FF9500",
                "avatar_bg2": "#FF3B30",
                "sender_name": "Brenda Miller",
                "timestamp": "Tuesday at 1:15 PM",
                "recipient": "Floor 4 All Staff <floor4@vanguardcorp.com>",
                "cc": "Building Security <security@vanguardcorp.com>",
                "subject": "URGENT & UNACCEPTABLE: Theft of Private Dietary Pastries from 4th Floor Refrigerator",
                "body": "To Everyone on Floor 4,\n\nAt 12:45 PM today, an artisan lemon tart clearly intended for my personal gluten-sensitive dietary needs was taken from the main refrigerator and consumed. This is outright petty theft and a gross violation of workplace ethics.\n\nI have already requested building security review all CCTV corridor footage between 11:30 AM and 1:00 PM. The culprit has until 4:00 PM today to leave $18.50 cash on my desk and an apology letter, or I will file formal grand misconduct charges with HR.\n\nBrenda Miller\nSenior Facilities Coordinator",
                "swipe_text": "SWIPE FOR THE DIRECTOR'S REPLY",
                "voice": "en-US-JennyNeural",
                "speech_text": "The facilities coordinator blasted this email to eighty people on our floor: To everyone on Floor 4, at 12:45 PM today, an artisan lemon tart clearly intended for my personal gluten-sensitive dietary needs was taken from the main refrigerator and consumed. This is outright petty theft and a gross violation of workplace ethics. I have already requested building security review all CCTV corridor footage between 11:30 AM and 1:00 PM. The culprit has until 4:00 PM today to leave eighteen dollars and fifty cents cash on my desk and an apology letter, or I will file formal grand misconduct charges with HR. Brenda Miller, Senior Facilities Coordinator."
            },
            {
                "category": "OFFICE POLITICS • BREAKROOM AUDIT",
                "slide_num": "2 / 3",
                "initials": "RT",
                "avatar_bg1": "#5856D6",
                "avatar_bg2": "#007AFF",
                "sender_name": "Robert Torres",
                "timestamp": "Tuesday at 1:52 PM",
                "recipient": "Brenda Miller <b.miller@vanguardcorp.com>",
                "cc": "Floor 4 All Staff <floor4@vanguardcorp.com>, Facilities Management",
                "subject": "RE: URGENT & UNACCEPTABLE: Theft of Private Dietary Pastries from 4th Floor Refrigerator",
                "body": "Brenda,\n\nI ate the lemon tart. It was placed inside an unmarked generic bakery box on the top shelf next to the company-provided milk cartons with a sticky note that read: 'Leftover catering - please enjoy!'\n\nIf that was your personal lunch, leaving an explicit invitation on the box in the shared public refrigerator was perhaps an unfortunate miscommunication.\n\nHowever, threatening eighty colleagues with security camera audits over a pastry you mislabeled seems wildly disproportionate to the situation.\n\nRobert Torres\nDirector of Operations",
                "swipe_text": "SWIPE FOR THE CORPORATE CARD EXPOSURE",
                "voice": "en-US-BrianNeural",
                "speech_text": "Our Operations Director replied all forty minutes later: Brenda, I ate the lemon tart. It was placed inside an unmarked generic bakery box on the top shelf next to the company-provided milk cartons with a sticky note that read: Leftover catering - please enjoy! If that was your personal lunch, leaving an explicit invitation on the box in the shared public refrigerator was perhaps an unfortunate miscommunication. However, threatening eighty colleagues with security camera audits over a pastry you mislabeled seems wildly disproportionate to the situation. Robert Torres, Director of Operations."
            },
            {
                "category": "OFFICE POLITICS • BREAKROOM AUDIT",
                "slide_num": "3 / 3",
                "initials": "CW",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Claire Whitfield",
                "timestamp": "Tuesday at 2:30 PM",
                "recipient": "Brenda Miller <b.miller@vanguardcorp.com>",
                "cc": "Robert Torres <r.torres@vanguardcorp.com>, Internal Audit",
                "subject": "RE: URGENT & UNACCEPTABLE: Theft of Private Dietary Pastries from 4th Floor Refrigerator",
                "body": "Brenda,\n\nInternal Audit has reviewed the bakery receipt for those lemon tarts after receiving an automated flag from building security.\n\nThe entire $160 bakery order was charged directly to the Floor 4 Corporate Facilities Expense Card under 'Client Meeting Hospitality' at 9:15 AM this morning.\n\nSince company funds purchased those pastries, they were indeed corporate property for all staff. Please bring your corporate card to Finance room 302 immediately for revocation.\n\nClaire Whitfield\nVP of Corporate Governance",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-JennyNeural",
                "speech_text": "Then Corporate Internal Audit stepped in: Brenda, Internal Audit has reviewed the bakery receipt for those lemon tarts after receiving an automated flag from building security. The entire one hundred sixty dollar bakery order was charged directly to the Floor 4 Corporate Facilities Expense Card under Client Meeting Hospitality at 9:15 AM this morning. Since company funds purchased those pastries, they were indeed corporate property for all staff. Please bring your corporate card to Finance room 302 immediately for revocation. Claire Whitfield, VP of Corporate Governance."
            }
        ]
    },
    {
        "id": "email_11",
        "title": "The 80-Hour Salary Exemption Trap",
        "day": 11,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the district manager orders salaried managers to work 80 hours of cashier shifts for free... 💀 Drop a follow so you don't miss tomorrow's drama at 3 PM 💀 #workplacerevenge #laborlaws #maliciouscompliance #corporateemails #retailproblems",
        "slides": [
            {
                "category": "RETAIL DRAMA • SALARY EXEMPTION ABUSE",
                "slide_num": "1 / 3",
                "initials": "GS",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#AF52DE",
                "sender_name": "Gordon Sterling",
                "timestamp": "Wednesday at 7:15 PM",
                "recipient": "District Store Managers <district4@novaretail.com>",
                "cc": "None",
                "subject": "MANDATORY COVERAGE: Q4 Overtime Freeze & Store Manager Shifts",
                "body": "Managers,\n\nTo ensure our district hits Q4 profitability targets, all hourly part-time overtime is capped at zero hours starting immediately. Because three assistant cashiers called out at Store 104, Store Managers are required to cover all vacant cashier shifts.\n\nAs exempt salaried leaders, you do not receive overtime pay regardless of hours worked. I expect each of you to log 75 to 80 hours this week between stocking shelves and working registers.\n\nTrue leaders don't count hours when the company needs them. Schedules are updated in the portal.\n\nGordon Sterling\nDistrict Operations Manager",
                "swipe_text": "SWIPE FOR THE LABOR LAW REBUTTAL",
                "voice": "en-US-GuyNeural",
                "speech_text": "Our district manager sent this to all store managers on Wednesday evening: Managers, to ensure our district hits Q4 profitability targets, all hourly part-time overtime is capped at zero hours starting immediately. Because three assistant cashiers called out at Store 104, Store Managers are required to cover all vacant cashier shifts. As exempt salaried leaders, you do not receive overtime pay regardless of hours worked. I expect each of you to log 75 to 80 hours this week between stocking shelves and working registers. True leaders don't count hours when the company needs them. Schedules are updated in the portal. Gordon Sterling, District Operations Manager."
            },
            {
                "category": "RETAIL DRAMA • SALARY EXEMPTION ABUSE",
                "slide_num": "2 / 3",
                "initials": "KH",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Kyle Henderson",
                "timestamp": "Thursday at 8:20 AM",
                "recipient": "Gordon Sterling <g.sterling@novaretail.com>",
                "cc": "District Store Managers <district4@novaretail.com>, Corporate Legal <legal@novaretail.com>",
                "subject": "RE: MANDATORY COVERAGE: Q4 Overtime Freeze & Store Manager Shifts",
                "body": "Gordon,\n\nUnder the Fair Labor Standards Act duties test, an employee only maintains exempt executive status if their primary duty consists of managerial responsibilities. If over 50% of our weekly working hours are spent on non-exempt manual duties such as ringing cash registers and unloading pallets, our legal exemption is nullified.\n\nAssigning salaried managers 45 hours of cashier shifts alongside our 40 administrative hours converts us to non-exempt status under federal law, entitling us to mandatory overtime at time-and-a-half.\n\nPlease confirm our adjusted overtime pay rate before tomorrow's shifts.\n\nKyle Henderson\nStore Manager #104",
                "swipe_text": "SWIPE FOR LEGAL'S EMERGENCY HALT",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied on Thursday morning, copying corporate legal: Gordon, under the Fair Labor Standards Act duties test, an employee only maintains exempt executive status if their primary duty consists of managerial responsibilities. If over 50% of our weekly working hours are spent on non-exempt manual duties such as ringing cash registers and unloading pallets, our legal exemption is nullified. Assigning salaried managers 45 hours of cashier shifts alongside our 40 administrative hours converts us to non-exempt status under federal law, entitling us to mandatory overtime at time-and-a-half. Please confirm our adjusted overtime pay rate before tomorrow's shifts. Kyle Henderson, Store Manager."
            },
            {
                "category": "RETAIL DRAMA • SALARY EXEMPTION ABUSE",
                "slide_num": "3 / 3",
                "initials": "EM",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Eleanor Moore",
                "timestamp": "Thursday at 11:05 AM",
                "recipient": "Gordon Sterling <g.sterling@novaretail.com>",
                "cc": "District Store Managers <district4@novaretail.com>, Executive VP Operations",
                "subject": "IMMEDIATE DIRECTIVE: Rescission of Managerial Shift Reallocations",
                "body": "Gordon,\n\nCorporate Legal is immediately rescinding your shift mandates across District 4. Mandating salaried managers to absorb full-time frontline manual labor shifts exposes the company to catastrophic class-action FLSA wage misclassification liabilities.\n\nOvertime restrictions for hourly staff at Store 104 are immediately lifted. You are authorized to hire two temporary cashiers at premium rate.\n\nDo not attempt to alter statutory wage classifications to make up for district staffing deficits.\n\nEleanor Moore\nGeneral Counsel & VP of Labor Compliance",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-JennyNeural",
                "speech_text": "Corporate General Counsel responded within three hours: Gordon, Corporate Legal is immediately rescinding your shift mandates across District 4. Mandating salaried managers to absorb full-time frontline manual labor shifts exposes the company to catastrophic class-action FLSA wage misclassification liabilities. Overtime restrictions for hourly staff at Store 104 are immediately lifted. You are authorized to hire two temporary cashiers at premium rate. Do not attempt to alter statutory wage classifications to make up for district staffing deficits. Eleanor Moore, General Counsel & VP of Labor Compliance."
            }
        ]
    },
    {
        "id": "email_12",
        "title": "The Client Dinner $800 Wine Split",
        "day": 12,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the senior partner orders two $400 bottles of wine and tries to split it with the junior associates... 💀 Drop a follow so you don't miss tomorrow's drama at 3 PM 💀 #corporatelife #workplacedrama #consultinghumor #pettyboss #financehumor",
        "slides": [
            {
                "category": "CORPORATE DINNER • EXPENSE SPLIT",
                "slide_num": "1 / 3",
                "initials": "PB",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#FF2D55",
                "sender_name": "Preston Burke",
                "timestamp": "Friday at 9:30 AM",
                "recipient": "Associate Project Team <team-chicago@stratfordcap.com>",
                "cc": "None",
                "subject": "EXPENSE SETTLEMENT: Client Celebration Dinner at Prime & Provisions",
                "body": "Team,\n\nFantastic job closing the Q3 acquisition yesterday. Dinner was wonderful. Because our departmental entertainment cap is strictly $500 per event, the total dinner tab exceeded our allowance by $1,280.\n\nI have submitted the $500 corporate reimbursement. For the remaining $1,280 balance, I have sent Splitwise payment requests of $320 each to the four associates who attended (David, Sarah, Liam, and Chloe).\n\nPlease settle these requests by 2:00 PM today so I can balance my personal credit card.\n\nPreston Burke\nSenior Managing Partner",
                "swipe_text": "SWIPE FOR THE ASSOCIATE'S RECEIPT BREAKDOWN",
                "voice": "en-US-GuyNeural",
                "speech_text": "Our Senior Managing Partner emailed the junior team Friday morning: Team, fantastic job closing the Q3 acquisition yesterday. Dinner was wonderful. Because our departmental entertainment cap is strictly $500 per event, the total dinner tab exceeded our allowance by $1,280. I have submitted the $500 corporate reimbursement. For the remaining $1,280 balance, I have sent Splitwise payment requests of $320 each to the four associates who attended: David, Sarah, Liam, and Chloe. Please settle these requests by 2:00 PM today so I can balance my personal credit card. Preston Burke, Senior Managing Partner."
            },
            {
                "category": "CORPORATE DINNER • EXPENSE SPLIT",
                "slide_num": "2 / 3",
                "initials": "DL",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#34C759",
                "sender_name": "David Lawson",
                "timestamp": "Friday at 10:15 AM",
                "recipient": "Preston Burke <p.burke@stratfordcap.com>",
                "cc": "Associate Project Team <team-chicago@stratfordcap.com>, Accounting Inquiries",
                "subject": "RE: EXPENSE SETTLEMENT: Client Celebration Dinner at Prime & Provisions",
                "body": "Preston,\n\nI reviewed the itemized dinner receipt from last night. The four associates each ordered a $26 entrée salad and drank complimentary ice water, totaling $104 combined.\n\nThe excess $1,280 balance consisted entirely of two bottles of 2018 Napa Cabernet Sauvignon ($420 each) and a round of single-malt scotch that you personally ordered for yourself and the client.\n\nAsking junior associates earning entry-level salaries to subsidize $320 of executive wine that they did not consume is unreasonable. We are happy to contribute $26 for our meals.\n\nDavid Lawson\nFinancial Analyst",
                "swipe_text": "SWIPE FOR CHIEF FINANCIAL OFFICER VERDICT",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied, attaching the itemized receipt: Preston, I reviewed the itemized dinner receipt from last night. The four associates each ordered a $26 entrée salad and drank complimentary ice water, totaling $104 combined. The excess $1,280 balance consisted entirely of two bottles of 2018 Napa Cabernet Sauvignon at $420 each and a round of single-malt scotch that you personally ordered for yourself and the client. Asking junior associates earning entry-level salaries to subsidize $320 of executive wine that they did not consume is unreasonable. We are happy to contribute $26 for our meals. David Lawson, Financial Analyst."
            },
            {
                "category": "CORPORATE DINNER • EXPENSE SPLIT",
                "slide_num": "3 / 3",
                "initials": "HK",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Helena Vance",
                "timestamp": "Friday at 11:45 AM",
                "recipient": "Preston Burke <p.burke@stratfordcap.com>",
                "cc": "David Lawson <d.lawson@stratfordcap.com>, Executive Compensation",
                "subject": "RE: EXPENSE SETTLEMENT: Client Celebration Dinner at Prime & Provisions",
                "body": "Preston,\n\nAttempting to crowdsource your executive wine bill to junior first-year analysts is an extraordinary breach of professional standards.\n\nFinance has canceled all four Splitwise requests. The remaining $1,280 balance will be absorbed directly from your personal Partner Executive Discretionary Draw account.\n\nUnder no circumstances are junior staff members ever to be invoiced for executive client entertainment.\n\nHelena Vance\nChief Financial Officer",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-JennyNeural",
                "speech_text": "An hour later, the Chief Financial Officer stepped in: Preston, attempting to crowdsource your executive wine bill to junior first-year analysts is an extraordinary breach of professional standards. Finance has canceled all four Splitwise requests. The remaining $1,280 balance will be absorbed directly from your personal Partner Executive Discretionary Draw account. Under no circumstances are junior staff members ever to be invoiced for executive client entertainment. Helena Vance, Chief Financial Officer."
            }
        ]
    },
    {
        "id": "email_13",
        "title": "The Pager Call During Surgery",
        "day": 13,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the project manager blows up your phone while you're literally on the hospital gurney... 💀 Drop a follow so you don't miss tomorrow's drama at 3 PM 💀 #workplacedrama #badbosses #micromanagement #corporateemails #programmerlife",
        "slides": [
            {
                "category": "MEDICAL LEAVE • ON-CALL HARASSMENT",
                "slide_num": "1 / 3",
                "initials": "RW",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "Rick Wallace",
                "timestamp": "Thursday at 8:40 AM",
                "recipient": "Ethan Bailey <e.bailey@apexsystems.com>",
                "cc": "None",
                "subject": "CRITICAL EMERGENCY: Need Staging Cluster Credentials IMMEDIATELY",
                "body": "Ethan,\n\nI have called your personal cell five times in the last twenty minutes. The client QA demo is in forty-five minutes and nobody on the scrum team has the updated AWS staging key. You were supposed to document this before leaving.\n\nI don't care that you have a medical appointment this morning—taking two minutes to email a password is basic professional courtesy. If this client demo fails, you will be held accountable for the revenue loss.\n\nPick up your phone.\n\nRick Wallace\nSenior Technical Project Manager",
                "swipe_text": "SWIPE FOR THE SPOUSE'S HOSPITAL REPLY",
                "voice": "en-US-GuyNeural",
                "speech_text": "My project manager sent this email and called my phone five times on Thursday morning: Ethan, I have called your personal cell five times in the last twenty minutes. The client QA demo is in forty-five minutes and nobody on the scrum team has the updated AWS staging key. You were supposed to document this before leaving. I don't care that you have a medical appointment this morning—taking two minutes to email a password is basic professional courtesy. If this client demo fails, you will be held accountable for the revenue loss. Pick up your phone. Rick Wallace, Senior Technical Project Manager."
            },
            {
                "category": "MEDICAL LEAVE • ON-CALL HARASSMENT",
                "slide_num": "2 / 3",
                "initials": "LB",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#5856D6",
                "sender_name": "Laura Bailey",
                "timestamp": "Thursday at 9:02 AM",
                "recipient": "Rick Wallace <r.wallace@apexsystems.com>",
                "cc": "HR Medical Leave <leave@apexsystems.com>, CTO Office",
                "subject": "RE: CRITICAL EMERGENCY: Need Staging Cluster Credentials IMMEDIATELY",
                "body": "Rick,\n\nThis is Ethan's wife, Laura. Ethan is currently under general anesthesia in surgical recovery following emergency knee surgery that was formally approved by HR four weeks ago.\n\nFurthermore, Ethan submitted the AWS credentials to your shared Confluence repository on Monday at 3:15 PM and tagged you in the ticket. Perhaps if you checked your own project documentation, you would not be harassing a surgical patient on his hospital gurney.\n\nDo not contact this phone again while Ethan is on medical leave.\n\nLaura Bailey",
                "swipe_text": "SWIPE FOR THE CEO INTERVENTION",
                "voice": "en-US-JennyNeural",
                "speech_text": "My wife responded from my laptop in the hospital waiting room: Rick, this is Ethan's wife, Laura. Ethan is currently under general anesthesia in surgical recovery following emergency knee surgery that was formally approved by HR four weeks ago. Furthermore, Ethan submitted the AWS credentials to your shared Confluence repository on Monday at 3:15 PM and tagged you in the ticket. Perhaps if you checked your own project documentation, you would not be harassing a surgical patient on his hospital gurney. Do not contact this phone again while Ethan is on medical leave. Laura Bailey."
            },
            {
                "category": "MEDICAL LEAVE • ON-CALL HARASSMENT",
                "slide_num": "3 / 3",
                "initials": "JM",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Jason Mercer",
                "timestamp": "Thursday at 10:15 AM",
                "recipient": "Rick Wallace <r.wallace@apexsystems.com>",
                "cc": "Laura Bailey, Ethan Bailey <e.bailey@apexsystems.com>, Executive Leadership",
                "subject": "RE: CRITICAL EMERGENCY: Need Staging Cluster Credentials IMMEDIATELY",
                "body": "Rick,\n\nLaura is correct. I personally checked Confluence and the staging credentials have been sitting in the project folder since Monday afternoon.\n\nHarassing an employee during approved surgical leave and threatening their employment while they are under anesthesia is entirely unacceptable behavior at Apex. You are removed from project leadership effective immediately.\n\nLaura, please extend our deepest apologies to Ethan. His recovery time is protected and fully paid.\n\nJason Mercer\nChief Executive Officer",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-BrianNeural",
                "speech_text": "An hour later, the CEO discovered the thread: Rick, Laura is correct. I personally checked Confluence and the staging credentials have been sitting in the project folder since Monday afternoon. Harassing an employee during approved surgical leave and threatening their employment while they are under anesthesia is entirely unacceptable behavior at Apex. You are removed from project leadership effective immediately. Laura, please extend our deepest apologies to Ethan. His recovery time is protected and fully paid. Jason Mercer, Chief Executive Officer."
            }
        ]
    },
    {
        "id": "email_14",
        "title": "The $50K Noncompete Threat",
        "day": 14,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the boutique agency owner threatens a $50K lawsuit because you took a job at a local bakery... 💀 Drop a follow so you don't miss tomorrow's drama at 3 PM 💀 #workplacedrama #legalrevenge #noncompete #toxicboss #corporateemails",
        "slides": [
            {
                "category": "EMPLOYMENT LAW • NON-COMPETE EXTORTION",
                "slide_num": "1 / 3",
                "initials": "CT",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF2D55",
                "sender_name": "Charles Vance-Thorpe",
                "timestamp": "Monday at 11:10 AM",
                "recipient": "Emma Collins <emma.c.design@gmail.com>",
                "cc": "Legal <legal@vancemedia.com>",
                "subject": "DEMAND LETTER: Violation of Restrictive Covenant & Immediate $50,000 Liquidated Damages",
                "body": "Emma,\n\nIt has come to our attention via LinkedIn that you have accepted a position as Social Media Coordinator at Sweet Harvest Bakery. As a former junior production designer at Vance Media, section 14 of your onboarding contract prohibits you from working for any enterprise engaging in graphic design or advertising within a 150-mile radius for two years.\n\nThis constitutes a willful breach of covenant. You must resign from Sweet Harvest by 5:00 PM Wednesday, or our firm will file an emergency injunction and demand $50,000 in contractual liquidated damages.\n\nCharles Vance-Thorpe\nManaging Principal, Vance Media Group",
                "swipe_text": "SWIPE FOR THE ATTORNEY RESPONSE",
                "voice": "en-US-GuyNeural",
                "speech_text": "My former agency owner sent this legal threat after I left my junior design job: Emma, it has come to our attention via LinkedIn that you have accepted a position as Social Media Coordinator at Sweet Harvest Bakery. As a former junior production designer at Vance Media, section 14 of your onboarding contract prohibits you from working for any enterprise engaging in graphic design or advertising within a 150-mile radius for two years. This constitutes a willful breach of covenant. You must resign from Sweet Harvest by 5:00 PM Wednesday, or our firm will file an emergency injunction and demand $50,000 in contractual liquidated damages. Charles Vance-Thorpe, Managing Principal."
            },
            {
                "category": "EMPLOYMENT LAW • NON-COMPETE EXTORTION",
                "slide_num": "2 / 3",
                "initials": "SM",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Sarah Miller, Esq.",
                "timestamp": "Tuesday at 2:15 PM",
                "recipient": "Charles Vance-Thorpe <c.thorpe@vancemedia.com>",
                "cc": "Emma Collins, State Bar Association",
                "subject": "RE: DEMAND LETTER: Violation of Restrictive Covenant",
                "body": "Mr. Vance-Thorpe,\n\nI represent Emma Collins. Your demand letter is legally baseless and constitutes frivolous bad-faith intimidation. Under established state law and FTC guidelines, non-compete clauses applied to junior hourly employees earning under $50,000 without trade secret access are legally void and unenforceable.\n\nA family-owned artisan bakery selling sourdough bread does not compete with a high-end corporate B2B marketing firm.\n\nIf you initiate frivolous legal action or contact Ms. Collins' new employer, we will immediately countersue for tortious interference with business relations and statutory attorney fees.\n\nSarah Miller, Esq.\nLabor & Employment Counsel",
                "swipe_text": "SWIPE FOR THE FINAL RETRACTION",
                "voice": "en-US-JennyNeural",
                "speech_text": "My attorney replied the next afternoon: Mr. Vance-Thorpe, I represent Emma Collins. Your demand letter is legally baseless and constitutes frivolous bad-faith intimidation. Under established state law and FTC guidelines, non-compete clauses applied to junior hourly employees earning under fifty thousand dollars without trade secret access are legally void and unenforceable. A family-owned artisan bakery selling sourdough bread does not compete with a high-end corporate B2B marketing firm. If you initiate frivolous legal action or contact Ms. Collins' new employer, we will immediately countersue for tortious interference with business relations and statutory attorney fees. Sarah Miller, Attorney at Law."
            },
            {
                "category": "EMPLOYMENT LAW • NON-COMPETE EXTORTION",
                "slide_num": "3 / 3",
                "initials": "CT",
                "avatar_bg1": "#8E8E93",
                "avatar_bg2": "#636366",
                "sender_name": "Charles Vance-Thorpe",
                "timestamp": "Wednesday at 9:45 AM",
                "recipient": "Sarah Miller, Esq. <smiller@millerlaborlaw.com>",
                "cc": "Emma Collins",
                "subject": "RE: DEMAND LETTER: Violation of Restrictive Covenant",
                "body": "Ms. Miller,\n\nFollowing internal legal review with outside counsel, Vance Media Group has decided not to pursue enforcement of the non-compete provision in this specific instance.\n\nConsider our previous letter formally withdrawn. We wish Ms. Collins the best in her future endeavors.\n\nCharles Vance-Thorpe\nManaging Principal",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-BrianNeural",
                "speech_text": "The agency owner folded less than twenty-four hours later: Ms. Miller, following internal legal review with outside counsel, Vance Media Group has decided not to pursue enforcement of the non-compete provision in this specific instance. Consider our previous letter formally withdrawn. We wish Ms. Collins the best in her future endeavors. Charles Vance-Thorpe, Managing Principal."
            }
        ]
    }
]

def render_html_to_png(html_content, out_png_path):
    tmp_html = f"/tmp/render_slide_{os.getpid()}_{hash(html_content) % 100000}.html"
    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    cmd = [
        "google-chrome",
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--window-size=1080,1920",
        f"--screenshot={out_png_path}",
        f"file://{tmp_html}"
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if os.path.exists(tmp_html):
        os.remove(tmp_html)

def generate_tts_audio(text, voice, out_mp3_path, retries=3):
    cmd = [
        EDGE_TTS_BIN,
        "--voice", voice,
        "--text", text,
        "--write-media", out_mp3_path
    ]
    for attempt in range(1, retries + 1):
        try:
            subprocess.run(cmd, check=True)
            if os.path.exists(out_mp3_path) and os.path.getsize(out_mp3_path) > 1000:
                return
        except Exception as e:
            print(f"    ⚠️ TTS attempt {attempt}/{retries} failed: {e}. Retrying in 2s...")
            import time
            time.sleep(2)
    raise RuntimeError(f"Failed to generate TTS audio for: {text[:50]}...")

def get_audio_duration(audio_path):
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        audio_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return float(result.stdout.strip())

def render_story_video(story):
    story_id = story["id"]
    final_output = OUT_DIR / f"{story_id}_{story['title'].lower().replace(' ', '_').replace('\'', '').replace('$', '').replace('-', '_')}.mp4"
    
    if final_output.exists() and final_output.stat().st_size > 100000:
        total_dur = get_audio_duration(str(final_output))
        print(f"⏩ Video already exists: {final_output.name} ({total_dur:.1f}s)")
        return {
            "id": story["id"],
            "title": story["title"],
            "file_path": str(final_output),
            "tiktok_caption": story["tiktok_caption"],
            "day": story["day"],
            "hour": story["hour"],
            "min": story["min"],
            "duration_seconds": round(total_dur, 1)
        }

    print(f"\n=======================================================")
    print(f"🎬 Processing: {story_id} - {story['title']}")
    print(f"=======================================================")
    
    work_dir = Path(f"/tmp/{story_id}_work")
    work_dir.mkdir(parents=True, exist_ok=True)
    
    segment_files = []
    
    for i, slide in enumerate(story["slides"], start=1):
        print(f"  Rendering Slide {i}/3 ({slide['sender_name']})...")
        
        # 1. Fill HTML template
        html = HTML_TEMPLATE
        html = html.replace("__CATEGORY__", slide["category"])
        html = html.replace("__SLIDE_NUM__", slide["slide_num"])
        html = html.replace("__INITIALS__", slide["initials"])
        html = html.replace("__AVATAR_BG1__", slide["avatar_bg1"])
        html = html.replace("__AVATAR_BG2__", slide["avatar_bg2"])
        html = html.replace("__SENDER_NAME__", slide["sender_name"])
        html = html.replace("__TIMESTAMP__", slide["timestamp"])
        html = html.replace("__RECIPIENT__", slide["recipient"])
        if slide["cc"] != "None":
            cc_html = f'<div class="cc-line">Cc: <span>{slide["cc"]}</span></div>'
        else:
            cc_html = ''
        html = html.replace("__CC_HTML__", cc_html)
        html = html.replace("__SUBJECT__", slide["subject"])
        html = html.replace("__BODY__", slide["body"])
        html = html.replace("__SWIPE_TEXT__", slide["swipe_text"])
        
        png_path = str(work_dir / f"slide_{i}.png")
        render_html_to_png(html, png_path)
        
        # 2. Generate Audio
        raw_mp3_path = str(work_dir / f"slide_{i}_raw.mp3")
        generate_tts_audio(slide["speech_text"], slide["voice"], raw_mp3_path)
        
        duration = get_audio_duration(raw_mp3_path)
        # Add 0.8s tail pause for natural reading transition
        padded_mp3_path = str(work_dir / f"slide_{i}_padded.mp3")
        subprocess.run([
            "ffmpeg", "-y", "-i", raw_mp3_path,
            "-af", "apad=pad_dur=0.8",
            padded_mp3_path
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        total_slide_dur = duration + 0.8
        
        # 3. Create MP4 segment with image + audio
        seg_mp4 = str(work_dir / f"seg_{i}.mp4")
        subprocess.run([
            "ffmpeg", "-y",
            "-loop", "1", "-i", png_path,
            "-i", padded_mp3_path,
            "-c:v", "libx264", "-tune", "stillimage",
            "-c:a", "aac", "-b:a", "192k",
            "-pix_fmt", "yuv420p",
            "-t", str(total_slide_dur),
            seg_mp4
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        segment_files.append(seg_mp4)
        print(f"    ✅ Slide {i} complete: {total_slide_dur:.1f}s")
        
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
    print(f"🚀 Starting Email Drama Batch 2 Engine (Emails 08-14)...")
    schedule_data = []
    
    for story in STORIES:
        meta = render_story_video(story)
        schedule_data.append(meta)
        
    sched_json_path = OUT_DIR / "email_drama_batch2_schedule.json"
    with open(sched_json_path, "w", encoding="utf-8") as f:
        json.dump(schedule_data, f, indent=2)
        
    print(f"\n=======================================================")
    print(f"✅ All 7 Email Drama Videos successfully rendered!")
    print(f"📁 Video Directory: {OUT_DIR}")
    print(f"📋 Schedule Plan: {sched_json_path}")
    print(f"=======================================================")

if __name__ == "__main__":
    main()
