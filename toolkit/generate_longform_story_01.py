#!/usr/bin/env python3
"""
Long-Form Story 01 Generator for @tiktokplaygames:
"The IT Admin Who Logged Everything"
Tier 1: 10–15 Minutes (~1,850 Words) + 60-Second Companion Trailer.
"""

import os
import sys
import json
import subprocess
from pathlib import Path

OUT_DIR = Path("/home/jeremy/PhoneShare/longform")
EDGE_TTS_BIN = "/home/jeremy/Documents/antigravity/keen-rutherford/toolkit/venv/bin/edge-tts"
VOICE = "en-US-ChristopherNeural"

STORY_METADATA = {
    "id": "longform_01",
    "title": "The IT Admin Who Logged Everything",
    "genre": "Corporate / Tech Revenge",
    "tier": "Tier 1 (10-15 Min)",
    "beats": [
        {
            "beat_num": 1,
            "title": "The Silent Mandate",
            "text": (
                "When our private equity firm bought out the tech startup I'd worked at for five years, "
                "they didn't bring in visionary product leaders or experienced engineers. They brought in Richard. "
                "Richard wore custom tailored suits, never made direct eye contact with anyone he considered subordinate, "
                "and within forty-eight hours of taking over the corner executive suite, he sent an encrypted ticket directly "
                "to my administrative queue with the highest priority flag in our system. The ticket contained a pre-compiled binary "
                "installer and a mandatory company-wide deployment manifest. The software was called WorkPulse Apex—an invasive piece "
                "of enterprise stalkerware designed to quietly record every keystroke, capture webcam snapshots every ten minutes, "
                "index active browser tabs, and track mouse movement down to the millisecond. Richard's email attached to the ticket was "
                "blunt and cold: 'Deploy this to all four hundred remote employee laptops by midnight. Do not disclose to staff. "
                "Compliance is mandatory.' As the senior systems administrator, I knew the labor laws in our state inside and out. "
                "Mandating covert, undisclosed surveillance on partially employee-subsidized machines was a catastrophic legal liability. "
                "When I pushed back and requested written clarification, Richard summoned me into his glass corner office. He leaned forward, "
                "tapped his pen on the mahogany desk, and said, 'You're in IT, Marcus. You keep the cables connected and the printers working. "
                "You do not make corporate policy. Deploy the package or your desk is cleared by Friday afternoon.' "
                "I looked him in the eye, nodded calmly, and assured him the deployment script would execute by 9 PM. "
                "What Richard didn't realize was that every single byte of telemetry from that software had to route directly through my firewall."
            )
        },
        {
            "beat_num": 2,
            "title": "The Bathroom Break Audit",
            "text": (
                "By Tuesday morning, the reality of Richard's surveillance state hit the engineering team like a freight train. "
                "Richard didn't just collect productivity telemetry—he actively weaponized it. At 11:30 AM, our lead frontend developer, "
                "Sarah—a brilliant senior engineer who had architected our core user interface while caring for an infant at home—was "
                "abruptly summoned into an unscheduled HR disciplinary call. Richard had configured the WorkPulse system to automatically "
                "flag any workstation that registered more than three consecutive minutes of mouse inactivity. Sarah had stepped away from "
                "her desk to warm up lunch and use the restroom. The automated script docked forty-five minutes from her billable sprint hours "
                "and logged a formal 'productivity violation' on her permanent personnel file. When Sarah confronted Richard in the general Slack "
                "channel, he responded publicly for all four hundred employees to see: 'Professionals who value their careers do not abandon "
                "their workstations during active sprint cycles. Future infractions will result in immediate termination without severance.' "
                "Within two hours, the entire company was in open revolt. People were terrified to look away from their monitors. Junior developers "
                "were literally taping optical computer mice to oscillating desk fans just to keep the cursors jittering. "
                "That afternoon, I opened the backend database console for WorkPulse to inspect the master user table. "
                "Every single employee was listed, color-coded in red, yellow, and green based on their algorithmic 'efficiency rating.' "
                "Sitting at the very top of the hierarchy, explicitly exempted from keystroke logging, webcam captures, and idle timeouts, "
                "was one single machine: Richard's personal executive MacBook Pro."
            )
        },
        {
            "beat_num": 3,
            "title": "The Packet Anomaly",
            "text": (
                "Because Richard had exempted his own laptop from the software, he genuinely believed his machine was invisible. "
                "He didn't understand the fundamental rule of enterprise networking: you don't need client-side stalkerware when you control "
                "the core firewalls, the DNS resolvers, and the layer-three routing switches. On Thursday evening at 8:45 PM, long after the "
                "office had emptied out and the remote engineers had logged off, our perimeter intrusion detection system pinged my phone with "
                "an abnormal bandwidth alert. A massive outbound encrypted data stream had initiated from inside our network. "
                "I immediately remoted into our packet inspection gateway and traced the origin IP. It wasn't an external cyber attack. "
                "It was originating from internal IP 192.168.1.104—Richard's executive laptop, tunneling in from his home fiber connection "
                "over the corporate VPN. What alarmed me wasn't just the sheer volume of data—it was the destination IP. "
                "The packets weren't heading toward our AWS cloud infrastructure, our enterprise GitHub accounts, or our internal Google Drive. "
                "They were routing through an encrypted proxy in Zurich, Switzerland, depositing data into a private storage cluster registered "
                "to an entity named 'Aegis Digital Assets LLC.' Over the course of three hours, Richard's workstation transferred over seventy-two "
                "gigabytes of heavily compressed tar archives. When I inspected the packet payload headers before the SSL wrapper fully engaged, "
                "I recognized the internal file naming conventions instantly: it was our proprietary algorithmic routing engine—the core intellectual "
                "property that represented our startup's eighty-million-dollar buyout valuation."
            )
        },
        {
            "beat_num": 4,
            "title": "The Offshore Shell",
            "text": (
                "I sat in my home office with the eerie blue glow of Wireshark reflecting across my monitors, my pulse hammering in my throat. "
                "This wasn't aggressive corporate micromanagement. This was systematic industrial espionage and corporate asset stripping. "
                "Over the next forty-eight hours, I conducted a quiet forensic investigation into Aegis Digital Assets LLC. "
                "Public business registry searches in Delaware revealed that Aegis had been incorporated exactly three weeks before our private "
                "equity firm finalized their buyout of our company. The registered agent on file was a standard nominee entity designed to shield "
                "ownership, but whoever set up the business had cut corners. When I pulled the corporate formation filings and matched them against "
                "the domain name registrar's WHOIS recovery records, the backup recovery phone number was identical to the personal cell phone "
                "Richard had entered on his internal executive emergency contact form. The predatory scheme became terrifyingly clear. "
                "Richard had been installed by a rogue faction of the holding firm. His public assignment was to terrorize the engineering department, "
                "fabricate a documented paper trail of 'underperformance,' and engineer a pretense to lay off sixty percent of the staff to drastically "
                "slash operational expenses. Meanwhile, behind closed doors, he was secretly stealing our proprietary source code, our machine learning "
                "models, and our client databases. Once he bankrupted our domestic business, he planned to launch an identical clone platform overseas. "
                "If I walked into HR with raw network logs, Richard would simply claim his laptop had been infected with malware, erase his local drive, "
                "and terminate me on the spot."
            )
        },
        {
            "beat_num": 5,
            "title": "The Honeytoken Trap",
            "text": (
                "If you want to permanently disarm an executive caught stealing company property, you don't confront them prematurely. "
                "You build them an irresistible golden runway. I scheduled a secret, out-of-band Signal conference call with Elena, our Director "
                "of Product, and David, our Chief Legal Counsel, who had been with our startup since its inception. When I shared my screen and walked "
                "David through the packet captures, the Delaware filings, and the Swiss server traces, the blood completely drained from his face. "
                "'Marcus,' David whispered, his voice trembling with rage, 'if that codebase leaves the country, this company is insolvent by the "
                "end of the quarter. Can we legally prove beyond reasonable doubt that Richard personally and intentionally executed this theft?' "
                "I replied: 'Not with the current packet captures alone. He can claim plausible deniability. But we can set a trap he can never escape.' "
                "That night, Elena and I engineered a sophisticated cybersecurity trap known as a honeytoken. We generated a dummy git repository "
                "titled 'Q4_Platform_Architecture_V2_Confidential.' Inside, we placed thousands of lines of realistic, meticulously structured "
                "proprietary code that simulated our next-generation neural processing engine. But woven deep inside the cryptographic encryption "
                "modules and database connection strings were active canary tokens—invisible tracking webhooks that would trigger an encrypted beacon "
                "the precise millisecond the archive was accessed, decompiled, or transferred to an unauthorized destination."
            )
        },
        {
            "beat_num": 6,
            "title": "The Bait is Taken",
            "text": (
                "On Monday morning at 9:15 AM, Elena casually sent a high-priority executive email to the leadership team, mentioning that the "
                "final production codebase for the V2 architecture had been archived in an isolated restricted engineering vault due to scheduled "
                "cloud maintenance. Within thirty-four minutes of that message landing in Richard's inbox, my phone vibrated violently against my desk. "
                "Our domain controller logged an administrative privilege escalation request. Richard had accessed the secure vault using his master "
                "executive override key. For five continuous minutes, his laptop queried the repository directory structure. Then, the transfer initiated. "
                "The canary token immediately broadcast its first silent alert to our external logging server: 'Archive downloaded by authorized session: "
                "R_VANCE_MACBOOK.' Exactly fourteen minutes later, a second beacon fired from an IP address resolving to Zurich, Switzerland: "
                "'Watermarked archive extracted and mounted on external cluster.' Richard had packaged the entire dummy repository, funneled it "
                "through his private VPN tunnel, and delivered it directly onto the Aegis Digital server. He had no clue that every single file he "
                "had just transferred was cryptographically watermarked with his user credentials, digitally signed with an immutable timestamp, "
                "and notarized on an external, tamper-proof blockchain ledger."
            )
        },
        {
            "beat_num": 7,
            "title": "The Emergency All-Hands Confrontation",
            "text": (
                "Tuesday afternoon at 2:00 PM was our mandatory company-wide video conference. Richard had published an all-hands invite titled "
                "'Q4 Operational Restructuring and Staffing Alignments.' Everyone across the organization understood what that meant: mass terminations. "
                "Four hundred remote employees dialed into the Zoom conference call, cameras disabled, the virtual silence heavy with dread. "
                "Richard appeared on the main stage in a tailored navy blazer, looking relaxed, polished, and completely in control. He adjusted his "
                "microphone, smiled politely, and began speaking: 'Good afternoon, team. Due to severe macroeconomic headwinds and our internal WorkPulse "
                "metrics revealing an unacceptable volume of idle hours across multiple engineering squads, leadership must execute difficult operational "
                "reductions today...' At that exact second, David, our Chief Legal Counsel, unmuted his audio. 'Excuse me, Richard. Before you proceed with "
                "any announcements, there is an urgent governance matter from the Board of Directors.' Richard's smile froze, his eyes narrowing. "
                "'David, this is a scheduled operational town hall. We can address legal matters offline.' 'I'm afraid that is impossible,' David stated "
                "with absolute authority. At that moment, I executed a pre-staged override script from my terminal. Richard's Zoom screen share was "
                "abruptly hijacked. Instead of his corporate slide deck, my script projected the live Wireshark forensic packet captures, the Delaware "
                "corporate filings for Aegis Digital Assets LLC, and the active Swiss server logs displaying his laptop transferring over seventy gigabytes "
                "of trade secrets in real time."
            )
        },
        {
            "beat_num": 8,
            "title": "The Aftermath & The Whistleblower Payout",
            "text": (
                "The silence across that Zoom call with four hundred employees watching was complete and suffocating. Richard's face turned completely "
                "ashen. He frantically stabbed at his trackpad, attempting to kill the screen share, but I had already locked his administrative credentials, "
                "revoked his VPN certificate, and isolated his machine on a quarantine VLAN. Over the conference audio, David delivered the final blow: "
                "'Richard, your employment is terminated effective immediately for cause. Federal marshals and forensic investigators are currently "
                "arriving at your personal residence with a court-ordered preservation order and a criminal search warrant.' Richard slammed his laptop "
                "shut, abruptly dropping from the call. Two weeks later, our startup's original founders and majority board members voted unanimously "
                "to void the predatory buyout agreement. The invasive WorkPulse surveillance software was permanently purged from every company machine. "
                "Because David and I had filed an official whistleblower report with the SEC and the Department of Justice detailing intentional intellectual "
                "property theft prior to orchestrated bankruptcy, our team secured complete legal protection. Six months later, federal regulators resolved "
                "the enforcement action with substantial financial penalties and restitution—twenty percent of which was officially distributed as a statutory "
                "whistleblower reward. As for me, I'm still the senior network administrator. But whenever an overzealous manager joins the team and asks "
                "about monitoring employee productivity, I point to the server rack blinking quietly in the corner and give them one piece of advice: "
                "'Do your job and keep your hands clean. Because in this company, the network logs everything.'"
            )
        }
    ],
    "trailer": {
        "title": "Trailer: The IT Admin Who Logged Everything",
        "text": (
            "When our new private equity CEO secretly forced invasive stalkerware onto 400 employee laptops to dock our pay for 3-minute bathroom breaks, "
            "he thought he was completely untouchable. The software recorded every keystroke, took webcam photos every ten minutes, and penalized our best "
            "engineers for stepping away to grab coffee. But he exempted one machine from the surveillance: his own personal MacBook Pro. "
            "He assumed because he was exempt, he was invisible. He forgot that as the senior network administrator, every single byte of internet traffic "
            "in the entire company has to flow directly through my firewall. Late Thursday night, our intrusion detection alarm went off. "
            "It was the CEO's personal laptop, secretly siphoning seventy-two gigabytes of our core proprietary source code to an offshore shell company in Switzerland. "
            "He was preparing to bankrupt our startup and launch a clone platform overseas. So I built a trap. "
            "The full 13-minute story is live right now on our profile—tap our page to see what happened when we ambushed him live on the all-hands Zoom call."
        )
    }
}

