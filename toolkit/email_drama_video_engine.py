import os
import sys
import subprocess
import json
import shutil
from pathlib import Path

OUT_DIR = Path("/home/jeremy/PhoneShare/email_drama_batch")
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
    margin-bottom: 40px;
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
    max-width: 980px;
    background: #FFFFFF;
    border-radius: 36px;
    box-shadow: 0 30px 90px rgba(0, 0, 0, 0.6);
    overflow: hidden;
    display: flex;
    flex-direction: column;
  }

  /* Mail Header Bar (iOS / macOS Style) */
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
    padding: 34px 44px 26px 44px;
    border-bottom: 1px solid #F2F2F7;
    display: flex;
    align-items: flex-start;
    gap: 24px;
  }
  .avatar {
    width: 82px;
    height: 82px;
    border-radius: 50%;
    background: linear-gradient(135deg, __AVATAR_BG1__, __AVATAR_BG2__);
    color: #FFFFFF;
    font-size: 32px;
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
    gap: 6px;
  }
  .meta-row-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }
  .sender-name {
    font-size: 34px;
    font-weight: 700;
    color: #000000;
    letter-spacing: -0.5px;
  }
  .timestamp {
    font-size: 24px;
    font-weight: 500;
    color: #8E8E93;
  }
  .recipient-line {
    font-size: 25px;
    color: #636366;
  }
  .recipient-line span {
    color: #007AFF;
    font-weight: 500;
  }
  .cc-line {
    font-size: 22px;
    color: #8E8E93;
    margin-top: 2px;
  }
  .cc-line span {
    color: #3A3A3C;
    font-weight: 500;
  }

  /* Subject Line */
  .subject-bar {
    padding: 22px 44px;
    border-bottom: 2px solid #F2F2F7;
  }
  .subject-text {
    font-size: 36px;
    font-weight: 800;
    color: #1C1C1E;
    line-height: 1.25;
    letter-spacing: -0.5px;
  }

  /* Body Content */
  .mail-body {
    padding: 40px 44px;
    font-size: 31px;
    line-height: 1.52;
    color: #2C2C2E;
    white-space: pre-wrap;
    font-weight: 400;
  }
  .mail-body p {
    margin-bottom: 24px;
  }

  /* Call To Action Footer */
  .swipe-hint {
    margin-top: 48px;
    display: flex;
    align-items: center;
    gap: 16px;
    color: #FFFFFF;
    font-size: 28px;
    font-weight: 600;
    opacity: 0.9;
    letter-spacing: 0.5px;
  }
  .swipe-hint svg {
    width: 32px;
    height: 32px;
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
        "id": "email_01",
        "title": "The PTO Resignation Hostage",
        "day": 1,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When your boss threatens to forfeit your PTO after you resign... 💀 #emaildrama #workplace #corporatelife #antiwork #viral",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • PTO DENIAL",
                "slide_num": "1 / 3",
                "initials": "BT",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#C81E1E",
                "sender_name": "Brad Thornton",
                "timestamp": "Yesterday at 8:42 AM",
                "recipient": "Alex Miller <a.miller@apexlogistics.com>",
                "cc": "None",
                "subject": "RE: Notice of Resignation & Unapproved Absence",
                "body": "Alex,\n\nI noticed you were absent from your desk for the 8:30 AM departmental sync this morning.\n\nPer company guidelines, employees may NOT utilize accrued PTO during their two-week transition notice. Your resignation is not formally accepted until you conduct full in-person handover meetings with your replacement.\n\nYou are required in the office tomorrow by 8:00 AM sharp, or we will classify this as job abandonment, terminate you for cause, and forfeit your remaining Q3 commissions.\n\nBrad Thornton\nVP of Global Operations",
                "swipe_text": "SWIPE FOR THE REPLY",
                "voice": "en-US-GuyNeural",
                "speech_text": "Brad Thornton sent this email: Notice of Resignation and Unapproved Absence. Alex, I noticed you were absent from your desk for the 8:30 AM departmental sync this morning. Per company guidelines, employees may not utilize accrued PTO during their two-week transition notice. Your resignation is not formally accepted until you conduct full in-person handover meetings with your replacement. You are required in the office tomorrow by 8:00 AM sharp, or we will classify this as job abandonment, terminate you for cause, and forfeit your remaining Q3 commissions. Brad Thornton, VP of Global Operations."
            },
            {
                "category": "WORKPLACE DRAMA • THE CLAPBACK",
                "slide_num": "2 / 3",
                "initials": "AM",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#0040AA",
                "sender_name": "Alex Miller",
                "timestamp": "Yesterday at 9:15 AM",
                "recipient": "Brad Thornton <b.thornton@apexlogistics.com>",
                "cc": "HR Inquiries <hr@apexlogistics.com>, Legal Compliance <legal@apexlogistics.com>",
                "subject": "RE: Notice of Resignation & Unapproved Absence",
                "body": "Brad,\n\nPer state labor statute § 227.3, accrued PTO constitutes earned wages and cannot be withheld or forfeited under any circumstances upon separation.\n\nFurthermore, my employment agreement explicitly designates my role as at-will. A two-week notice is a professional courtesy, not an executive hostage situation.\n\nI have copied corporate HR and legal counsel on this thread. If my final paycheck and full commission ($8,450) are not direct-deposited by Friday 5:00 PM, my attorney will immediately file a formal wage claim seeking treble damages and penalty fees.\n\nI am currently boarding a flight to Cabo. Do not email this personal address again.\n\nBest regards,\nAlex",
                "swipe_text": "SWIPE FOR HR'S REACTION",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "Alex replied and copied Corporate HR and Legal: Brad, per state labor statute section 227.3, accrued PTO constitutes earned wages and cannot be withheld or forfeited under any circumstances upon separation. Furthermore, my employment agreement explicitly designates my role as at-will. A two-week notice is a professional courtesy, not an executive hostage situation. I have copied corporate HR and legal counsel on this thread. If my final paycheck and full commission of eight thousand four hundred and fifty dollars are not direct-deposited by Friday, my attorney will immediately file a formal wage claim seeking treble damages. I am currently boarding a flight to Cabo. Do not email this personal address again. Best regards, Alex."
            },
            {
                "category": "WORKPLACE DRAMA • CORPORATE RETREAT",
                "slide_num": "3 / 3",
                "initials": "JV",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#1E7E34",
                "sender_name": "Jessica Vance",
                "timestamp": "Yesterday at 10:04 AM",
                "recipient": "Alex Miller <a.miller@apexlogistics.com>",
                "cc": "Brad Thornton <b.thornton@apexlogistics.com>, Executive Committee",
                "subject": "RE: Notice of Resignation & Unapproved Absence",
                "body": "Dear Alex,\n\nPlease completely disregard Brad's earlier message. His communication was sent without authorization from People & Culture and directly violates our executive conduct standards.\n\nYour full accrued PTO balance ($4,620) along with your Q3 commission ($8,450) have been expedited via direct wire transfer this morning.\n\nWe have updated your departure status to effective immediately with full honorable separation standing. We sincerely thank you for your contributions and wish you a restful vacation.\n\nWarmly,\nJessica Vance\nVP of People & Culture",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-JennyNeural",
                "speech_text": "Less than an hour later, the VP of People and Culture stepped in: Dear Alex, please completely disregard Brad's earlier message. His communication was sent without authorization from People and Culture and directly violates our executive conduct standards. Your full accrued PTO balance of four thousand six hundred and twenty dollars along with your Q3 commission have been expedited via direct wire transfer this morning. We have updated your departure status to effective immediately with full honorable separation standing. We sincerely thank you for your contributions and wish you a restful vacation. Warmly, Jessica Vance, VP of People and Culture."
            }
        ]
    },
    {
        "id": "email_02",
        "title": "The 'Reply All' Bonus Spreadsheet",
        "day": 2,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the CFO accidentally leaves executive bonuses in the company-wide salary freeze email... 💀 #emaildrama #corporatelife #antiwork #workplace #viral",
        "slides": [
            {
                "category": "CORPORATE DRAMA • SALARY FREEZE",
                "slide_num": "1 / 3",
                "initials": "DS",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#5E17EB",
                "sender_name": "Derek Stone",
                "timestamp": "Monday at 9:02 AM",
                "recipient": "All Company <all-staff@vortexenterprises.com>",
                "cc": "None",
                "subject": "Company-Wide Fiscal Restructuring & Annual Salary Freeze",
                "body": "Team,\n\nDue to severe macroeconomic headwinds and shifting market realities, executive leadership has enacted an immediate company-wide salary freeze for all non-executive personnel.\n\nAll merit raises, annual inflation adjustments, and departmental holiday bonuses are suspended indefinitely. We ask everyone to tighten their belts, increase billable output, and embrace our shared corporate sacrifice as one resilient family.\n\nPlease review the attached operational expense breakdown.\n\nDerek Stone\nChief Financial Officer",
                "swipe_text": "SWIPE FOR THE REPLY ALL",
                "voice": "en-US-BrianNeural",
                "speech_text": "The CFO sent a company-wide email: Fiscal Restructuring and Annual Salary Freeze. Team, due to severe macroeconomic headwinds and shifting market realities, executive leadership has enacted an immediate company-wide salary freeze for all non-executive personnel. All merit raises, annual inflation adjustments, and departmental holiday bonuses are suspended indefinitely. We ask everyone to tighten their belts, increase billable output, and embrace our shared corporate sacrifice as one resilient family. Please review the attached operational expense breakdown. Derek Stone, Chief Financial Officer."
            },
            {
                "category": "CORPORATE DRAMA • THE AUDIT",
                "slide_num": "2 / 3",
                "initials": "MC",
                "avatar_bg1": "#FF9500",
                "avatar_bg2": "#C93400",
                "sender_name": "Marcus Cole",
                "timestamp": "Monday at 9:34 AM",
                "recipient": "Derek Stone <d.stone@vortexenterprises.com>",
                "cc": "All Company <all-staff@vortexenterprises.com>",
                "subject": "RE: Company-Wide Fiscal Restructuring & Annual Salary Freeze",
                "body": "Derek,\n\nYou forgot to scrub the metadata and hidden tabs from the attached financial workbook before sending this to all four hundred employees.\n\nTab four, labeled Executive Incentive Allocations, shows you and the five other C-suite officers paid yourselves $4.8 million in discretionary performance bonuses yesterday afternoon. Your personal bonus alone equals thirty-two entry-level engineering salaries.\n\nCould leadership clarify how a seven-figure executive bonus pool aligns with our shared corporate sacrifice?\n\nAsking on behalf of the thirty-four engineers currently working twelve-hour shifts on production.\n\nMarcus Cole\nSenior Infrastructure Architect",
                "swipe_text": "SWIPE FOR THE CEO'S RESPONSE",
                "voice": "en-US-EricNeural",
                "speech_text": "A Senior Architect hit Reply All to all 400 employees: Derek, you forgot to scrub the metadata and hidden tabs from the attached financial workbook before sending this to all four hundred employees. Tab four, labeled Executive Incentive Allocations, shows you and the five other C-suite officers paid yourselves 4.8 million dollars in discretionary performance bonuses yesterday afternoon. Your personal bonus alone equals thirty-two entry-level engineering salaries. Could leadership clarify how a seven-figure executive bonus pool aligns with our shared corporate sacrifice? Asking on behalf of the thirty-four engineers currently working twelve-hour shifts on production. Marcus Cole."
            },
            {
                "category": "CORPORATE DRAMA • EXECUTIVE DAMAGE CONTROL",
                "slide_num": "3 / 3",
                "initials": "RS",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#1E7E34",
                "sender_name": "Robert Sterling",
                "timestamp": "Monday at 11:15 AM",
                "recipient": "All Company <all-staff@vortexenterprises.com>",
                "cc": "Board of Directors",
                "subject": "RE: Company-Wide Fiscal Restructuring & Annual Salary Freeze",
                "body": "All,\n\nThe attachment included in earlier correspondence contained unfinalized preliminary models that do not reflect actual corporate compensation policy.\n\nEffective immediately, all planned executive bonus disbursements have been rescinded and returned to the general operating fund.\n\nThe salary freeze is permanently canceled, and the standard 4% annual cost-of-living adjustment will appear on your next payroll cycle.\n\nWe value complete transparency and thank Marcus for bringing this discrepancy to our urgent attention.\n\nRobert Sterling\nChief Executive Officer",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-GuyNeural",
                "speech_text": "Two hours later, the CEO sent this company-wide response: All, the attachment included in earlier correspondence contained unfinalized preliminary models that do not reflect actual corporate compensation policy. Effective immediately, all planned executive bonus disbursements have been rescinded and returned to the general operating fund. The salary freeze is permanently canceled, and the standard four percent annual cost-of-living adjustment will appear on your next payroll cycle. We value complete transparency and thank Marcus for bringing this discrepancy to our urgent attention. Robert Sterling, CEO."
            }
        ]
    },
    {
        "id": "email_03",
        "title": "The Weekend Wedding Emergency",
        "day": 3,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the project manager demands you leave your sister's wedding for a non-urgent button color fix... 💀 #emaildrama #workplace #techlife #antiwork #viral",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • BOUNDARY VIOLATION",
                "slide_num": "1 / 3",
                "initials": "CH",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#9B0000",
                "sender_name": "Chad Harrison",
                "timestamp": "Saturday at 1:15 PM",
                "recipient": "Tyler Hayes <t.hayes@cloudforge.io>",
                "cc": "None",
                "subject": "CRITICAL P0: Production Button Hex Code Discrepancy",
                "body": "Tyler,\n\nThe marketing team noticed the checkout button on our staging server is navy blue instead of royal indigo. This is a complete brand emergency.\n\nI see you are logged off. I do not care that your sister's wedding is this Saturday afternoon. You need to open your laptop, pull the repository, and deploy a hotfix to production immediately.\n\nIf this color code is not updated within two hours, I will report your insubordination to executive leadership on Monday morning.\n\nChad Harrison\nSenior Product Manager",
                "swipe_text": "SWIPE FOR THE ENGINEER'S REPLY",
                "voice": "en-US-GuyNeural",
                "speech_text": "On a Saturday afternoon, a project manager emailed the lead developer: Critical P0, Production Button Hex Code Discrepancy. Tyler, the marketing team noticed the checkout button on our staging server is navy blue instead of royal indigo. This is a complete brand emergency. I see you are logged off. I do not care that your sister's wedding is this Saturday afternoon. You need to open your laptop, pull the repository, and deploy a hotfix to production immediately. If this color code is not updated within two hours, I will report your insubordination to executive leadership on Monday morning. Chad Harrison."
            },
            {
                "category": "WORKPLACE DRAMA • THE CONTRACT CHECK",
                "slide_num": "2 / 3",
                "initials": "TH",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#0040AA",
                "sender_name": "Tyler Hayes",
                "timestamp": "Saturday at 1:45 PM",
                "recipient": "Chad Harrison <c.harrison@cloudforge.io>",
                "cc": "Engineering Leadership <eng-leads@cloudforge.io>",
                "subject": "RE: CRITICAL P0: Production Button Hex Code Discrepancy",
                "body": "Chad,\n\nFirst, this Jira ticket was filed three months ago and triaged by design as Priority 4 Low.\n\nSecond, our client SLA explicitly specifies a 36-hour response window for non-production styling adjustments.\n\nThird, per section 8 of our engineering contract, unapproved emergency weekend overrides require a minimum callout charge of $250 per hour with an eight-hour minimum ($2,000 total), billed directly to your department's discretionary budget.\n\nI have attached the authorization form. If you sign it, I will gladly log in after the reception. If not, see you Monday at 9:00 AM.\n\nTyler Hayes\nLead Frontend Engineer",
                "swipe_text": "SWIPE FOR THE VP'S INTERVENTION",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "Tyler replied from the reception and copied Engineering Leadership: Chad, first, this Jira ticket was filed three months ago and triaged by design as Priority 4 Low. Second, our client SLA explicitly specifies a 36-hour response window for non-production styling adjustments. Third, per section 8 of our engineering contract, unapproved emergency weekend overrides require a minimum callout charge of 250 dollars per hour with an eight-hour minimum, totaling two thousand dollars, billed directly to your department's discretionary budget. I have attached the authorization form. If you sign it, I will gladly log in after the reception. If not, see you Monday at 9:00 AM. Tyler."
            },
            {
                "category": "WORKPLACE DRAMA • THE VP INTERVENTION",
                "slide_num": "3 / 3",
                "initials": "ER",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#1E7E34",
                "sender_name": "Elena Rostova",
                "timestamp": "Saturday at 2:05 PM",
                "recipient": "Chad Harrison <c.harrison@cloudforge.io>",
                "cc": "Tyler Hayes <t.hayes@cloudforge.io>, Engineering Leadership",
                "subject": "RE: CRITICAL P0: Production Button Hex Code Discrepancy",
                "body": "Chad,\n\nDo not ever abuse our P0 emergency notification channel for a non-blocking CSS property again.\n\nTyler's PTO for his sister's wedding was approved six weeks ago. Furthermore, deploying non-essential code to production on a Saturday directly violates our zero-downtime deployment safety protocols.\n\nYour emergency override request is denied, and your access to engineering paging channels has been temporarily revoked until you complete our workflow triage training.\n\nTyler, turn off your phone and enjoy the wedding.\n\nElena Rostova\nVP of Engineering",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-AriaNeural",
                "speech_text": "Twenty minutes later, the VP of Engineering stepped in: Chad, do not ever abuse our P0 emergency notification channel for a non-blocking CSS property again. Tyler's PTO for his sister's wedding was approved six weeks ago. Furthermore, deploying non-essential code to production on a Saturday directly violates our zero-downtime deployment safety protocols. Your emergency override request is denied, and your access to engineering paging channels has been temporarily revoked until you complete our workflow triage training. Tyler, turn off your phone and enjoy the wedding. Elena Rostova, VP of Engineering."
            }
        ]
    },
    {
        "id": "email_04",
        "title": "The Stolen AI Patent",
        "day": 4,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When your director tries to take sole credit on your machine learning patent... 💀 #emaildrama #corporatelife #techdrama #workplace #viral",
        "slides": [
            {
                "category": "TECH DRAMA • IP THEFT",
                "slide_num": "1 / 3",
                "initials": "GV",
                "avatar_bg1": "#FF2D55",
                "avatar_bg2": "#8B0024",
                "sender_name": "Dr. Gregory Vance",
                "timestamp": "Tuesday at 11:20 AM",
                "recipient": "Maya Chen <m.chen@synthetixlabs.ai>",
                "cc": "None",
                "subject": "US Patent Application: Neural Optimization Algorithm",
                "body": "Maya,\n\nLegal has completed drafting the provisional patent application for the real-time neural network pruning architecture developed this quarter.\n\nDue to corporate intellectual property guidelines regarding strategic leadership representation, only senior department directors are listed as primary inventors on the filing. Your contributions as a research associate are recognized as technical execution.\n\nPlease sign the attached IP assignment waiver releasing all personal rights by end of day today.\n\nDr. Gregory Vance\nDirector of Data Science",
                "swipe_text": "SWIPE FOR THE RESEARCHER'S RECEIPTS",
                "voice": "en-US-BrianNeural",
                "speech_text": "A Data Science Director emailed a junior researcher: US Patent Application, Neural Optimization Algorithm. Maya, legal has completed drafting the provisional patent application for the real-time neural network pruning architecture developed this quarter. Due to corporate intellectual property guidelines regarding strategic leadership representation, only senior department directors are listed as primary inventors on the filing. Your contributions as a research associate are recognized as technical execution. Please sign the attached IP assignment waiver releasing all personal rights by end of day today. Dr. Gregory Vance."
            },
            {
                "category": "TECH DRAMA • THE GIT COMMITS",
                "slide_num": "2 / 3",
                "initials": "MC",
                "avatar_bg1": "#5856D6",
                "avatar_bg2": "#28258E",
                "sender_name": "Maya Chen",
                "timestamp": "Tuesday at 12:05 PM",
                "recipient": "Dr. Gregory Vance <g.vance@synthetixlabs.ai>",
                "cc": "Patent Counsel <patents@synthetixlabs.ai>, Research Ethics <ethics@synthetixlabs.ai>",
                "subject": "RE: US Patent Application: Neural Optimization Algorithm",
                "body": "Dr. Vance,\n\nI have CC'd corporate patent counsel and the head of university research compliance.\n\nThe mathematical formulation and code for this algorithm were authored entirely by me nine months before you joined this organization.\n\nI have attached cryptographic Git commit hashes, timestamped lab notebook entries, and peer-reviewed arXiv preprints establishing sole prior art.\n\nFiling a fraudulent patent declaration omitting the true inventor constitutes intentional inequitable conduct under 37 CFR § 1.56, which invalidates the patent and triggers personal civil liability.\n\nI will not be signing your assignment waiver.\n\nMaya Chen\nLead Research Fellow",
                "swipe_text": "SWIPE FOR CHIEF IP COUNSEL",
                "voice": "en-US-JennyNeural",
                "speech_text": "Maya copied Corporate Patent Counsel and Ethics: Dr. Vance, I have copied corporate patent counsel and the head of university research compliance. The mathematical formulation and code for this algorithm were authored entirely by me nine months before you joined this organization. I have attached cryptographic Git commit hashes, timestamped lab notebook entries, and peer-reviewed arXiv preprints establishing sole prior art. Filing a fraudulent patent declaration omitting the true inventor constitutes intentional inequitable conduct under 37 CFR section 1.56, which invalidates the patent and triggers personal civil liability. I will not be signing your assignment waiver. Maya Chen."
            },
            {
                "category": "TECH DRAMA • THE COUNSEL RULING",
                "slide_num": "3 / 3",
                "initials": "KR",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#1E7E34",
                "sender_name": "Katherine Ross",
                "timestamp": "Tuesday at 2:30 PM",
                "recipient": "Maya Chen <m.chen@synthetixlabs.ai>",
                "cc": "Dr. Gregory Vance <g.vance@synthetixlabs.ai>, Executive Committee",
                "subject": "RE: US Patent Application: Neural Optimization Algorithm",
                "body": "Maya,\n\nThank you for providing the comprehensive prior art documentation.\n\nOur patent committee has thoroughly verified your commit timestamps and laboratory notebooks. The application has been corrected to list you as the sole inventor, with full entitlement to the company's $5,000 inventor bonus and milestone equity grants.\n\nDr. Vance has been removed entirely from the filing, and an internal ethics review has been initiated regarding his communications.\n\nKatherine Ross\nSenior VP & Chief IP Counsel",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-AriaNeural",
                "speech_text": "That afternoon, the Chief IP Counsel replied: Maya, thank you for providing the comprehensive prior art documentation. Our patent committee has thoroughly verified your commit timestamps and laboratory notebooks. The application has been corrected to list you as the sole inventor, with full entitlement to the company's five-thousand-dollar inventor bonus and milestone equity grants. Dr. Vance has been removed entirely from the filing, and an internal ethics review has been initiated regarding his communications. Katherine Ross, Senior VP and Chief IP Counsel."
            }
        ]
    },
    {
        "id": "email_05",
        "title": "The 280-Mile Commute for a 15-Minute Photo",
        "day": 5,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When management orders a remote worker to drive 280 miles for a 15-minute photo op... 💀 #emaildrama #wfh #remotejob #antiwork #workplace #viral",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • RTO OVERREACH",
                "slide_num": "1 / 3",
                "initials": "TH",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#A30000",
                "sender_name": "Todd Higgins",
                "timestamp": "Wednesday at 7:50 AM",
                "recipient": "Nathan Drake <n.drake@novalogic.com>",
                "cc": "None",
                "subject": "MANDATORY IN-PERSON ATTENDANCE: Ribbon Cutting Ceremony",
                "body": "Nathan,\n\nTomorrow morning at 8:00 AM sharp, our district is hosting a ceremonial ribbon cutting for our newly renovated satellite warehouse in Springfield.\n\nAll regional staff are required in person for a fifteen-minute team promotional photograph with local media.\n\nI know you were hired as a fully remote employee based 140 miles away, but company culture requires face-to-face team presence. You are expected to drive in at your own expense. Non-attendance will be treated as an unexcused absence.\n\nTodd Higgins\nRegional Operations Manager",
                "swipe_text": "SWIPE FOR THE EXPENSE INVOICE",
                "voice": "en-US-GuyNeural",
                "speech_text": "A regional manager sent this email to a remote employee: Mandatory In-Person Attendance, Ribbon Cutting Ceremony. Nathan, tomorrow morning at 8:00 AM sharp, our district is hosting a ceremonial ribbon cutting for our newly renovated satellite warehouse in Springfield. All regional staff are required in person for a fifteen-minute team promotional photograph with local media. I know you were hired as a fully remote employee based 140 miles away, but company culture requires face-to-face team presence. You are expected to drive in at your own expense. Non-attendance will be treated as an unexcused absence. Todd Higgins."
            },
            {
                "category": "WORKPLACE DRAMA • THE CONTRACT INVOICE",
                "slide_num": "2 / 3",
                "initials": "ND",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#003A99",
                "sender_name": "Nathan Drake",
                "timestamp": "Wednesday at 8:25 AM",
                "recipient": "Todd Higgins <t.higgins@novalogic.com>",
                "cc": "Employee Relations <hr-relations@novalogic.com>",
                "subject": "RE: MANDATORY IN-PERSON ATTENDANCE: Ribbon Cutting Ceremony",
                "body": "Todd,\n\nPer clause 14 of my fully remote employment contract, my designated official duty station is my home address.\n\nAny mandatory travel beyond a 25-mile radius constitutes official corporate travel. Under standard company travel policy and IRS guidelines, a 280-mile round trip entitles me to:\n\n1. Mileage reimbursement at $0.67/mile ($187.60)\n2. Five hours of travel time billed at my overtime rate of $95/hour ($475.00)\n3. IRS standard single-day meal per diem ($74.00)\n\nThe total expense estimate of $736.60 is attached for your departmental pre-approval.\n\nNathan Drake\nSenior Systems Administrator",
                "swipe_text": "SWIPE FOR HR'S IMMEDIATE EXEMPTION",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "Nathan replied and copied Employee Relations: Todd, per clause 14 of my fully remote employment contract, my designated official duty station is my home address. Any mandatory travel beyond a 25-mile radius constitutes official corporate travel. Under standard company travel policy and IRS guidelines, a 280-mile round trip entitles me to: mileage reimbursement at 67 cents per mile, equaling 187 dollars; five hours of travel time billed at my overtime rate of 95 dollars per hour, totaling 475 dollars; and the IRS single-day meal per diem of 74 dollars. The total expense estimate of 736 dollars is attached for your departmental pre-approval. Nathan."
            },
            {
                "category": "WORKPLACE DRAMA • THE CANCELLATION",
                "slide_num": "3 / 3",
                "initials": "SJ",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#1E7E34",
                "sender_name": "Sarah Jenkins",
                "timestamp": "Wednesday at 9:10 AM",
                "recipient": "Nathan Drake <n.drake@novalogic.com>",
                "cc": "Todd Higgins <t.higgins@novalogic.com>, Operations Leadership",
                "subject": "RE: MANDATORY IN-PERSON ATTENDANCE: Ribbon Cutting Ceremony",
                "body": "Nathan,\n\nTodd's demand was sent in direct contravention of our enterprise remote work policies.\n\nYou are officially excused from tomorrow's ribbon-cutting event. Requiring a remote staff member to drive nearly five hours round trip for a fifteen-minute photo op is an unacceptable waste of company resources and employee time.\n\nPlease continue your regular remote duties as scheduled. Todd has been reminded that regional managers do not possess the authority to unilaterally override contractual remote working terms.\n\nSarah Jenkins\nHead of Employee Relations",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-JennyNeural",
                "speech_text": "Forty-five minutes later, HR stepped in: Nathan, Todd's demand was sent in direct contravention of our enterprise remote work policies. You are officially excused from tomorrow's ribbon-cutting event. Requiring a remote staff member to drive nearly five hours round trip for a fifteen-minute photo op is an unacceptable waste of company resources and employee time. Please continue your regular remote duties as scheduled. Todd has been reminded that regional managers do not possess the authority to unilaterally override contractual remote working terms. Sarah Jenkins, Head of Employee Relations."
            }
        ]
    },
    {
        "id": "email_06",
        "title": "The Medical Leave Surveillance",
        "day": 6,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the supervisor demands your confidential medical records because your Slack dot turned green... 💀 #emaildrama #corporatelife #antiwork #workplace #viral",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • PRIVACY VIOLATION",
                "slide_num": "1 / 3",
                "initials": "BW",
                "avatar_bg1": "#FF3B30",
                "avatar_bg2": "#A30000",
                "sender_name": "Brenda Walsh",
                "timestamp": "Thursday at 1:10 PM",
                "recipient": "Chloe Bennett <c.bennett@apexhealth.com>",
                "cc": "None",
                "subject": "UNACCEPTABLE: Medical Leave Verification & Slack Activity",
                "body": "Chloe,\n\nYou called in sick this morning claiming severe bronchitis. However, multiple team leads noticed your Slack status showed a green active dot for seven minutes at 11:30 AM.\n\nIf you are well enough to check workplace messages, you are well enough to answer inbound support tickets.\n\nYou are required to submit an unredacted copy of your comprehensive physician visit notes, diagnostic summaries, and prescribed medication list by 5:00 PM today, or your sick pay will be withheld and you will face disciplinary probation.\n\nBrenda Walsh\nCustomer Success Supervisor",
                "swipe_text": "SWIPE FOR THE HIPAA CLAPBACK",
                "voice": "en-US-JennyNeural",
                "speech_text": "A supervisor emailed a sick employee: Unacceptable, Medical Leave Verification and Slack Activity. Chloe, you called in sick this morning claiming severe bronchitis. However, multiple team leads noticed your Slack status showed a green active dot for seven minutes at 11:30 AM. If you are well enough to check workplace messages, you are well enough to answer inbound support tickets. You are required to submit an unredacted copy of your comprehensive physician visit notes, diagnostic summaries, and prescribed medication list by 5:00 PM today, or your sick pay will be withheld and you will face disciplinary probation. Brenda Walsh."
            },
            {
                "category": "WORKPLACE DRAMA • THE LEGAL SHIELD",
                "slide_num": "2 / 3",
                "initials": "CB",
                "avatar_bg1": "#AF52DE",
                "avatar_bg2": "#5E17EB",
                "sender_name": "Chloe Bennett",
                "timestamp": "Thursday at 2:00 PM",
                "recipient": "Brenda Walsh <b.walsh@apexhealth.com>",
                "cc": "HR Compliance <hr-compliance@apexhealth.com>, Legal Services",
                "subject": "RE: UNACCEPTABLE: Medical Leave Verification & Slack Activity",
                "body": "Brenda,\n\nMy phone briefly pinged when you sent an all-staff announcement to the channel. Tapping a notification to dismiss it while resting does not invalidate doctor-ordered bed rest.\n\nDemanding unredacted medical notes and prescription lists directly violates the Americans with Disabilities Act, California labor privacy laws, and federal HIPAA protections. Employers are strictly limited to receiving a doctor's note verifying incapacitation and return-to-work dates, which I submitted at 8:00 AM.\n\nI have attached formal guidance from the Department of Fair Employment and Housing, along with a draft administrative complaint. If my paid sick leave is withheld, this complaint will be filed immediately.\n\nChloe Bennett",
                "swipe_text": "SWIPE FOR VP OF HR'S RESPONSE",
                "voice": "en-US-AriaNeural",
                "speech_text": "Chloe replied and copied Corporate Legal: Brenda, my phone briefly pinged when you sent an all-staff announcement to the channel. Tapping a notification to dismiss it while resting does not invalidate doctor-ordered bed rest. Demanding unredacted medical notes and prescription lists directly violates the Americans with Disabilities Act, state labor privacy laws, and federal HIPAA protections. Employers are strictly limited to receiving a doctor's note verifying incapacitation and return-to-work dates, which I submitted at 8:00 AM. I have attached formal guidance from the Department of Fair Employment and Housing, along with a draft administrative complaint. If my paid sick leave is withheld, this complaint will be filed immediately. Chloe Bennett."
            },
            {
                "category": "WORKPLACE DRAMA • THE HR DISCIPLINE",
                "slide_num": "3 / 3",
                "initials": "DC",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#1E7E34",
                "sender_name": "David Cho",
                "timestamp": "Thursday at 2:45 PM",
                "recipient": "Chloe Bennett <c.bennett@apexhealth.com>",
                "cc": "Brenda Walsh <b.walsh@apexhealth.com>, Executive Committee",
                "subject": "RE: UNACCEPTABLE: Medical Leave Verification & Slack Activity",
                "body": "Chloe,\n\nPlease accept our sincere apologies for supervisor Walsh's inappropriate demand. Her request for your private medical diagnoses and prescription history was entirely unlawful and contrary to company standards.\n\nYour statutory paid sick leave has already been approved and credited in our payroll system.\n\nSupervisor Walsh has been formally instructed to cease all contact with you during your medical recovery, and supervisory oversight of sick leave requests has been transferred to regional HR. Please focus entirely on your health and recovery.\n\nDavid Cho\nVP of Human Resources",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-GuyNeural",
                "speech_text": "Less than an hour later, the VP of HR intervened: Chloe, please accept our sincere apologies for supervisor Walsh's inappropriate demand. Her request for your private medical diagnoses and prescription history was entirely unlawful and contrary to company standards. Your statutory paid sick leave has already been approved and credited in our payroll system. Supervisor Walsh has been formally instructed to cease all contact with you during your medical recovery, and supervisory oversight of sick leave requests has been transferred to regional HR. Please focus entirely on your health and recovery. David Cho, VP of Human Resources."
            }
        ]
    },
    {
        "id": "email_07",
        "title": "The $14 Airport Parking Audit",
        "day": 7,
        "hour": "15",
        "min": "00",
        "tiktok_caption": "When the auditor rejects a $14 parking receipt after you closed a $500k deal... 💀 #emaildrama #maliciouscompliance #workplace #antiwork #viral",
        "slides": [
            {
                "category": "WORKPLACE DRAMA • AUDIT PETTINESS",
                "slide_num": "1 / 3",
                "initials": "KM",
                "avatar_bg1": "#FF9500",
                "avatar_bg2": "#C93400",
                "sender_name": "Kevin Miller",
                "timestamp": "Friday at 10:15 AM",
                "recipient": "Jason Bradley <j.bradley@veritasgroup.com>",
                "cc": "None",
                "subject": "EXPENSE REJECTION: Expense Report EX-88219",
                "body": "Jason,\n\nYour expense submission for last week's client summit in Chicago has been rejected.\n\nLine item four lists $14.00 for economy airport parking at Terminal 2. However, you failed to attach a physical, wet-ink handwritten parking receipt, only providing an automated credit card statement timestamp.\n\nCompany policy mandates original paper documentation for all transportation costs. You have 48 hours to obtain a certified replacement receipt from the airport parking authority, or this $14 will be deducted from your personal payroll check.\n\nKevin Miller\nInternal Audit Associate",
                "swipe_text": "SWIPE FOR THE SALES DIRECTOR'S REPLY",
                "voice": "en-US-EricNeural",
                "speech_text": "An internal auditor sent this expense rejection to a top sales director: Expense Rejection, Expense Report 88219. Jason, your expense submission for last week's client summit in Chicago has been rejected. Line item four lists 14 dollars for economy airport parking at Terminal 2. However, you failed to attach a physical, wet-ink handwritten parking receipt, only providing an automated credit card statement timestamp. Company policy mandates original paper documentation for all transportation costs. You have 48 hours to obtain a certified replacement receipt from the airport parking authority, or this 14 dollars will be deducted from your personal payroll check. Kevin Miller."
            },
            {
                "category": "WORKPLACE DRAMA • MALICIOUS COMPLIANCE",
                "slide_num": "2 / 3",
                "initials": "JB",
                "avatar_bg1": "#007AFF",
                "avatar_bg2": "#003A99",
                "sender_name": "Jason Bradley",
                "timestamp": "Friday at 11:00 AM",
                "recipient": "Kevin Miller <k.miller@veritasgroup.com>",
                "cc": "Finance Leadership <fin-execs@veritasgroup.com>",
                "subject": "RE: EXPENSE REJECTION: Expense Report EX-88219",
                "body": "Kevin,\n\nDuring that trip to Chicago, my sales team successfully closed a $500,000 recurring enterprise software contract.\n\nBecause I chose to drive my personal vehicle and utilize economy parking, I saved the firm $800 in executive limousine transit, $300 in airport valet fees, and $200 in airport luggage handling services.\n\nSince you insist on strict, literal adherence to corporate travel policy § 3.2, I have canceled my original discounted claim and resubmitted the fully compliant luxury black car service invoice, premium curbside assistance, and executive airport lounge charges totaling $1,460.00.\n\nThe updated expense report is now awaiting your formal audit sign-off.\n\nJason Bradley\nSenior Enterprise Sales Director",
                "swipe_text": "SWIPE FOR THE CHIEF ACCOUNTING OFFICER",
                "voice": "en-US-ChristopherNeural",
                "speech_text": "Jason replied and copied Finance Leadership: Kevin, during that trip to Chicago, my sales team successfully closed a 500,000 dollar recurring enterprise software contract. Because I chose to drive my personal vehicle and utilize economy parking, I saved the firm 800 dollars in executive limousine transit, 300 dollars in airport valet fees, and 200 dollars in airport luggage handling services. Since you insist on strict, literal adherence to corporate travel policy section 3.2, I have canceled my original discounted claim and resubmitted the fully compliant luxury black car service invoice, premium curbside assistance, and executive airport lounge charges totaling 1,460 dollars. The updated expense report is now awaiting your formal audit sign-off. Jason Bradley."
            },
            {
                "category": "WORKPLACE DRAMA • THE EXECUTIVE OVERRIDE",
                "slide_num": "3 / 3",
                "initials": "AP",
                "avatar_bg1": "#34C759",
                "avatar_bg2": "#1E7E34",
                "sender_name": "Arthur Pendelton",
                "timestamp": "Friday at 11:45 AM",
                "recipient": "Jason Bradley <j.bradley@veritasgroup.com>",
                "cc": "Kevin Miller <k.miller@veritasgroup.com>, Finance Leadership",
                "subject": "RE: EXPENSE REJECTION: Expense Report EX-88219",
                "body": "Jason,\n\nI have personally reviewed and overridden the audit rejection. Your original $14.00 economy parking expense has been approved with immediate direct deposit release.\n\nKevin, audit associates are expected to exercise basic commercial judgment and common sense. Costing the company hours of executive sales time over a fourteen-dollar automated parking charge is completely counterproductive.\n\nJason, thank you for your cost-conscious travel choices and congratulations on closing the enterprise agreement.\n\nArthur Pendelton\nChief Accounting Officer",
                "swipe_text": "FOLLOW FOR DAILY INBOX DRAMA",
                "voice": "en-US-BrianNeural",
                "speech_text": "Forty-five minutes later, the Chief Accounting Officer replied: Jason, I have personally reviewed and overridden the audit rejection. Your original fourteen-dollar economy parking expense has been approved with immediate direct deposit release. Kevin, audit associates are expected to exercise basic commercial judgment and common sense. Costing the company hours of executive sales time over a fourteen-dollar automated parking charge is completely counterproductive. Jason, thank you for your cost-conscious travel choices and congratulations on closing the enterprise agreement. Arthur Pendelton, Chief Accounting Officer."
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
    final_output = OUT_DIR / f"{story_id}_{story['title'].lower().replace(' ', '_').replace('\'', '').replace('$', '')}.mp4"
    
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
            
    final_output = OUT_DIR / f"{story_id}_{story['title'].lower().replace(' ', '_').replace('\'', '').replace('$', '')}.mp4"
    
    subprocess.run([
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0",
        "-i", concat_list,
        "-c", "copy",
        str(final_output)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    total_dur = get_audio_duration(str(final_output))
    print(f"🎉 Successfully rendered: {final_output.name} ({total_dur:.1f}s)")
    
    # Save schedule metadata for this story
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
    
    # Clean up temporary work dir
    shutil.rmtree(work_dir, ignore_errors=True)
    return story_meta

def main():
    print(f"🚀 Starting Email Drama Video Engine Batch (7 Stories)...")
    schedule_data = []
    
    for story in STORIES:
        meta = render_story_video(story)
        schedule_data.append(meta)
        
    sched_json_path = OUT_DIR / "email_drama_schedule.json"
    with open(sched_json_path, "w", encoding="utf-8") as f:
        json.dump(schedule_data, f, indent=2)
        
    print(f"\n=======================================================")
    print(f"✅ All 7 Email Drama Videos successfully rendered!")
    print(f"📁 Video Directory: {OUT_DIR}")
    print(f"📋 Schedule Plan: {sched_json_path}")
    print(f"=======================================================")

if __name__ == "__main__":
    main()
