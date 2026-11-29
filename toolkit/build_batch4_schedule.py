import json
from pathlib import Path

STORIES_DIR = Path("/home/jeremy/Documents/antigravity/keen-rutherford/stories/text_songs")
OUT_FILE = STORIES_DIR / "songs_batch4_schedule.json"

SCHEDULE_SLOTS = [
    # Story 35
    {
        "id": "story_35",
        "day": 8,
        "hour": "12",
        "min": "00",
        "tiktok_caption": "When your neighbor runs an orange extension cord across your lawn to charge his Tesla for free... 💀 Drop a follow for daily drama 💀 #poppunk #texts #neighborproblems #textdrama #relatable"
    },
    # Story 36
    {
        "id": "story_36",
        "day": 8,
        "hour": "19",
        "min": "00",
        "tiktok_caption": "When the bride demands $650 for her celebrity stylist because 'photos are a team sport'... 💀 Drop a follow for daily drama 💀 #poppunk #texts #bridezilla #weddingdrama #relatable"
    },
    # Story 37
    {
        "id": "story_37",
        "day": 9,
        "hour": "12",
        "min": "00",
        "tiktok_caption": "When your roommate sends an itemized PDF billing $0.12 for three pats of Kerrygold butter... 💀 Drop a follow for daily drama 💀 #poppunk #texts #roommatedrama #pettyrevenge #relatable"
    },
    # Story 38
    {
        "id": "story_38",
        "day": 9,
        "hour": "19",
        "min": "00",
        "tiktok_caption": "When your neighbor borrows your brand new lawnmower, fills it with diesel, and asks for scrap money... 💀 Drop a follow for daily drama 💀 #poppunk #texts #neighborfromhell #lawncare #relatable"
    },
    # Story 39
    {
        "id": "story_39",
        "day": 10,
        "hour": "12",
        "min": "00",
        "tiktok_caption": "When the Marketplace buyer demands free delivery and 4 flights of stairs for a $20 couch... 💀 Drop a follow for daily drama 💀 #poppunk #texts #marketplace #lowballer #relatable"
    },
    # Story 40
    {
        "id": "story_40",
        "day": 10,
        "hour": "19",
        "min": "00",
        "tiktok_caption": "When your coworker padlocks the office thermostat at 78 degrees in the middle of July... 💀 Drop a follow for daily drama 💀 #poppunk #texts #officedrama #workplacehumor #relatable"
    },
    # Story 41
    {
        "id": "story_41",
        "day": 11,
        "hour": "12",
        "min": "00",
        "tiktok_caption": "When the passenger behind you puts bare feet on your armrest so you AirDrop a high-res photo... 💀 Drop a follow for daily drama 💀 #poppunk #texts #airplanetravel #pettyrevenge #relatable"
    },
    # Story 42
    {
        "id": "story_42",
        "day": 11,
        "hour": "19",
        "min": "00",
        "tiktok_caption": "When the upstairs neighbor invoices you $75 because your dog barked at the mailman for 2 seconds... 💀 Drop a follow for daily drama 💀 #poppunk #texts #karen #neighborproblems #relatable"
    },
    # Story 43
    {
        "id": "story_43",
        "day": 12,
        "hour": "12",
        "min": "00",
        "tiktok_caption": "When your buddy sends a $200 Venmo for 'tent depreciation wear and tear' on a camping trip... 💀 Drop a follow for daily drama 💀 #poppunk #texts #campinglife #cheapfriends #relatable"
    },
    # Story 44
    {
        "id": "story_44",
        "day": 12,
        "hour": "19",
        "min": "00",
        "tiktok_caption": "When your coworker charges a $40 detailing fee for three sesame seeds after a 2-mile carpool... 💀 Drop a follow for daily drama 💀 #poppunk #texts #carpool #pettyboss #relatable"
    },
    # Story 45
    {
        "id": "story_45",
        "day": 13,
        "hour": "12",
        "min": "00",
        "tiktok_caption": "When the gym bro reserves three benches for 45 minutes with a sweaty towel and a shaker cup... 💀 Drop a follow for daily drama 💀 #poppunk #texts #gymhumor #gymrat #relatable"
    },
    # Story 46
    {
        "id": "story_46",
        "day": 13,
        "hour": "19",
        "min": "00",
        "tiktok_caption": "When the landlord charges $800 to fix two tiny picture nail holes on move-out... 💀 Drop a follow for daily drama 💀 #poppunk #texts #landlordproblems #badlandlords #relatable"
    },
    # Story 47
    {
        "id": "story_47",
        "day": 14,
        "hour": "12",
        "min": "00",
        "tiktok_caption": "When the mom docks your babysitting pay by $18 for drinking an organic apple juice box... 💀 Drop a follow for daily drama 💀 #poppunk #texts #babysitter #entitledparents #relatable"
    },
    # Story 48
    {
        "id": "story_48",
        "day": 14,
        "hour": "19",
        "min": "00",
        "tiktok_caption": "When the birthday girl orders $300 in wagyu and tequila and demands an even split with the salad person... 💀 Drop a follow for daily drama 💀 #poppunk #texts #splitwise #birthdaydrama #relatable"
    }
]

def main():
    items = []
    for slot in SCHEDULE_SLOTS:
        story_files = list(STORIES_DIR.glob(f"{slot['id']}_*.json"))
        if not story_files:
            continue
        with open(story_files[0], "r", encoding="utf-8") as f:
            data = json.load(f)
        
        items.append({
            "id": slot["id"],
            "title": data["title"],
            "file_path": data["output_file"],
            "audio_file": data["audio_file"],
            "day": slot["day"],
            "hour": slot["hour"],
            "min": slot["min"],
            "tiktok_caption": slot["tiktok_caption"]
        })
        
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2)
        
    print(f"🎉 Created {OUT_FILE} with {len(items)} scheduled slots for Nov 8-14!")

if __name__ == "__main__":
    main()