def generate_audio_assets():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # Save full script JSON
    meta_path = OUT_DIR / "story_01_metadata.json"
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(STORY_METADATA, f, indent=2)
    print(f"Saved metadata to {meta_path}")

    # 1. Full Story Audio & VTT
    full_text = "\n\n".join([beat["text"] for beat in STORY_METADATA["beats"]])
    full_text_path = OUT_DIR / "story_01_full_script.txt"
    full_text_path.write_text(full_text, encoding="utf-8")
    
    full_mp3 = OUT_DIR / "story_01_the_it_admin_who_logged_everything.mp3"
    full_vtt = OUT_DIR / "story_01_the_it_admin_who_logged_everything.vtt"
    
    print("\nSynthesizing Full Story Audio via Edge-TTS (ChristopherNeural)...")
    cmd_full = [
        EDGE_TTS_BIN,
        "--voice", VOICE,
        "--file", str(full_text_path),
        "--write-media", str(full_mp3),
        "--write-subtitles", str(full_vtt)
    ]
    subprocess.run(cmd_full, check=True)
    
    probe_full = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(full_mp3)],
        text=True
    ).strip()
    dur_full = float(probe_full)
    print(f"✅ Full Story Audio complete: {dur_full:.1f}s ({dur_full/60:.2f} minutes) -> {full_mp3}")

    # 2. Companion Trailer Audio & VTT
    trailer_text = STORY_METADATA["trailer"]["text"]
    trailer_text_path = OUT_DIR / "trailer_01_script.txt"
    trailer_text_path.write_text(trailer_text, encoding="utf-8")
    
    trailer_mp3 = OUT_DIR / "trailer_01_the_it_admin_who_logged_everything.mp3"
    trailer_vtt = OUT_DIR / "trailer_01_the_it_admin_who_logged_everything.vtt"
    
    print("\nSynthesizing 60s Trailer Audio via Edge-TTS...")
    cmd_trailer = [
        EDGE_TTS_BIN,
        "--voice", VOICE,
        "--file", str(trailer_text_path),
        "--write-media", str(trailer_mp3),
        "--write-subtitles", str(trailer_vtt)
    ]
    subprocess.run(cmd_trailer, check=True)
    
    probe_trailer = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(trailer_mp3)],
        text=True
    ).strip()
    dur_trailer = float(probe_trailer)
    print(f"✅ Trailer Audio complete: {dur_trailer:.1f}s -> {trailer_mp3}")

if __name__ == "__main__":
    generate_audio_assets()
