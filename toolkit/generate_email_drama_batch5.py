#!/usr/bin/env python3
"""
Workplace Email Drama - Batch 5 Engine for FourLights (@fourlights_main)
Generates high-retention 1080x1920 MP4 vertical videos for Nov 29 - Dec 5 (Emails 27-33)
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

OUT_DIR = Path("/home/jeremy/PhoneShare/email_drama_batch5")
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

  .mail-body {
    padding: 36px;
    font-size: 29px;
    line-height: 1.5;
    color: #2C2C2E;
    white-space: pre-wrap;
    word-break: break-word;
  }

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
        "id": "email_27",
        "title": "The 10-Minute Desk Cleanup Inspection Mandate",
        "day": 29,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the VP conducts a 6 AM desk audit and throws away photos of your family for 'clutter noncompliance'... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #toxicboss #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • DESK AUDIT",
                "slide_num": "1 / 3",
                "initials": "RK",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "Richard Keller",
                "timestamp": "Sunday at 10:15 AM",
                "recipient": "Marketing Floor <mktg-floor@novaprimecorp.com>",
                "cc": "None",
                "subject": "CLEAN DESK MANDATE: Confiscation of Non-Compliant Personal Items",
                "body": "Team,\n\nDuring my Sunday morning walk-through, I noted excessive visual clutter across the open floor. High-output organizations require pristine minimalism.\n\nFacilities has boxed up all unauthorized personal effects, including desk plants, family photos larger than 4x6 inches, and unbranded coffee mugs. You may reclaim them from Security upon written acknowledgment of this policy.\n\nRepeat infractions will result in formal written performance counseling.\n\nRichard Keller\nVP of Global Marketing",
                "swipe_text": "SWIPE FOR THE LEAD COPYWRITER REPLY",
                "voice": "en-US-GuyNeural",
                "speech_text": "My vice president sent this email to the entire department on Sunday morning: Team, during my Sunday morning walk-through, I noted excessive visual clutter across the open floor. High-output organizations require pristine minimalism. Facilities has boxed up all unauthorized personal effects, including desk plants, family photos larger than 4x6 inches, and unbranded coffee mugs. You may reclaim them from Security upon written acknowledgment of this policy. Repeat infractions will result in formal written performance counseling. Richard Keller, VP of Global Marketing."
            },
            {
                "category": "WORKPLACE DRAMA • DESK AUDIT",
                "slide_num": "2 / 3",
                "initials": "SL",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Samantha Lee",
                "timestamp": "Sunday at 1:20 PM",
                "recipient": "Richard Keller <r.keller@novaprimecorp.com>",
                "cc": "Marketing Floor <mktg-floor@novaprimecorp.com>, HR Director <hr-director@novaprimecorp.com>, General Counsel <legal@novaprimecorp.com>",
                "subject": "RE: CLEAN DESK MANDATE: Confiscation of Non-Compliant Personal Items",
                "body": "Richard,\n\nAmong the items removed from my locked workstation was a prescribed pediatric medical nebulizer for my asthmatic son, kept in an emergency case.\n\nPer company handbook section 11.2 and federal ADA regulations, entering locked employee drawers and confiscating medical equipment without human resources consent constitutes serious tortious liability.\n\nI have requested the building security access log and CCTV records for external legal review unless all property is restored to desks by 8:00 AM Monday.\n\nSamantha Lee\nSenior Content Director",
                "swipe_text": "SWIPE FOR THE CEO INTERVENTION",
                "voice": "en-US-AriaNeural",
                "speech_text": "I replied on Sunday afternoon, CC'ing the entire department and legal counsel: Richard, among the items removed from my locked workstation was a prescribed pediatric medical nebulizer for my asthmatic son, kept in an emergency case. Per company handbook section 11.2 and federal ADA regulations, entering locked employee drawers and confiscating medical equipment without human resources consent constitutes serious tortious liability. I have requested the building security access log and CCTV records for external legal review unless all property is restored to desks by 8:00 AM Monday. Samantha Lee, Senior Content Director."
            },
            {
                "category": "WORKPLACE DRAMA • DESK AUDIT",
                "slide_num": "3 / 3",
                "initials": "EM",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Edward Morales",
                "timestamp": "Sunday at 3:45 PM",
                "recipient": "Marketing Floor <mktg-floor@novaprimecorp.com>",
                "cc": "Richard Keller <r.keller@novaprimecorp.com>",
                "subject": "Immediate Policy Retraction / Executive Statement",
                "body": "Team,\n\nRichard's actions this weekend were entirely unapproved. Facilities has been instructed to return every single personal item to its exact original location before 7:00 AM tomorrow.\n\nOur company values our team's individuality and comfort. The 'clean desk inspection' policy is null and void effective immediately.\n\nMy sincere apologies to Samantha and the entire floor.\n\nEdward Morales\nChief Executive Officer",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "The company CEO replied directly to all staff two hours later: Team, Richard's actions this weekend were entirely unapproved. Facilities has been instructed to return every single personal item to its exact original location before 7:00 AM tomorrow. Our company values our team's individuality and comfort. The clean desk inspection policy is null and void effective immediately. My sincere apologies to Samantha and the entire floor. Edward Morales, Chief Executive Officer."
            }
        ]
    },
    {
        "id": "email_28",
        "title": "The Cyber Monday 3-Minute Away Status Dock",
        "day": 30,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the supervisor docks 2 hours of pay because your Slack status went yellow for 3 minutes... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #toxicworkplace #corporateemails #remotework",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • MICROMANAGEMENT",
                "slide_num": "1 / 3",
                "initials": "TP",
                "avatar_bg1": "#FF9500",
                "avatar_bg2": "#FF3B30",
                "sender_name": "Todd Perkins",
                "timestamp": "Monday at 11:45 AM",
                "recipient": "Jason Miller <j.miller@streamlinesystems.io>",
                "cc": "Operations Leads <ops-leads@streamlinesystems.io>",
                "subject": "TIME THEFT WARNING: Yellow Slack Inactivity Status (11:12 AM - 11:15 AM)",
                "body": "Jason,\n\nOur real-time productivity tracker flagged your Slack indicator changing from active green to away yellow for precisely 3 minutes and 20 seconds at 11:12 AM.\n\nDuring Cyber Monday peak operations, remote employees are contracted for continuous keyboard readiness. Because you failed to notify team leads of an away interval, two hours of billable wages will be deducted from your biweekly timesheet as a disciplinary penalty.\n\nLog on and stay focused.\n\nTodd Perkins\nOperations Supervisor",
                "swipe_text": "SWIPE FOR JASON'S INCIDENT LOG REBUTTAL",
                "voice": "en-US-GuyNeural",
                "speech_text": "My operations supervisor sent this email on Cyber Monday morning: Jason, our real-time productivity tracker flagged your Slack indicator changing from active green to away yellow for precisely 3 minutes and 20 seconds at 11:12 AM. During Cyber Monday peak operations, remote employees are contracted for continuous keyboard readiness. Because you failed to notify team leads of an away interval, two hours of billable wages will be deducted from your biweekly timesheet as a disciplinary penalty. Log on and stay focused. Todd Perkins, Operations Supervisor."
            },
            {
                "category": "WORKPLACE DRAMA • MICROMANAGEMENT",
                "slide_num": "2 / 3",
                "initials": "JM",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#34C759",
                "sender_name": "Jason Miller",
                "timestamp": "Monday at 12:10 PM",
                "recipient": "Todd Perkins <t.perkins@streamlinesystems.io>",
                "cc": "Operations Leads <ops-leads@streamlinesystems.io>, Payroll Audit <payroll@streamlinesystems.io>, HR Compliance <hr@streamlinesystems.io>",
                "subject": "RE: TIME THEFT WARNING: Yellow Slack Inactivity Status (11:12 AM - 11:15 AM)",
                "body": "Todd,\n\nAt 11:12 AM, our core payment gateway experienced an upstream TLS certificate handshake timeout.\n\nI was actively terminal-SSH'd into our edge cluster rebooting the load balancer daemon from the server console, where Slack was minimized in the background. My commit push timestamp was logged at 11:14 AM, successfully rescuing $420,000 in shopping cart checkouts.\n\nDocking two hours of actual worked wages violates state labor code 221. I expect your formal written retraction by 1:00 PM.\n\nJason Miller\nPrincipal Systems Engineer",
                "swipe_text": "SWIPE FOR THE VP OF HR DISMISSAL",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied twenty minutes later, CC'ing payroll and the HR director: Todd, at 11:12 AM, our core payment gateway experienced an upstream TLS certificate handshake timeout. I was actively terminal-SSH'd into our edge cluster rebooting the load balancer daemon from the server console, where Slack was minimized in the background. My commit push timestamp was logged at 11:14 AM, successfully rescuing $420,000 in shopping cart checkouts. Docking two hours of actual worked wages violates state labor code 221. I expect your formal written retraction by 1:00 PM. Jason Miller, Principal Systems Engineer."
            },
            {
                "category": "WORKPLACE DRAMA • MICROMANAGEMENT",
                "slide_num": "3 / 3",
                "initials": "KW",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#5856D6",
                "sender_name": "Karen Whitman",
                "timestamp": "Monday at 12:35 PM",
                "recipient": "Jason Miller <j.miller@streamlinesystems.io>, Todd Perkins <t.perkins@streamlinesystems.io>",
                "cc": "Operations Leads <ops-leads@streamlinesystems.io>, Payroll Audit <payroll@streamlinesystems.io>",
                "subject": "RE: Clarification - Timesheet Deduction Revoked",
                "body": "Jason,\n\nNo wages will be deducted. Your emergency incident resolution has been logged as exceptional performance, and a $1,500 on-call spot bonus has been submitted for this pay period.\n\nTodd, report to HR Conference Room 2A at 2:00 PM for mandatory retraining on wage regulations and engineering workflow protocols.\n\nKaren Whitman\nVP of People Operations",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-AriaNeural",
                "speech_text": "The Vice President of People Operations stepped in thirty minutes later: Jason, no wages will be deducted. Your emergency incident resolution has been logged as exceptional performance, and a $1,500 on-call spot bonus has been submitted for this pay period. Todd, report to HR Conference Room 2A at 2:00 PM for mandatory retraining on wage regulations and engineering workflow protocols. Karen Whitman, VP of People Operations."
            }
        ]
    },
    {
        "id": "email_29",
        "title": "The Stolen Lunch Fingerprint Camera Investigation",
        "day": 1,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the junior director accuses the entire floor of stealing a sandwich and demands fingerprint dust... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #officedrama #corporateemails #breakroomdrama",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • BREAKROOM CRIME",
                "slide_num": "1 / 3",
                "initials": "CB",
                "avatar_bg1": "#FF2D55",
                "avatar_bg2": "#FF375F",
                "sender_name": "Chad Baxter",
                "timestamp": "Tuesday at 1:15 PM",
                "recipient": "Finance All <finance-all@apexcapitalgroup.com>",
                "cc": "Building Security <security@apexcapitalgroup.com>",
                "subject": "URGENT THEFT: Artisanal Panini Stolen from 3rd Floor Sub-Zero Fridge",
                "body": "Finance Team,\n\nAt 12:45 PM, someone unlawfully extracted my labeled, foil-wrapped truffle prosciutto panini from the crisper drawer.\n\nThis constitutes petty larceny. I have demanded that building security review badge card entry logs and preserve the brown paper wrapper in the trash bin for fingerprint analysis.\n\nWhoever took it has two hours to reimburse me $28 via Venmo or face immediate disciplinary referral to executive HR.\n\nChad Baxter\nAssociate Director of Equity Sales",
                "swipe_text": "SWIPE FOR FACILITIES CALLING HIM OUT",
                "voice": "en-US-GuyNeural",
                "speech_text": "A sales director sent this company-wide email to seventy finance employees on Tuesday afternoon: Finance Team, at 12:45 PM, someone unlawfully extracted my labeled, foil-wrapped truffle prosciutto panini from the crisper drawer. This constitutes petty larceny. I have demanded that building security review badge card entry logs and preserve the brown paper wrapper in the trash bin for fingerprint analysis. Whoever took it has two hours to reimburse me $28 via Venmo or face immediate disciplinary referral to executive HR. Chad Baxter, Associate Director of Equity Sales."
            },
            {
                "category": "WORKPLACE DRAMA • BREAKROOM CRIME",
                "slide_num": "2 / 3",
                "initials": "DG",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Diane Gallagher",
                "timestamp": "Tuesday at 1:45 PM",
                "recipient": "Chad Baxter <c.baxter@apexcapitalgroup.com>",
                "cc": "Finance All <finance-all@apexcapitalgroup.com>, Building Security <security@apexcapitalgroup.com>",
                "subject": "RE: URGENT THEFT: Artisanal Panini Stolen from 3rd Floor Sub-Zero Fridge",
                "body": "Chad,\n\nBuilding maintenance reviewed the breakroom footage at your request.\n\nAt 12:32 PM, you placed your foil-wrapped sandwich into the commercial microwave, walked into the hallway on a phone call, forgot about it, and returned at 1:05 PM to microwave a different pre-packaged soup from the vending machine.\n\nYour panini is currently sitting inside Microwave #2, completely untouched and stone cold.\n\nPlease pick up your lunch before 2:00 PM.\n\nDiane Gallagher\nFacilities Manager",
                "swipe_text": "SWIPE FOR MANAGING PARTNER REACTION",
                "voice": "en-US-AriaNeural",
                "speech_text": "The Facilities Manager replied directly to the entire department thirty minutes later: Chad, building maintenance reviewed the breakroom footage at your request. At 12:32 PM, you placed your foil-wrapped sandwich into the commercial microwave, walked into the hallway on a phone call, forgot about it, and returned at 1:05 PM to microwave a different pre-packaged soup from the vending machine. Your panini is currently sitting inside Microwave #2, completely untouched and stone cold. Please pick up your lunch before 2:00 PM. Diane Gallagher, Facilities Manager."
            },
            {
                "category": "WORKPLACE DRAMA • BREAKROOM CRIME",
                "slide_num": "3 / 3",
                "initials": "MS",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Marcus Sterling",
                "timestamp": "Tuesday at 2:05 PM",
                "recipient": "Finance All <finance-all@apexcapitalgroup.com>",
                "cc": "None",
                "subject": "Breakroom Communications Reminder",
                "body": "Team,\n\nGoing forward, distribution lists are reserved strictly for business operations, not missing deli sandwiches.\n\nChad, please collect your lunch and focus on closing the Q4 syndicate debt facility.\n\nMarcus Sterling\nSenior Managing Partner",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "The Senior Managing Partner closed the thread shortly after: Team, going forward, distribution lists are reserved strictly for business operations, not missing deli sandwiches. Chad, please collect your lunch and focus on closing the Q4 syndicate debt facility. Marcus Sterling, Senior Managing Partner."
            }
        ]
    },
    {
        "id": "email_30",
        "title": "The 250 Dollar Holiday Secret Santa Mandatory Minimum",
        "day": 2,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the department head mandates a $250 minimum gift price for the office Secret Santa... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #toxicboss #corporateemails #holidays",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • SECRET SANTA",
                "slide_num": "1 / 3",
                "initials": "VB",
                "avatar_bg1": "#FF9500",
                "avatar_bg2": "#FF3B30",
                "sender_name": "Victoria Bell",
                "timestamp": "Wednesday at 10:00 AM",
                "recipient": "Consulting Staff <consulting-staff@strattonadvisory.com>",
                "cc": "None",
                "subject": "MANDATORY: Annual Executive Secret Santa Gift Exchange Protocol",
                "body": "Consulting Team,\n\nNames for our annual holiday gift exchange have been drawn. To ensure luxury gift parity, our minimum spend threshold this year is strictly set at $250 per participant.\n\nGifts must be premium branded goods (luxury fountain pens, cashmere accessories, or imported spirits). Cheap joke gifts or gift cards under $250 will be rejected by executive reception.\n\nEveryone is expected to demonstrate pride in our firm's prestige.\n\nVictoria Bell\nManaging Practice Director",
                "swipe_text": "SWIPE FOR THE FIRST-YEAR ASSOCIATE REPLY",
                "voice": "en-US-AriaNeural",
                "speech_text": "Our practice director sent this email to all thirty consultants on Wednesday morning: Consulting Team, names for our annual holiday gift exchange have been drawn. To ensure luxury gift parity, our minimum spend threshold this year is strictly set at $250 per participant. Gifts must be premium branded goods: luxury fountain pens, cashmere accessories, or imported spirits. Cheap joke gifts or gift cards under $250 will be rejected by executive reception. Everyone is expected to demonstrate pride in our firm's prestige. Victoria Bell, Managing Practice Director."
            },
            {
                "category": "WORKPLACE DRAMA • SECRET SANTA",
                "slide_num": "2 / 3",
                "initials": "DK",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Daniel Kim",
                "timestamp": "Wednesday at 11:30 AM",
                "recipient": "Victoria Bell <v.bell@strattonadvisory.com>",
                "cc": "Consulting Staff <consulting-staff@strattonadvisory.com>, HR Ombudsperson <ombuds@strattonadvisory.com>",
                "subject": "RE: MANDATORY: Annual Executive Secret Santa Gift Exchange Protocol",
                "body": "Victoria,\n\nFirst- and second-year research analysts earn $52,000 annually in a major metropolitan market.\n\nMandating an after-tax $250 out-of-pocket expenditure as a prerequisite for team participation constitutes an inappropriate financial strain and directly violates the corporate ethics guideline on voluntary social events.\n\nIf the firm desires luxury executive gifts, please provide a corporate expense code so junior associates do not have to spend a week's grocery budget on partner wine.\n\nDaniel Kim\nJunior Research Analyst",
                "swipe_text": "SWIPE FOR CHIEF PEOPLE OFFICER INTERVENTION",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied on Wednesday afternoon, CC'ing the entire consulting floor and human resources: Victoria, first- and second-year research analysts earn $52,000 annually in a major metropolitan market. Mandating an after-tax $250 out-of-pocket expenditure as a prerequisite for team participation constitutes an inappropriate financial strain and directly violates the corporate ethics guideline on voluntary social events. If the firm desires luxury executive gifts, please provide a corporate expense code so junior associates do not have to spend a week's grocery budget on partner wine. Daniel Kim, Junior Research Analyst."
            },
            {
                "category": "WORKPLACE DRAMA • SECRET SANTA",
                "slide_num": "3 / 3",
                "initials": "HL",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Helena Lawson",
                "timestamp": "Wednesday at 1:15 PM",
                "recipient": "Consulting Staff <consulting-staff@strattonadvisory.com>",
                "cc": "Victoria Bell <v.bell@strattonadvisory.com>",
                "subject": "RE: Secret Santa Participation - Policy Update",
                "body": "Team,\n\nDaniel is completely right. Social exchanges within this firm are strictly voluntary with a maximum recommended spend of $25.\n\nFurthermore, the partners have established a fully funded corporate holiday lunch, and every analyst will receive a $300 holiday gift card directly from corporate funds.\n\nVictoria, please align with HR before establishing team expenditure mandates.\n\nHelena Lawson\nChief People Officer",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-AriaNeural",
                "speech_text": "The Chief People Officer stepped in two hours later: Team, Daniel is completely right. Social exchanges within this firm are strictly voluntary with a maximum recommended spend of $25. Furthermore, the partners have established a fully funded corporate holiday lunch, and every analyst will receive a $300 holiday gift card directly from corporate funds. Victoria, please align with HR before establishing team expenditure mandates. Helena Lawson, Chief People Officer."
            }
        ]
    },
    {
        "id": "email_31",
        "title": "The Stolen Client Pitch Patent Attribution Fight",
        "day": 3,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the senior partner erases your name from an enterprise AI pitch deck and claims sole authorship... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #consultinghumor #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • STOLEN CREDIT",
                "slide_num": "1 / 3",
                "initials": "GM",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "Gordon Meyer",
                "timestamp": "Thursday at 9:00 AM",
                "recipient": "Executive Committee <exec-committee@vortexanalytics.com>",
                "cc": "None",
                "subject": "COMPLETED: $4.2M Cloud Modernization Architecture Framework",
                "body": "Executive Committee,\n\nOver the holiday weekend, I personally architected and finalized our proprietary enterprise automation framework for next week's $4.2M Fortune 50 pitch.\n\nAttached is the executive presentation. This represents over 80 hours of my personal design work. I look forward to leading the client presentation on Friday.\n\nGordon Meyer\nSenior Equity Partner",
                "swipe_text": "SWIPE FOR THE ARCHITECT SUBMITTING GIT LOGS",
                "voice": "en-US-GuyNeural",
                "speech_text": "A senior partner sent this email to the executive board on Thursday morning, claiming full credit: Executive Committee, over the holiday weekend, I personally architected and finalized our proprietary enterprise automation framework for next week's $4.2M Fortune 50 pitch. Attached is the executive presentation. This represents over 80 hours of my personal design work. I look forward to leading the client presentation on Friday. Gordon Meyer, Senior Equity Partner."
            },
            {
                "category": "WORKPLACE DRAMA • STOLEN CREDIT",
                "slide_num": "2 / 3",
                "initials": "AL",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#34C759",
                "sender_name": "Austin Lin",
                "timestamp": "Thursday at 10:20 AM",
                "recipient": "Gordon Meyer <g.meyer@vortexanalytics.com>",
                "cc": "Executive Committee <exec-committee@vortexanalytics.com>, Managing Partner <managing-partner@vortexanalytics.com>",
                "subject": "RE: COMPLETED: $4.2M Cloud Modernization Architecture Framework",
                "body": "Gordon,\n\nI noticed my name and my team's contribution were scrubbed from the title slide.\n\nAttached is the Git version-control audit and cloud diagram commit history showing 142 commits from my engineering pod between November 10th and 25th, compared to zero commits from your account.\n\nFurthermore, the slide deck contains my team's registered architectural trade secret diagrams. Claiming sole personal authorship violates our internal IP governance protocol.\n\nAustin Lin\nLead Cloud Infrastructure Architect",
                "swipe_text": "SWIPE FOR THE MANAGING PARTNER DECISION",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied on Thursday morning, attaching the complete Git commit logs to the entire executive committee: Gordon, I noticed my name and my team's contribution were scrubbed from the title slide. Attached is the Git version-control audit and cloud diagram commit history showing 142 commits from my engineering pod between November 10th and 25th, compared to zero commits from your account. Furthermore, the slide deck contains my team's registered architectural trade secret diagrams. Claiming sole personal authorship violates our internal IP governance protocol. Austin Lin, Lead Cloud Infrastructure Architect."
            },
            {
                "category": "WORKPLACE DRAMA • STOLEN CREDIT",
                "slide_num": "3 / 3",
                "initials": "TB",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#FF2D55",
                "sender_name": "Thomas Bennett",
                "timestamp": "Thursday at 11:45 AM",
                "recipient": "Executive Committee <exec-committee@vortexanalytics.com>, Austin Lin <a.lin@vortexanalytics.com>",
                "cc": "Gordon Meyer <g.meyer@vortexanalytics.com>",
                "subject": "RE: Pitch Lead Assignment / Recognition",
                "body": "Austin,\n\nThank you for clarifying. The board has reviewed the commit logs. Your pod's architectural innovation is remarkable.\n\nYou and your team will lead the presentation directly to the Fortune 50 executive board on Friday, and will receive the corresponding origination bonus upon signing.\n\nGordon, we will discuss partnership governance at Monday's review.\n\nThomas Bennett\nManaging Partner",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "The Managing Partner issued a final ruling ninety minutes later: Austin, thank you for clarifying. The board has reviewed the commit logs. Your pod's architectural innovation is remarkable. You and your team will lead the presentation directly to the Fortune 50 executive board on Friday, and will receive the corresponding origination bonus upon signing. Gordon, we will discuss partnership governance at Monday's review. Thomas Bennett, Managing Partner."
            }
        ]
    },
    {
        "id": "email_32",
        "title": "The 600 Dollar Airport Uber Black Expense Rejection",
        "day": 4,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When corporate finance rejects your $45 airport cab receipt while the VP books an $800 limousine... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #accountinghumor #corporateemails #pettyrevenge",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • EXPENSE REPORT",
                "slide_num": "1 / 3",
                "initials": "RF",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "Rachel Foster",
                "timestamp": "Friday at 10:15 AM",
                "recipient": "Brian Davis <b.davis@beaconconsulting.com>",
                "cc": "None",
                "subject": "EXPENSE REPORT REJECTED: Report #4921 ($48.50 Airport Taxi)",
                "body": "Brian,\n\nYour travel expense report #4921 has been rejected by corporate finance.\n\nYou submitted a $48.50 yellow cab receipt from O'Hare Airport to our downtown client site. Company travel policy stipulates all non-executive staff must utilize public regional transit rail ($5.00 ticket) whenever available.\n\nPlease resubmit with the $48.50 removed. You will not be reimbursed.\n\nRachel Foster\nSenior Accounts Payable Auditor",
                "swipe_text": "SWIPE FOR BRIAN'S AUDIT AUDIT",
                "voice": "en-US-AriaNeural",
                "speech_text": "Corporate finance rejected my travel expense on Friday morning: Brian, your travel expense report #4921 has been rejected by corporate finance. You submitted a $48.50 yellow cab receipt from O'Hare Airport to our downtown client site. Company travel policy stipulates all non-executive staff must utilize public regional transit rail ($5.00 ticket) whenever available. Please resubmit with the $48.50 removed. You will not be reimbursed. Rachel Foster, Senior Accounts Payable Auditor."
            },
            {
                "category": "WORKPLACE DRAMA • EXPENSE REPORT",
                "slide_num": "2 / 3",
                "initials": "BD",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#34C759",
                "sender_name": "Brian Davis",
                "timestamp": "Friday at 11:00 AM",
                "recipient": "Rachel Foster <r.foster@beaconconsulting.com>",
                "cc": "CFO Office <cfo@beaconconsulting.com>, Travel Operations <travel@beaconconsulting.com>",
                "subject": "RE: EXPENSE REPORT REJECTED: Report #4921 ($48.50 Airport Taxi)",
                "body": "Rachel,\n\nI was transporting three 45-pound client server prototype demo cases that could not be legally or safely transported on city commuter rail.\n\nFurthermore, Section 4.3 of our travel guidelines explicitly permits taxi transport when carrying sensitive client hardware valued over $50,000.\n\nAttached is the hardware bill of lading and client arrival confirmation. Please approve the $48.50 cab fare in accordance with corporate policy.\n\nBrian Davis\nSenior Solutions Engineer",
                "swipe_text": "SWIPE FOR THE CFO APPROVAL",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "I replied an hour later, CC'ing the Chief Financial Officer: Rachel, I was transporting three 45-pound client server prototype demo cases that could not be legally or safely transported on city commuter rail. Furthermore, Section 4.3 of our travel guidelines explicitly permits taxi transport when carrying sensitive client hardware valued over $50,000. Attached is the hardware bill of lading and client arrival confirmation. Please approve the $48.50 cab fare in accordance with corporate policy. Brian Davis, Senior Solutions Engineer."
            },
            {
                "category": "WORKPLACE DRAMA • EXPENSE REPORT",
                "slide_num": "3 / 3",
                "initials": "MS",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Michael Stone",
                "timestamp": "Friday at 11:30 AM",
                "recipient": "Brian Davis <b.davis@beaconconsulting.com>, Rachel Foster <r.foster@beaconconsulting.com>",
                "cc": "Accounts Payable <ap@beaconconsulting.com>",
                "subject": "RE: Expense Report #4921 - APPROVED",
                "body": "Rachel,\n\nBrian's cab expense is completely valid and was in direct service of a $2M deployment. Expense approved immediately.\n\nLet's apply common sense to travel audits rather than nickel-and-diming engineers transporting mission-critical infrastructure.\n\nMichael Stone\nChief Financial Officer",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-GuyNeural",
                "speech_text": "The Chief Financial Officer approved the report thirty minutes later: Rachel, Brian's cab expense is completely valid and was in direct service of a $2M deployment. Expense approved immediately. Let's apply common sense to travel audits rather than nickel-and-diming engineers transporting mission-critical infrastructure. Michael Stone, Chief Financial Officer."
            }
        ]
    },
    {
        "id": "email_33",
        "title": "The Saturday 6 AM Urgent Production Hotfix Rollback",
        "day": 5,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the project manager blames the engineering team for a weekend outage after overriding security protocols... 💀 Drop a follow for daily drama at 3 PM 💀 #workplacedrama #corporatelife #programmerhumor #corporateemails #toxicboss",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • PRODUCTION OUTAGE",
                "slide_num": "1 / 3",
                "initials": "DR",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#FF9500",
                "sender_name": "David Ross",
                "timestamp": "Saturday at 6:30 AM",
                "recipient": "DevOps All <devops-all@horizoncloud.net>",
                "cc": "Executive Leadership <exec@horizoncloud.net>",
                "subject": "CRITICAL ESCALATION: Production Portal Failure & Weekend Hotfix",
                "body": "DevOps Team,\n\nThe customer portal crashed at 5:45 AM. All engineers are required to report to an emergency incident war room immediately.\n\nI am deeply disappointed by engineering's lack of deployment discipline. The rollback is taking too long and client SLAs are breached. We will be reviewing individual performance metrics on Monday.\n\nDavid Ross\nDirector of Product Delivery",
                "swipe_text": "SWIPE FOR THE ON-CALL ENGINEER DISCLOSURE",
                "voice": "en-US-GuyNeural",
                "speech_text": "The product delivery director sent this frantic email on Saturday at 6:30 AM: DevOps Team, the customer portal crashed at 5:45 AM. All engineers are required to report to an emergency incident war room immediately. I am deeply disappointed by engineering's lack of deployment discipline. The rollback is taking too long and client SLAs are breached. We will be reviewing individual performance metrics on Monday. David Ross, Director of Product Delivery."
            },
            {
                "category": "WORKPLACE DRAMA • PRODUCTION OUTAGE",
                "slide_num": "2 / 3",
                "initials": "CH",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#5856D6",
                "sender_name": "Chloe Henderson",
                "timestamp": "Saturday at 7:15 AM",
                "recipient": "David Ross <d.ross@horizoncloud.net>",
                "cc": "DevOps All <devops-all@horizoncloud.net>, Executive Leadership <exec@horizoncloud.net>, CTO Office <cto@horizoncloud.net>",
                "subject": "RE: CRITICAL ESCALATION: Production Portal Failure & Weekend Hotfix",
                "body": "David,\n\nThe engineering pod refused to approve Friday's 5:00 PM release because the staging unit tests failed.\n\nAt 5:14 PM Friday, you utilized executive bypass permissions in GitHub to force-merge an unverified marketing feature directly into main, overriding our deployment block.\n\nAttached is the pull request audit log showing your admin override. The on-call team has completed the rollback and restored services in 18 minutes.\n\nChloe Henderson\nStaff Site Reliability Engineer",
                "swipe_text": "SWIPE FOR THE CTO CLOSING THE THREAD",
                "voice": "en-US-AriaNeural",
                "speech_text": "I replied on Saturday morning with the GitHub audit logs CC'ing executive leadership: David, the engineering pod refused to approve Friday's 5:00 PM release because the staging unit tests failed. At 5:14 PM Friday, you utilized executive bypass permissions in GitHub to force-merge an unverified marketing feature directly into main, overriding our deployment block. Attached is the pull request audit log showing your admin override. The on-call team has completed the rollback and restored services in 18 minutes. Chloe Henderson, Staff Site Reliability Engineer."
            },
            {
                "category": "WORKPLACE DRAMA • PRODUCTION OUTAGE",
                "slide_num": "3 / 3",
                "initials": "NW",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#30B0C7",
                "sender_name": "Nathan Wright",
                "timestamp": "Saturday at 8:00 AM",
                "recipient": "DevOps All <devops-all@horizoncloud.net>, Executive Leadership <exec@horizoncloud.net>",
                "cc": "David Ross <d.ross@horizoncloud.net>",
                "subject": "RE: Incident Resolution & Administrative Action",
                "body": "Team,\n\nThank you to Chloe and on-call engineering for the swift 18-minute recovery.\n\nDavid's bypass permissions on production repositories have been permanently revoked. Friday afternoon unverified deployments will result in disciplinary action.\n\nEngineering team, enjoy the remainder of your weekend.\n\nNathan Wright\nChief Technology Officer",
                "swipe_text": "FOLLOW FOR DAILY WORKPLACE DRAMA",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "The Chief Technology Officer closed the incident at 8:00 AM: Team, thank you to Chloe and on-call engineering for the swift 18-minute recovery. David's bypass permissions on production repositories have been permanently revoked. Friday afternoon unverified deployments will result in disciplinary action. Engineering team, enjoy the remainder of your weekend. Nathan Wright, Chief Technology Officer."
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
    
    tmp_html = f"/tmp/email_b5_{os.getpid()}_{hash(html) % 100000}.html"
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
        
        render_html_slide(slide, str(png_path))
        generate_speech(slide["speech_text"], slide["voice"], str(audio_path))
        dur = get_audio_duration(str(audio_path)) + 0.8
        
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
    print(f"🚀 Starting Email Drama Batch 5 Engine (Emails 27-33)...")
    schedule_data = []
    
    for story in STORIES:
        meta = render_story_video(story)
        schedule_data.append(meta)
        
    sched_json_path = OUT_DIR / "email_drama_batch5_schedule.json"
    with open(sched_json_path, "w", encoding="utf-8") as f:
        json.dump(schedule_data, f, indent=2)
        
    print(f"\n=======================================================")
    print(f"✅ All 7 Email Drama Videos successfully rendered!")
    print(f"📁 Video Directory: {OUT_DIR}")
    print(f"📋 Schedule Plan: {sched_json_path}")
    print(f"=======================================================")

if __name__ == "__main__":
    main()
