#!/usr/bin/env python3
"""
Workplace Email Drama - Batch 4 Engine for FourLights (@fourlights_main)
Generates high-retention 1080x1920 MP4 vertical videos for Nov 24 - Nov 28 (Emails 22-26)
- Modern iOS Mail Client visual styling
- High-res Chrome headless rendering
- Natural dual/triple-voice narration with edge-tts
- Dynamic subtle slow zoom & transitions
"""

import os
import sys
import subprocess
import json
import shutil
from pathlib import Path

OUT_DIR = Path("/home/jeremy/PhoneShare/email_drama_batch4")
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
    color: #007AFF;
  }
  .cc-line {
    font-size: 20px;
    color: #8E8E93;
  }
  .cc-line span {
    color: #1C1C1E;
    font-weight: 500;
  }

  /* Subject Line */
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
        "id": "email_22",
        "title": "The Mandatory Thanksgiving Gratitude Video Audit",
        "day": 24,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When HR demands everyone record a 2-minute video thanking the executives over Thanksgiving... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #toxicboss #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • HOLIDAY VIDEO",
                "slide_num": "1 / 3",
                "initials": "BH",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "Brenda Hayes",
                "timestamp": "Monday at 9:15 AM",
                "recipient": "All Staff <all-staff@vanguardglobal.com>",
                "cc": "None",
                "subject": "MANDATORY: Thanksgiving Leadership Appreciation Video (Due Wednesday)",
                "body": "Team,\n\nTo celebrate executive vision heading into the new fiscal year, all salaried employees are required to record and submit a 2-minute selfie video expressing personal gratitude to our C-suite leadership team.\n\nThese clips will be compiled for the upcoming board of directors gala. Anyone who fails to upload their video by Wednesday at 5 PM will forfeit their annual $100 company Thanksgiving grocery voucher.\n\nLet's show our leadership how much we value their guidance!\n\nBrenda Hayes\nDirector of People & Culture",
                "swipe_text": "SWIPE FOR THE SENIOR ADMIN REPLY",
                "voice": "en-US-AriaNeural",
                "speech_text": "My HR director sent this email to over two hundred employees on Monday morning: Team, to celebrate executive vision heading into the new fiscal year, all salaried employees are required to record and submit a 2-minute selfie video expressing personal gratitude to our C-suite leadership team. These clips will be compiled for the upcoming board of directors gala. Anyone who fails to upload their video by Wednesday at 5 PM will forfeit their annual $100 company Thanksgiving grocery voucher. Let's show our leadership how much we value their guidance! Brenda Hayes, Director of People and Culture."
            },
            {
                "category": "WORKPLACE DRAMA • HOLIDAY VIDEO",
                "slide_num": "2 / 3",
                "initials": "MC",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Marcus Cole",
                "timestamp": "Monday at 11:30 AM",
                "recipient": "Brenda Hayes <b.hayes@vanguardglobal.com>",
                "cc": "All Staff <all-staff@vanguardglobal.com>, Legal & Compliance <legal-compliance@vanguardglobal.com>",
                "subject": "RE: MANDATORY: Thanksgiving Leadership Appreciation Video (Due Wednesday)",
                "body": "Brenda,\n\nPer company policy section 14.2 regarding commercial media usage, requiring employees to record video likenesses for external presentations constitutes commercial talent licensing.\n\nOur corporate vendor standard specifies a minimum $250 promotional appearance fee per employee. Furthermore, producing video outside working hours triggers mandatory off-the-clock overtime premiums.\n\nI have calculated the total compliance cost across 220 employees ($55,000 in appearance fees plus overtime). Please provide the accounting project code so staff can invoice the board gala production budget before recording.\n\nMarcus Cole\nSenior Systems Architect",
                "swipe_text": "SWIPE FOR THE CEO INTERVENTION",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied before noon, CC'ing all two hundred employees and corporate legal: Brenda, per company policy section 14.2 regarding commercial media usage, requiring employees to record video likenesses for external presentations constitutes commercial talent licensing. Our corporate vendor standard specifies a minimum $250 promotional appearance fee per employee. Furthermore, producing video outside working hours triggers mandatory off-the-clock overtime premiums. I have calculated the total compliance cost across 220 employees: $55,000 in appearance fees plus overtime. Please provide the accounting project code so staff can invoice the board gala production budget before recording. Marcus Cole, Senior Systems Architect."
            },
            {
                "category": "WORKPLACE DRAMA • HOLIDAY VIDEO",
                "slide_num": "3 / 3",
                "initials": "DM",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "David Miller",
                "timestamp": "Monday at 2:00 PM",
                "recipient": "All Staff <all-staff@vanguardglobal.com>",
                "cc": "None",
                "subject": "Video Initiative Update / Early Holiday Dismissal",
                "body": "Team,\n\nI was not aware of this initiative. It is officially terminated immediately. No employee will be asked to record promotional videos for leadership.\n\nAll $100 grocery vouchers will be deposited directly into payroll tomorrow with zero requirements. In addition, our offices will close Wednesday at 1:00 PM so everyone can start Thanksgiving early.\n\nThank you for your hard work.\n\nDavid Miller\nChief Executive Officer",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-GuyNeural",
                "speech_text": "The company CEO replied directly to all staff two hours later: Team, I was not aware of this initiative. It is officially terminated immediately. No employee will be asked to record promotional videos for leadership. All $100 grocery vouchers will be deposited directly into payroll tomorrow with zero requirements. In addition, our offices will close Wednesday at 1:00 PM so everyone can start Thanksgiving early. Thank you for your hard work. David Miller, Chief Executive Officer."
            }
        ]
    },
    {
        "id": "email_23",
        "title": "The 42 Dollar Pre-Holiday Denim Fine",
        "day": 25,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the office manager fines you $42 for wearing jeans the day before Thanksgiving break... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #toxicworkplace #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • DRESS CODE",
                "slide_num": "1 / 3",
                "initials": "PV",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#5856D6",
                "sender_name": "Patricia Vance",
                "timestamp": "Wednesday at 9:40 AM",
                "recipient": "Tyler Brooks <t.brooks@crestviewadvisory.com>",
                "cc": "Department Leads <dept-leads@crestviewadvisory.com>",
                "subject": "OFFICIAL NOTICE: Dress Code Non-Compliance & Administrative Charge",
                "body": "Tyler,\n\nI observed you walking past reception wearing dark blue denim. Per our employee handbook, denim is strictly reserved for designated 'Casual Fridays' with pre-approved charity donations.\n\nBecause Wednesday is not a casual day, you have been assessed a $42 administrative compliance charge payable in cash to the office petty cash lockbox by 1:00 PM today. A formal reprimand will also be added to your personnel file.\n\nPlease change into business slacks immediately.\n\nPatricia Vance\nSenior Office Operations Manager",
                "swipe_text": "SWIPE FOR TYLER'S POLICY REBUTTAL",
                "voice": "en-US-AriaNeural",
                "speech_text": "The office manager sent me this email at 9:40 AM on the day before Thanksgiving: Tyler, I observed you walking past reception wearing dark blue denim. Per our employee handbook, denim is strictly reserved for designated Casual Fridays with pre-approved charity donations. Because Wednesday is not a casual day, you have been assessed a $42 administrative compliance charge payable in cash to the office petty cash lockbox by 1:00 PM today. A formal reprimand will also be added to your personnel file. Please change into business slacks immediately. Patricia Vance, Senior Office Operations Manager."
            },
            {
                "category": "WORKPLACE DRAMA • DRESS CODE",
                "slide_num": "2 / 3",
                "initials": "TB",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#34C759",
                "sender_name": "Tyler Brooks",
                "timestamp": "Wednesday at 10:15 AM",
                "recipient": "Patricia Vance <p.vance@crestviewadvisory.com>",
                "cc": "Department Leads <dept-leads@crestviewadvisory.com>, HR Director <hr-director@crestviewadvisory.com>, Regional VP <exec-vp@crestviewadvisory.com>",
                "subject": "RE: OFFICIAL NOTICE: Dress Code Non-Compliance & Administrative Charge",
                "body": "Patricia,\n\nI direct your attention to page 28 of our revised Employee Handbook, section 7.4: 'Dark denim business casual attire is officially permitted on all company half-days and pre-holiday early dismissals.'\n\nFurthermore, state labor code explicitly prohibits employers from levying arbitrary cash fines or demanding cash payments from employee wages for internal operational funds.\n\nDemanding cash fines under threat of disciplinary reprimand constitutes an illegal wage kickback. I have forwarded your notice to state labor compliance.\n\nTyler Brooks\nSenior Financial Analyst",
                "swipe_text": "SWIPE FOR THE VP'S IMMEDIATE DISMISSAL",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied thirty minutes later, CC'ing the HR Director and the Regional Vice President: Patricia, I direct your attention to page 28 of our revised Employee Handbook, section 7.4: Dark denim business casual attire is officially permitted on all company half-days and pre-holiday early dismissals. Furthermore, state labor code explicitly prohibits employers from levying arbitrary cash fines or demanding cash payments from employee wages for internal operational funds. Demanding cash fines under threat of disciplinary reprimand constitutes an illegal wage kickback. I have forwarded your notice to state labor compliance. Tyler Brooks, Senior Financial Analyst."
            },
            {
                "category": "WORKPLACE DRAMA • DRESS CODE",
                "slide_num": "3 / 3",
                "initials": "SJ",
                "avatar_bg1": "#FF2D55",
                "avatar_bg2": "#FF375F",
                "sender_name": "Sarah Jenkins",
                "timestamp": "Wednesday at 10:35 AM",
                "recipient": "Patricia Vance <p.vance@crestviewadvisory.com>, Tyler Brooks <t.brooks@crestviewadvisory.com>",
                "cc": "Department Leads <dept-leads@crestviewadvisory.com>, HR Director <hr-director@crestviewadvisory.com>",
                "subject": "RE: Dress Code Notice Clarification - VOID",
                "body": "Patricia,\n\nCease collecting any 'cash charges' immediately. There is no policy in this company that permits collecting petty cash fines from employees for clothing.\n\nTyler is dressed in complete compliance with our handbook. His file remains completely spotless.\n\nThe entire office is dismissed at 12:00 PM today. Have a restful Thanksgiving holiday.\n\nSarah Jenkins\nRegional Managing Director",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-AriaNeural",
                "speech_text": "The Regional Managing Director stepped in twenty minutes later: Patricia, cease collecting any cash charges immediately. There is no policy in this company that permits collecting petty cash fines from employees for clothing. Tyler is dressed in complete compliance with our handbook. His file remains completely spotless. The entire office is dismissed at 12:00 PM today. Have a restful Thanksgiving holiday. Sarah Jenkins, Regional Managing Director."
            }
        ]
    },
    {
        "id": "email_24",
        "title": "The Black Friday Standby Team Spirit Standoff",
        "day": 26,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the VP expects engineers to monitor systems for 48 hours over Black Friday for 'team spirit'... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #toxicboss #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • BLACK FRIDAY",
                "slide_num": "1 / 3",
                "initials": "GH",
                "avatar_bg1": "#FF9500",
                "avatar_bg2": "#FF3B30",
                "sender_name": "Gregory Holt",
                "timestamp": "Thursday at 6:45 PM",
                "recipient": "Cloud Operations <cloud-ops@apexretailcloud.com>",
                "cc": "None",
                "subject": "URGENT: Black Friday Weekend System Monitoring & Coverage (Mandatory)",
                "body": "Team,\n\nGiven the critical nature of Black Friday and Cyber Weekend traffic, all infrastructure engineers are required to remain on active standby from 4:00 AM Friday through midnight Sunday.\n\nYou must remain within 15 minutes of your laptop and answer all P1 incident pages immediately.\n\nBecause we are an equity-backed tech startup, this will not be compensated with holiday overtime pay. We expect true ownership mindset and team spirit during our biggest weekend of the year.\n\nGregory Holt\nVice President of Infrastructure",
                "swipe_text": "SWIPE FOR THE LEAD ARCHITECT REPLY",
                "voice": "en-US-GuyNeural",
                "speech_text": "My vice president sent this email to twenty engineers at 6:45 PM on Thanksgiving evening: Team, given the critical nature of Black Friday and Cyber Weekend traffic, all infrastructure engineers are required to remain on active standby from 4:00 AM Friday through midnight Sunday. You must remain within 15 minutes of your laptop and answer all P1 incident pages immediately. Because we are an equity-backed tech startup, this will not be compensated with holiday overtime pay. We expect true ownership mindset and team spirit during our biggest weekend of the year. Gregory Holt, Vice President of Infrastructure."
            },
            {
                "category": "WORKPLACE DRAMA • BLACK FRIDAY",
                "slide_num": "2 / 3",
                "initials": "ER",
                "avatar_bg1": "#5856D6",
                "avatar_bg2": "#AF52DE",
                "sender_name": "Elena Rostova",
                "timestamp": "Thursday at 7:50 PM",
                "recipient": "Gregory Holt <g.holt@apexretailcloud.com>",
                "cc": "Cloud Operations <cloud-ops@apexretailcloud.com>, Robert Sterling (CTO) <r.sterling@apexretailcloud.com>, Legal Counsel <legal@apexretailcloud.com>",
                "subject": "RE: URGENT: Black Friday Weekend System Monitoring & Coverage (Mandatory)",
                "body": "Gregory,\n\nOur employment contracts establish standard 40-hour weekly operational schedules.\n\nUnder federal labor regulations, restricting employee freedom to personal geographic zones with mandatory 15-minute response times over a company holiday constitutes compensable 'engaged to wait' standby duty.\n\nStandard holiday emergency standby rate for senior cloud leads is $115 per hour. Across 6 engineers for 68 continuous hours, standby authorization equals $46,920.\n\nPlease provide formal payroll billing sign-off before 4:00 AM tomorrow so our team can clock in legally.\n\nElena Rostova\nPrincipal Site Reliability Architect",
                "swipe_text": "SWIPE FOR THE CTO'S CRUSHING RESPONSE",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied on Thanksgiving night, CC'ing the company CTO and general counsel: Gregory, our employment contracts establish standard 40-hour weekly operational schedules. Under federal labor regulations, restricting employee freedom to personal geographic zones with mandatory 15-minute response times over a company holiday constitutes compensable engaged to wait standby duty. Standard holiday emergency standby rate for senior cloud leads is $115 per hour. Across 6 engineers for 68 continuous hours, standby authorization equals $46,920. Please provide formal payroll billing sign-off before 4:00 AM tomorrow so our team can clock in legally. Elena Rostova, Principal Site Reliability Architect."
            },
            {
                "category": "WORKPLACE DRAMA • BLACK FRIDAY",
                "slide_num": "3 / 3",
                "initials": "RS",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#34C759",
                "sender_name": "Robert Sterling",
                "timestamp": "Thursday at 8:40 PM",
                "recipient": "Cloud Operations <cloud-ops@apexretailcloud.com>",
                "cc": "Gregory Holt <g.holt@apexretailcloud.com>",
                "subject": "STAND DOWN: Holiday On-Call Requirement Cancelled",
                "body": "Team,\n\nGregory's email was not approved by executive leadership. The engineering team is not on mandatory standby this weekend.\n\nOur multi-region cloud cluster has automated autoscaling and self-healing failover enabled. If an unprecedented disaster occurs, our contracted third-party tier-3 MSP has paid holiday coverage.\n\nClose your laptops and enjoy your Thanksgiving holiday with family.\n\nRobert Sterling\nChief Technology Officer",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-GuyNeural",
                "speech_text": "The Chief Technology Officer intervened fifty minutes later: Team, Gregory's email was not approved by executive leadership. The engineering team is not on mandatory standby this weekend. Our multi-region cloud cluster has automated autoscaling and self-healing failover enabled. If an unprecedented disaster occurs, our contracted third-party tier-3 MSP has paid holiday coverage. Close your laptops and enjoy your Thanksgiving holiday with family. Robert Sterling, Chief Technology Officer."
            }
        ]
    },
    {
        "id": "email_25",
        "title": "The Stolen Herman Miller Ergonomic Chair Investigation",
        "day": 27,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the newly hired VP threatens police reports over a swapped office chair... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #officedrama #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • OFFICE THEFT",
                "slide_num": "1 / 3",
                "initials": "CV",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF2D55",
                "sender_name": "Craig Vance",
                "timestamp": "Friday at 8:15 AM",
                "recipient": "Floor 4 All Staff <floor4-all@summitcapitalllc.com>",
                "cc": "Security Team <building-security@summitcapitalllc.com>",
                "subject": "THEFT IN PROGRESS: Herman Miller Aeron Chair (Asset Tag #8841)",
                "body": "Floor 4 Staff,\n\nI arrived at my office this morning to find that my custom high-end Herman Miller executive chair was stolen and swapped with a broken conference room chair.\n\nTaking executive property is grand larceny under state law. I have requested security badge access logs and CCTV surveillance footage from building management.\n\nWhoever rolled my chair to their desk has until 11:00 AM to return it to Office 412, or I will file an official police report and demand immediate termination.\n\nCraig Vance\nVice President of Strategic Accounts",
                "swipe_text": "SWIPE FOR FACILITIES DROPPING THE TRUTH",
                "voice": "en-US-GuyNeural",
                "speech_text": "Our newly hired VP sent this blast to eighty employees on Friday morning: Floor 4 Staff, I arrived at my office this morning to find that my custom high-end Herman Miller executive chair was stolen and swapped with a broken conference room chair. Taking executive property is grand larceny under state law. I have requested security badge access logs and CCTV surveillance footage from building management. Whoever rolled my chair to their desk has until 11:00 AM to return it to Office 412, or I will file an official police report and demand immediate termination. Craig Vance, Vice President of Strategic Accounts."
            },
            {
                "category": "WORKPLACE DRAMA • OFFICE THEFT",
                "slide_num": "2 / 3",
                "initials": "ND",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Nathan Drake",
                "timestamp": "Friday at 9:05 AM",
                "recipient": "Craig Vance <c.vance@summitcapitalllc.com>",
                "cc": "Floor 4 All Staff <floor4-all@summitcapitalllc.com>, Security Team <building-security@summitcapitalllc.com>, Karen Liu (HR Director) <k.liu@summitcapitalllc.com>",
                "subject": "RE: THEFT IN PROGRESS: Herman Miller Aeron Chair (Asset Tag #8841)",
                "body": "Craig,\n\nFacilities moved that chair this morning, not a thief.\n\nAsset Tag #8841 is an approved medical ergonomic accommodation purchased specifically for our junior compliance analyst in Pod 4C, who has a documented spinal condition.\n\nAccording to security camera logs, you wheeled that chair out of Pod 4C into your private office at 7:45 PM on Tuesday while she was out on sick leave. \n\nFacilities returned the accommodation chair to its rightful desk and placed a standard VP-issued desk chair in your office.\n\nNathan Drake\nDirector of Corporate Facilities",
                "swipe_text": "SWIPE FOR HR'S IMMEDIATE SUMMONS",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "The Director of Facilities replied directly to the entire floor fifty minutes later: Craig, Facilities moved that chair this morning, not a thief. Asset Tag #8841 is an approved medical ergonomic accommodation purchased specifically for our junior compliance analyst in Pod 4C, who has a documented spinal condition. According to security camera logs, you wheeled that chair out of Pod 4C into your private office at 7:45 PM on Tuesday while she was out on sick leave. Facilities returned the accommodation chair to its rightful desk and placed a standard VP-issued desk chair in your office. Nathan Drake, Director of Corporate Facilities."
            },
            {
                "category": "WORKPLACE DRAMA • OFFICE THEFT",
                "slide_num": "3 / 3",
                "initials": "KL",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#FF2D55",
                "sender_name": "Karen Liu",
                "timestamp": "Friday at 9:20 AM",
                "recipient": "Craig Vance <c.vance@summitcapitalllc.com>",
                "cc": "Executive Managing Committee <exec-committee@summitcapitalllc.com>",
                "subject": "Mandatory HR Conference - 10:00 AM Today",
                "body": "Craig,\n\nDo not contact building security or local police.\n\nAppropriating another employee's medically mandated equipment and threatening department staff with criminal prosecution directly violates our code of professional conduct.\n\nPlease report to HR Conference Room 302 at 10:00 AM sharp for a formal inquiry.\n\nKaren Liu\nSenior Director of Human Resources",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-AriaNeural",
                "speech_text": "The Senior Director of Human Resources followed up fifteen minutes later: Craig, do not contact building security or local police. Appropriating another employee's medically mandated equipment and threatening department staff with criminal prosecution directly violates our code of professional conduct. Please report to HR Conference Room 302 at 10:00 AM sharp for a formal inquiry. Karen Liu, Senior Director of Human Resources."
            }
        ]
    },
    {
        "id": "email_26",
        "title": "The 45 Minute Emergency Zoom for a 3 Word Answer",
        "day": 28,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When your manager blocks 45 minutes on Monday morning for an 'emergency' debrief just to ask where a file is... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #micromanagement #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • USELESS MEETINGS",
                "slide_num": "1 / 3",
                "initials": "KM",
                "avatar_bg1": "#FF9500",
                "avatar_bg2": "#FF3B30",
                "sender_name": "Kevin Miller",
                "timestamp": "Saturday at 10:15 AM",
                "recipient": "Analytics Team <analytics-leads@meridianmetrics.io>",
                "cc": "None",
                "subject": "CRITICAL INCIDENT: Emergency Monday Briefing (8:30 AM Mandatory)",
                "body": "Team,\n\nClient deliverables are critically delayed. I have placed an emergency 45-minute mandatory Zoom hold on everyone's calendar for 8:30 AM Monday.\n\nI will not have our department look disorganized in front of enterprise clients. We cannot proceed with end-of-year billing until I am personally briefed on where the Q4 vendor audit report is.\n\nCamera on and full attendance required.\n\nKevin Miller\nSenior Engagement Manager",
                "swipe_text": "SWIPE FOR MAYA'S ITEM-BY-ITEM SHUTDOWN",
                "voice": "en-US-GuyNeural",
                "speech_text": "My manager blasted this emergency calendar hold on Saturday morning: Team, client deliverables are critically delayed. I have placed an emergency 45-minute mandatory Zoom hold on everyone's calendar for 8:30 AM Monday. I will not have our department look disorganized in front of enterprise clients. We cannot proceed with end-of-year billing until I am personally briefed on where the Q4 vendor audit report is. Camera on and full attendance required. Kevin Miller, Senior Engagement Manager."
            },
            {
                "category": "WORKPLACE DRAMA • USELESS MEETINGS",
                "slide_num": "2 / 3",
                "initials": "MC",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#34C759",
                "sender_name": "Maya Chen",
                "timestamp": "Saturday at 11:00 AM",
                "recipient": "Kevin Miller <k.miller@meridianmetrics.io>",
                "cc": "Analytics Team <analytics-leads@meridianmetrics.io>, James Thornton (Managing Director) <j.thornton@meridianmetrics.io>",
                "subject": "RE: CRITICAL INCIDENT: Emergency Monday Briefing (8:30 AM Mandatory)",
                "body": "Kevin,\n\nThe Q4 vendor audit report was completed, approved, and emailed to you on November 4th, November 12th, and November 18th.\n\nIt has also been pinned to the top of our department Slack channel for three weeks, and is linked in your weekly Monday dashboard.\n\nI have attached the direct file link again. I have removed the 8:30 AM meeting hold from the team's calendars so analysts can focus on billable client deliverables.\n\nMaya Chen\nLead Data Strategist",
                "swipe_text": "SWIPE FOR THE MANAGING DIRECTOR FINALE",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied on Saturday morning, CC'ing the Managing Director: Kevin, the Q4 vendor audit report was completed, approved, and emailed to you on November 4th, November 12th, and November 18th. It has also been pinned to the top of our department Slack channel for three weeks, and is linked in your weekly Monday dashboard. I have attached the direct file link again. I have removed the 8:30 AM meeting hold from the team's calendars so analysts can focus on billable client deliverables. Maya Chen, Lead Data Strategist."
            },
            {
                "category": "WORKPLACE DRAMA • USELESS MEETINGS",
                "slide_num": "3 / 3",
                "initials": "JT",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#5856D6",
                "sender_name": "James Thornton",
                "timestamp": "Saturday at 11:45 AM",
                "recipient": "Kevin Miller <k.miller@meridianmetrics.io>, Maya Chen <m.chen@meridianmetrics.io>",
                "cc": "Analytics Team <analytics-leads@meridianmetrics.io>",
                "subject": "RE: Meeting Cancelled / File Confirmed",
                "body": "Kevin,\n\nI just opened Maya's link. The report was uploaded three weeks ago and answers every question.\n\nPlease search your email inbox and check pinned department resources before issuing weekend emergency alarms to staff.\n\nThe meeting is cancelled. Have a great weekend everyone.\n\nJames Thornton\nManaging Director",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-GuyNeural",
                "speech_text": "The Managing Director chimed in before noon: Kevin, I just opened Maya's link. The report was uploaded three weeks ago and answers every question. Please search your email inbox and check pinned department resources before issuing weekend emergency alarms to staff. The meeting is cancelled. Have a great weekend everyone. James Thornton, Managing Director."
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
    
    tmp_html = f"/tmp/email_b4_{os.getpid()}_{hash(html) % 100000}.html"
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
    print(f"🚀 Starting Email Drama Batch 4 Engine (Emails 22-26)...")
    schedule_data = []
    
    for story in STORIES:
        meta = render_story_video(story)
        schedule_data.append(meta)
        
    sched_json_path = OUT_DIR / "email_drama_batch4_schedule.json"
    with open(sched_json_path, "w", encoding="utf-8") as f:
        json.dump(schedule_data, f, indent=2)
        
    print(f"\n=======================================================")
    print(f"✅ All 5 Email Drama Videos successfully rendered!")
    print(f"📁 Video Directory: {OUT_DIR}")
    print(f"📋 Schedule Plan: {sched_json_path}")
    print(f"=======================================================")


if __name__ == "__main__":
    main()
