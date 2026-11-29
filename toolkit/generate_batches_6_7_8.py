import json
import datetime
from pathlib import Path

def generate_slots(start_date_str: str, batch_num: int):
    start_dt = datetime.date.fromisoformat(start_date_str)
    daily_times = [
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        [("10:00 AM", "10", "00"), ("4:00 PM", "16", "00")],
    ]
    slots = []
    vol_a = (batch_num - 1) * 2 + 1
    vol_b = (batch_num - 1) * 2 + 2
    story_idx = 0
    for day_offset, times in enumerate(daily_times):
        day_date = start_dt + datetime.timedelta(days=day_offset)
        month_abbr = day_date.strftime("%b")
        yt_date = f"{month_abbr} {day_date.day}, {day_date.year}"
        day_num = day_date.day
        for yt_time, tt_hour, tt_min in times:
            related_vol = vol_a if story_idx < 10 else vol_b
            slots.append({
                "day_index": day_offset + 1,
                "date_iso": day_date.isoformat(),
                "yt_date": yt_date,
                "yt_time": yt_time,
                "day": day_num,
                "vol": f"Vol. {related_vol}",
                "related_vol": related_vol,
                "tt_day": day_num,
                "tt_hour": tt_hour,
                "tt_min": tt_min
            })
            story_idx += 1
    return slots

def build_batch(batch_num, start_date, stories_raw):
    slots = generate_slots(start_date, batch_num)
    for i, story in enumerate(stories_raw):
        slot = slots[i]
        story["scheduled_slot"] = f"Day {slot['day_index']} - {slot['yt_time']}"
        story["schedule"] = slot
        story["related_vol"] = slot["related_vol"]
    out_file = Path(f"toolkit/batch_stories_batch{batch_num}_20.json")
    out_file.write_text(json.dumps(stories_raw, indent=2), encoding="utf-8")
    print(f"✅ Generated Batch {batch_num} with {len(stories_raw)} stories ({out_file})")

# Let's craft stories for Batch 6 (101-120), Batch 7 (121-140), and Batch 8 (141-160)
print("Helper ready for batches 6, 7, 8")
