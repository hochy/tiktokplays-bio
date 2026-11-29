#!/usr/bin/env python3
"""
Generates Batch 7 (Stories 77-90) for FourLights (@fourlights_main).
Target week: Sunday Nov 29 to Saturday Dec 5, 2026.
2 songs per day (12:00 PM and 7:00 PM CST).
"""

import os
import json
from pathlib import Path

STORIES_DIR = Path("stories/text_songs")
STORIES_DIR.mkdir(parents=True, exist_ok=True)

BATCH7 = [
    {
        "id": "story_77",
        "title": "The Borrowed Snowblower Empty Gas Tank Heist",
        "day": 29,
        "hour": "12",
        "min": "00",
        "style": "driving 2000s skate punk, crunchy power chords, punchy bassline, male vocals, fast 152 BPM, immediate vocals no intro",
        "hook_sub": "When Gary Returns Your 2-Stage Snowblower Bone Dry",
        "messages": [
            {"sender": "them", "text": "Put your snowblower back in your detached garage. Left the garage door unlocked."},
            {"sender": "me", "text": "Gary you cleared five driveways on our cul-de-sac and brought it back with an empty gas tank?!"},
            {"sender": "them", "text": "Small equipment sharing is neighborly community goodwill. Gasoline evaporates in sub-zero air."},
            {"sender": "me", "text": "Five gallons of ninety-three octane ethanol-free does not evaporate in forty-five minutes Gary!"},
            {"sender": "them", "text": "I replaced the fuel with premium carburetor stabilizer additive. You should be reimbursing me."},
            {"sender": "me", "text": "You put windshield wiper fluid in my 4-stroke Briggs and Stratton engine Gary!"},
            {"sender": "them", "text": "It keeps the fuel lines from icing over. Stop screaming over minor winter maintenance."},
            {"sender": "me", "text": "Small claims court summons is arriving Tuesday with the two-hundred-dollar mechanic flush receipt :)"}
        ]
    },
    {
        "id": "story_78",
        "title": "The Holiday Office Cookie Swap Tupperware Ransom",
        "day": 29,
        "hour": "19",
        "min": "00",
        "style": "snarky female-fronted 2000s pop punk, bouncy rhythm guitars, driving drums, sarcastic vocals, 144 BPM, immediate vocals no intro",
        "hook_sub": "When The Office Manager Holds Your Glass Tupperware Hostage",
        "messages": [
            {"sender": "them", "text": "Your glass Pyrex container from the department cookie swap was claimed as company breakroom property."},
            {"sender": "me", "text": "Brenda I brought three dozen iced ginger snaps in my grandmother's heirloom glass dish?!"},
            {"sender": "them", "text": "Unlabeled containers left in common culinary space past 5 PM revert to communal office ownership."},
            {"sender": "me", "text": "It has my name engraved on the bottom with industrial diamond laser etching!"},
            {"sender": "them", "text": "Corporate policy prohibits personal property storage in shared refrigeration zones."},
            {"sender": "me", "text": "It wasn't in the fridge! You have it sitting on your desk filled with wrapped Werther's Originals!"},
            {"sender": "them", "text": "Twenty dollar executive handling fee payable to sunshine committee fund to release the dish."},
            {"sender": "me", "text": "HR Director just walked into your cubicle Brenda. Hand over grandma's dish before you get written up :)"}
        ]
    },
    {
        "id": "story_79",
        "title": "The Landlord's $450 Snow Shovel Sidewalk Penalty",
        "day": 30,
        "hour": "12",
        "min": "00",
        "style": "aggressive 2000s pop punk, gritty guitars, driving drums, snarky male vocals, 148 BPM, immediate vocals no intro",
        "hook_sub": "When The Landlord Fines You For Snow Falling During Working Hours",
        "messages": [
            {"sender": "them", "text": "Assessed a $450 fine to your tenant portal for un-cleared snow on front sidewalk."},
            {"sender": "me", "text": "It has been snowing for twenty minutes and I am literally sitting at my office desk downtown!"},
            {"sender": "them", "text": "Municipal ordinance mandates pedestrian walkways remain clear of frozen precipitation at all times."},
            {"sender": "me", "text": "City code gives residents twenty-four hours after the blizzard stops falling to shovel walkways!"},
            {"sender": "them", "text": "Our lease addendum paragraph 4B supersedes municipal grace periods. Snow must be shoveled dynamically."},
            {"sender": "me", "text": "You want me to hire a psychic to shovel snowflakes before they hit the concrete sidewalk?!"},
            {"sender": "them", "text": "Pay the four-fifty or late penalties accrue at fifty dollars per hour until cleared."},
            {"sender": "me", "text": "City tenant advocacy board just flagged your illegal fee. Enjoy the mandatory housing audit :)"}
        ]
    },
    {
        "id": "story_80",
        "title": "The Marketplace Free Delivery To The 4th Floor Walkup",
        "day": 30,
        "hour": "19",
        "min": "00",
        "style": "fast catchy pop-punk, driving four-on-the-floor beat, energetic female vocals, 150 BPM, immediate vocals no intro",
        "hook_sub": "When A Facebook Buyer Demands Free 4th-Floor Couch Carrying",
        "messages": [
            {"sender": "them", "text": "I bought your oak dresser on Marketplace. When are you delivering it to my 4th floor walkup apartment?"},
            {"sender": "me", "text": "The listing clearly says 'Local Pickup Only. Bring your own truck and two strong people'!"},
            {"sender": "them", "text": "I drive a Toyota Prius and have acute lumbar spine tenderness. Sellers provide full curbside transport."},
            {"sender": "me", "text": "I sold you a solid three-hundred-pound solid oak antique bureau for thirty-five dollars!"},
            {"sender": "them", "text": "If you don't carry it up four flights of stairs by tonight I will report your profile for fraud."},
            {"sender": "me", "text": "You haven't even paid me the thirty-five dollars yet! You just sent an offer message!"},
            {"sender": "them", "text": "Verbal agreement in digital messenger constitutes a binding delivery contract. I expect it by six."},
            {"sender": "me", "text": "Listing just marked sold to a nice couple with a Ford F-150. Enjoy your Prius ride home :)"}
        ]
    },
    {
        "id": "story_81",
        "title": "The HOA 8:01 PM Christmas Light Curfew Fine",
        "day": 1,
        "hour": "12",
        "min": "00",
        "style": "energetic skate punk, driving rhythm guitar, snarky male vocals, punchy drums, 154 BPM, immediate vocals no intro",
        "hook_sub": "When The HOA President Fines You For Christmas Lights At 8:01 PM",
        "messages": [
            {"sender": "them", "text": "Violation citation issued for holiday light illuminations active past 8:00 PM curfew."},
            {"sender": "me", "text": "Brenda it is December 1st and my digital timer switched off at exactly 8:01 PM!"},
            {"sender": "them", "text": "One minute of unpermitted lumen pollution degrades nighttime neighborhood ambient luxury standards."},
            {"sender": "me", "text": "They are warm white LED twinkle lights on two small boxwood shrubs in my private flowerbed!"},
            {"sender": "them", "text": "Two hundred dollar citation payable by Friday or a lien will be filed against property deed."},
            {"sender": "me", "text": "Brenda you have a fifteen-foot inflatable mechanized Grinch playing techno music in your front yard right now!"},
            {"sender": "them", "text": "The executive committee granted architectural variance for artistic lawn prestige installations."},
            {"sender": "me", "text": "City zoning inspector just notified your Grinch violates noise decibel limits. Timer set for 8:00 :)"}
        ]
    },
    {
        "id": "story_82",
        "title": "The Coworker's Space Heater Circuit Breaker War",
        "day": 1,
        "hour": "19",
        "min": "00",
        "style": "fast crunchy pop-punk, driving bassline, male vocals, punchy snares, 146 BPM, immediate vocals no intro",
        "hook_sub": "When A Coworker Trips The Entire Office Circuit Breaker",
        "messages": [
            {"sender": "them", "text": "Did you report my ceramic space heater to facilities maintenance again?"},
            {"sender": "me", "text": "Derek you plugged three 1500-watt ceramic heaters into a single daisy-chained power strip!"},
            {"sender": "them", "text": "My desk pod is directly underneath the commercial HVAC intake vent. I am experiencing hypothermia."},
            {"sender": "me", "text": "The ambient office thermostat says seventy-two degrees! You blew the breaker for thirty workstations!"},
            {"sender": "them", "text": "Warm ambient environments stimulate cognitive dopamine for outbound client pipeline sales calls."},
            {"sender": "me", "text": "You killed power to the local database server right in the middle of our quarterly migration deploy!"},
            {"sender": "them", "text": "Bring a warm fleece throw blanket to the office if you can't handle professional tropical comfort."},
            {"sender": "me", "text": "Facilities just confiscated all three heaters and handed you a company fleece sweater. Stay warm :)"}
        ]
    },
    {
        "id": "story_83",
        "title": "The $65 Group Dinner Separate Check Split Standoff",
        "day": 2,
        "hour": "12",
        "min": "00",
        "style": "catchy upbeat 2000s pop punk, bright clean guitars, female vocals, punchy drums, 142 BPM, immediate vocals no intro",
        "hook_sub": "When Someone Tries To Split A $600 Dinner Evenly",
        "messages": [
            {"sender": "them", "text": "Hey total bill was $640 for eight people so everyone owes eighty dollars! Sent you a Venmo request."},
            {"sender": "me", "text": "Chloe I had a garden salad and a club soda! My total was fourteen dollars?!"},
            {"sender": "them", "text": "We always split group birthday dinners evenly to keep the payment math simple and friendly!"},
            {"sender": "me", "text": "You and your boyfriend ordered two Wagyu ribeyes, three craft cocktails, and the molten lava cake!"},
            {"sender": "them", "text": "Celebrating friends is about shared communal connection, not petty spreadsheet line-item accounting."},
            {"sender": "me", "text": "Communal connection does not mean subsidizing sixty-dollar steak dinners for two people!"},
            {"sender": "them", "text": "If you decline that request you are creating toxic social friction within the entire friend circle."},
            {"sender": "me", "text": "Sent the server twenty dollars directly for my salad plus tip. Enjoy your eighty dollar ribeye :)"}
        ]
    },
    {
        "id": "story_84",
        "title": "The Airbnb Host's $300 Hot Tub Chemical Fine",
        "day": 2,
        "hour": "19",
        "min": "00",
        "style": "aggressive modern pop-punk, crunchy rhythm guitars, driving drums, male vocals, 150 BPM, immediate vocals no intro",
        "hook_sub": "When An Airbnb Host Fines You For Rainwater In The Spa",
        "messages": [
            {"sender": "them", "text": "Submitted a $300 damage claim through platform for chemical contamination of spa water."},
            {"sender": "me", "text": "We stayed for two nights and never even removed the thermal cover from the outdoor hot tub?!"},
            {"sender": "them", "text": "Sensor probes detected an unapproved drop in water pH level between Friday night and Sunday morning."},
            {"sender": "me", "text": "It rained three inches of torrential sleet and water seeped around the edge of your deck cover!"},
            {"sender": "them", "text": "Guests are contractually obligated to maintain chemical alkalinity balance regardless of outdoor weather."},
            {"sender": "me", "text": "You expected us to stand outside in a freezing rainstorm with litmus paper testing your pool chemistry?!"},
            {"sender": "them", "text": "Three hundred dollars covers commercial water drainage and pharmaceutical grade bromination treatment."},
            {"sender": "me", "text": "Sent the platform our timestamped video showing the cover locked. Claim denied in ten minutes :)"}
        ]
    },
    {
        "id": "story_85",
        "title": "The Gym Bro's 45-Minute Squat Rack Phone Scroll",
        "day": 3,
        "hour": "12",
        "min": "00",
        "style": "heavy energetic skate-punk, aggressive driving guitars, male vocals, rapid 155 BPM, immediate vocals no intro",
        "hook_sub": "When A Gym Bro Camps On The Only Squat Rack To Scroll TikTok",
        "messages": [
            {"sender": "them", "text": "Why did you complain to front desk staff about my progressive overload training program?"},
            {"sender": "me", "text": "Brad you have been sitting on the bench press for forty-five minutes watching TikTok clips!"},
            {"sender": "them", "text": "Central nervous system recovery between max effort working sets requires seven minutes minimum."},
            {"sender": "me", "text": "You haven't loaded a single weight plate on the barbell! You are using the rack as an armchair!"},
            {"sender": "them", "text": "Mind-muscle visualization and respiratory downregulation are foundational hypertrophy principles."},
            {"sender": "me", "text": "There are six people waiting in line behind you with gym towels while you watch video game streams!"},
            {"sender": "them", "text": "Ask to work in if you want to share equipment instead of snitching to minimum wage front desk teens."},
            {"sender": "me", "text": "I did ask to work in Gary! You told me my working weight would ruin your barbell knurling. Rack is mine now :)"}
        ]
    },
    {
        "id": "story_86",
        "title": "The In-Laws' $80 Sunday Roast Attendance Tax",
        "day": 3,
        "hour": "19",
        "min": "00",
        "style": "bright punchy pop punk, snappy snare, female vocals, sarcastic delivery, 145 BPM, immediate vocals no intro",
        "hook_sub": "When Your In-Laws Send A Venmo Invoice For Sunday Dinner",
        "messages": [
            {"sender": "them", "text": "Good morning! Sent an eighty-dollar Zelle request to split the pot roast expenses from Sunday."},
            {"sender": "me", "text": "Karen you invited us over to your house for family Sunday dinner as a holiday celebration?!"},
            {"sender": "them", "text": "Inflation has increased grocery market retail pricing. Families support matriarchal hospitality costs."},
            {"sender": "me", "text": "We brought two twenty-five-dollar pies from the local bakery and a thirty-dollar bottle of red wine!"},
            {"sender": "them", "text": "Dessert and wine are customary guest offerings. The meat entree was premium choice cut chuck roast."},
            {"sender": "me", "text": "You served overcooked beef stew in a crockpot and now you are charging your children forty dollars a plate?!"},
            {"sender": "them", "text": "Gratitude means honoring household financial balance. Settle the Zelle request before next Sunday."},
            {"sender": "me", "text": "Next Sunday we are eating pizza at home. Keep the eighty dollars Karen, we are busy :)"}
        ]
    },
    {
        "id": "story_87",
        "title": "The Flight Seat Swap For The Row 38 Middle Seat",
        "day": 4,
        "hour": "12",
        "min": "00",
        "style": "driving pop-punk, crunchy chords, snarky male vocals, fast drums, 150 BPM, immediate vocals no intro",
        "hook_sub": "When An Economy Passenger Demands Your Extra-Legroom Seat",
        "messages": [
            {"sender": "them", "text": "Hey man can you switch seats with my husband so our family can sit together across the aisle?"},
            {"sender": "me", "text": "I paid eighty dollars extra for this row 12 exit row aisle seat. Where is your husband sitting?"},
            {"sender": "them", "text": "He has seat 38B. It's the middle seat right next to the rear lavatory, but it's basically the same flight!"},
            {"sender": "me", "text": "You want me to give up thirty-six inches of exit row legroom for a non-reclining toilet middle seat?!"},
            {"sender": "them", "text": "Family unity during cross-country holiday travel should matter more than selfish leg space comfort."},
            {"sender": "me", "text": "Then why didn't your husband pay the eighty dollars to book row 12 when you bought the tickets?"},
            {"sender": "them", "text": "You are making our six-year-old child cry by refusing to cooperate with family seating!"},
            {"sender": "me", "text": "Flight attendant just handed me noise-canceling headphones. Enjoy row 38 with your husband :)"}
        ]
    },
    {
        "id": "story_88",
        "title": "The Babysitter's $30 DoorDash Delivery Deduction",
        "day": 4,
        "hour": "19",
        "min": "00",
        "style": "snarky female pop-punk, driving beat, punchy guitars, energetic delivery, 144 BPM, immediate vocals no intro",
        "hook_sub": "When The Parents Dock Your Pay For Ordering Dinner While Babysitting",
        "messages": [
            {"sender": "them", "text": "Transferred fifty dollars for six hours of sitting tonight. Deducted thirty dollars for food delivery."},
            {"sender": "me", "text": "Mrs. Higgins your verbal rate was twenty dollars an hour! That should be one hundred and twenty dollars?!"},
            {"sender": "them", "text": "A DoorDash driver delivered food to our front porch at 7 PM. Household delivery disturbs resting children."},
            {"sender": "me", "text": "You were gone from 4 PM until 10 PM and your pantry had half a box of dry crackers and tap water!"},
            {"sender": "them", "text": "Professional sitters bring packed meal provisions. We do not subsidize restaurant delivery distractions."},
            {"sender": "me", "text": "I paid for the burrito with my own debit card! You deducted thirty dollars from my pay for food I bought myself?!"},
            {"sender": "them", "text": "It was an administrative fee for unauthorized courier access to our private residential property."},
            {"sender": "me", "text": "Mom Facebook group has already seen your screenshots Mrs. Higgins. Good luck finding a sitter for date night :)"}
        ]
    },
    {
        "id": "story_89",
        "title": "The Carpool Gas Money 6-Month Retroactive Audit",
        "day": 5,
        "hour": "12",
        "min": "00",
        "style": "driving 2000s skate-punk, aggressive bassline, energetic male vocals, 152 BPM, immediate vocals no intro",
        "hook_sub": "When A Coworker Bills You For 6 Months Of Free Carpools",
        "messages": [
            {"sender": "them", "text": "Calculated our carpool mileage for the last six months. Sent a Venmo request for $340."},
            {"sender": "me", "text": "Dave we drive each other's cars alternating every single week?! We take turns driving!"},
            {"sender": "them", "text": "My Ford Explorer gets fourteen miles per gallon while your Civic gets thirty-five. My fuel cost was higher."},
            {"sender": "me", "text": "You chose to drive an eight-cylinder full-size SUV into downtown rush hour traffic Dave!"},
            {"sender": "them", "text": "Fuel equity dictates equalizing petroleum dollar burn rates across all vehicle platform participants."},
            {"sender": "me", "text": "You also insisted on driving sixty miles an hour in third gear with the air conditioning on full blast!"},
            {"sender": "them", "text": "Pay the three-forty or I will decline to provide automotive transport starting Monday morning."},
            {"sender": "me", "text": "I already bought my light rail train pass Dave. Enjoy burning forty dollars in gas alone on Monday :)"}
        ]
    },
    {
        "id": "story_90",
        "title": "The Secret Santa $2 Re-Gifted Mug Audit",
        "day": 5,
        "hour": "19",
        "min": "00",
        "style": "catchy upbeat pop punk, bouncy rhythm, male vocals, fast drums, 148 BPM, immediate vocals no intro",
        "hook_sub": "When The Office Manager Investigates Your Secret Santa Gift Price",
        "messages": [
            {"sender": "them", "text": "HR compliance flagged the coffee mug you gifted to Brenda in the department Secret Santa exchange."},
            {"sender": "me", "text": "Gary it was a brand new ceramic mug with a witty cat illustration wrapped in holiday cellophane?!"},
            {"sender": "them", "text": "Brenda discovered a ninety-nine-cent clearance sticker underneath the cardboard base price label."},
            {"sender": "me", "text": "The price limit was strictly set at twenty dollars maximum! There was no mandatory minimum spend!"},
            {"sender": "them", "text": "Gifting clearance inventory violates the spirit of generous holiday team synergy and goodwill."},
            {"sender": "me", "text": "Brenda gifted me a promotional branded mousepad from an insurance conference she attended in 2021!"},
            {"sender": "them", "text": "Executive promotional items carry corporate brand equity. A ninety-nine cent cat mug does not."},
            {"sender": "me", "text": "I took the mug back and gave Brenda an empty cardboard box. Merry Christmas Gary :)"}
        ]
    }
]

def main():
    schedule_data = []
    for s in BATCH7:
        sid = s["id"]
        json_path = STORIES_DIR / f"{sid}.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(s, f, indent=2)
            
        schedule_data.append({
            "id": s["id"],
            "title": s["title"],
            "file_path": f"/home/jeremy/PhoneShare/text_song_test/{sid}.mp4",
            "audio_file": f"/home/jeremy/PhoneShare/text_song_test/{sid}_audio.mp3",
            "day": s["day"],
            "hour": s["hour"],
            "min": s["min"],
            "tiktok_caption": f"When {s['title'].lower()}... 💀 Drop a follow for daily drama 💀 #poppunk #texts #relatable #viral #fourlights"
        })
        
    sched_path = STORIES_DIR / "songs_batch7_schedule.json"
    with open(sched_path, "w", encoding="utf-8") as f:
        json.dump(schedule_data, f, indent=2)
        
    print(f"✅ Successfully wrote 14 Batch 7 story JSONs and {sched_path}")

if __name__ == "__main__":
    main()
