#!/usr/bin/env python3
"""
Generates the 14 story JSON definitions and PROMPTS_BATCH5.md for FourLights Pop-Punk Songs (Stories 49-62).
"""

import json
from pathlib import Path

STORIES_DIR = Path("/home/jeremy/Documents/antigravity/keen-rutherford/stories/text_songs")
PHONESHARE_DIR = Path("/home/jeremy/PhoneShare/text_song_test")
STORIES_DIR.mkdir(parents=True, exist_ok=True)
PHONESHARE_DIR.mkdir(parents=True, exist_ok=True)

BATCH5_STORIES = [
    {
        "num": 49,
        "id": "story_49",
        "slug": "story_49_the_secret_350_dog_walker_key_surcharge",
        "title": "The Secret $350 Dog Walker Key Surcharge",
        "hook": "Texts from the dog walker who invoiced $350 for 'high security key handling liability'",
        "contact_name": " Amber (Rover Walker)",
        "audio_slug": "dog_walker_key_surcharge_01",
        "style_prompt": "upbeat female-fronted 2000s pop-punk, punchy drum beats, energetic clean guitars, sarcastic delivery, 142 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Hey sent the invoice for walking Buster this week! Total is $430 please pay today!"),
            ("me", "Amber Buster gets two 30-minute walks a day! Normal rate is eighty dollars a week!"),
            ("them", "You have a Medeco high-security deadbolt. Carrying that brass key incurs a $350 liability fee."),
            ("me", "A liability fee for carrying a house key on a keychain?! That makes zero sense!"),
            ("them", "If I drop that key down a storm drain your re-keying costs $500. Professional walkers charge insurance."),
            ("me", "I checked our Ring doorbell camera. You used the garage keypad code every single day!"),
            ("them", "The key was in my backpack pocket the entire time. Physical possession equals exposure risk."),
            ("me", "Key canceled, Rover account reported, enjoy your zero dollar payout Amber :)")
        ]
    },
    {
        "num": 50,
        "id": "story_50",
        "slug": "story_50_the_roommates_hydroflask_dishwasher_crime",
        "title": "The Roommate's Hydroflask Dishwasher Crime",
        "hook": "Texts from the roommate who melted my $60 limited edition Hydroflask in the dishwasher",
        "contact_name": " Connor (Roommate)",
        "audio_slug": "roommate_hydroflask_01",
        "style_prompt": "energetic 2000s skate-punk, fast driving distorted guitars, male vocals, punchy drums, 148 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Yo did a dishwasher cycle this morning! Emptied the sink for you bro!"),
            ("me", "Connor why is my limited edition gradient Hydroflask sitting on the bottom heating element?!"),
            ("them", "It was dirty on the counter man. Everything goes in the dishwasher to keep the kitchen clean."),
            ("me", "The powder coat is completely scorched and the bottom silicone boot is melted to the rack!"),
            ("them", "It's just a water bottle dude, you can buy another one at Target for ten bucks."),
            ("me", "It was a sold-out National Park collab that cost sixty dollars! Send the Venmo now!"),
            ("them", "You shouldn't buy fragile luxury cups if you live with roommates. Not paying."),
            ("me", "Cool! Next laundry cycle your vintage thrifted wool sweaters go straight in the heavy dryer on high heat :)")
        ]
    },
    {
        "num": 51,
        "id": "story_51",
        "slug": "story_51_the_hoa_6_am_weed_whacker_retaliation",
        "title": "The HOA 6 AM Weed Whacker Retaliation",
        "hook": "Texts from the HOA president revving a commercial weed whacker outside my window at dawn",
        "contact_name": " Brenda (HOA President)",
        "audio_slug": "hoa_weed_whacker_01",
        "style_prompt": "sarcastic comedic 2000s pop-punk, punchy rhythmic bass, snappy drums, energetic male vocals, 140 BPM, immediate vocals no intro",
        "messages": [
            ("them", "David, architectural committee notice: Your sidewalk dandelion cluster was eliminated."),
            ("me", "Brenda it is 6:05 AM on Monday morning! Why were you revving a two-stroke weed whacker at my window?!"),
            ("them", "Section 12 permits immediate emergency weed remediation if homeowners fail to maintain pristine borders."),
            ("me", "There were three tiny yellow dandelions growing between the concrete slabs! You woke up the entire block!"),
            ("them", "Dandelion seeds airborne spread to my golf-grade Bermuda lawn. That is biological sabotage."),
            ("me", "Town noise ordinances strictly prohibit power landscaping equipment before 8:00 AM on weekdays."),
            ("them", "The HOA board holds sovereign regulatory authority over municipal noise suggestions."),
            ("me", "Police cruiser just pulled up your driveway Brenda. Enjoy explaining sovereign authority to Officer Miller :)")
        ]
    },
    {
        "num": 52,
        "id": "story_52",
        "slug": "story_52_the_fantasy_football_commissioner_trophy_heist",
        "title": "The Fantasy Football Commissioner Trophy Heist",
        "hook": "Texts from the fantasy commissioner who changed the scoring rules mid-season to put himself in first place",
        "contact_name": " Dave (League Commish)",
        "audio_slug": "fantasy_trophy_heist_01",
        "style_prompt": "fast aggressive pop-punk, distorted power chords, driving bass, anthemic group vocals, 150 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Hey boys updated the league settings today to balance out quarterback rushing metrics!"),
            ("me", "Dave you gave quarterbacks two points per rushing yard instead of 0.1 points!"),
            ("them", "Josh Allen runs a lot man, quarterbacks take the hits, it rewards dynamic modern playmakers!"),
            ("me", "You literally own Josh Allen and jumped from tenth place to first place with 340 points!"),
            ("them", "As commissioner I have unilateral executive discretion to improve competitive integrity."),
            ("me", "Twelve of us paid a hundred dollar buy-in! You cannot change scoring rules in week 10!"),
            ("them", "League vote isn't required for statistical calibrations. Accept the standings or forfeit."),
            ("me", "All eleven managers just demanded a chargeback on LeagueSafe Dave. Enjoy your solo championship :)")
        ]
    },
    {
        "num": 53,
        "id": "story_53",
        "slug": "story_53_the_45_splitwise_ice_cream_cone_tax",
        "title": "The $45 Splitwise Ice Cream Cone Tax",
        "hook": "Texts from the friend who charged $45 on Splitwise for 'artisan ice cream curation fees'",
        "contact_name": " Chloe (Splitwise Fiend)",
        "audio_slug": "splitwise_ice_cream_01",
        "style_prompt": "bratty 2000s female-fronted pop-punk, fast energetic guitars, sassy vocals, 144 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Added the ice cream run to Splitwise! Your portion came out to $46.50!"),
            ("me", "Chloe I got one single scoop of mint chocolate chip in a sugar cone! The board said $5.50!"),
            ("them", "I drove my Audi three miles, found metered street parking, and waited twenty minutes in line."),
            ("me", "You billed me forty dollars in labor and mileage for an ice cream cone?!"),
            ("them", "My personal hourly billing rate as a junior consultant is $120. I discounted it for friends!"),
            ("me", "I walked into the shop on my own two feet and paid with my own Apple Pay at the register!"),
            ("them", "I curated the spot Chloe. You wouldn't have known about organic lavender mint without my aesthetic guidance."),
            ("me", "Splitwise expense deleted. Next time I'll guide my aesthetic straight to the grocery store freezer :)")
        ]
    },
    {
        "num": 54,
        "id": "story_54",
        "slug": "story_54_the_marketplace_5th_floor_walkup_demands",
        "title": "The Marketplace 5th Floor Walkup Demands",
        "hook": "Texts from the Facebook Marketplace buyer who demanded I carry a free dresser up 5 flights of stairs",
        "contact_name": " Buyer (Facebook Marketplace)",
        "audio_slug": "marketplace_walkup_01",
        "style_prompt": "snarky fast skate-punk, aggressive rhythmic guitars, punchy drums, male vocals, 146 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Hey I'm at the address you gave. Where is the free solid oak dresser?"),
            ("me", "It's on my front porch like the listing said! Free curb pickup!"),
            ("them", "I don't have a truck. Put it in your trunk and drive it to my apartment on 4th Street."),
            ("me", "It was listed as pick-up only! I'm not a free moving company!"),
            ("them", "I already promised my daughter the dresser. If you don't bring it you're ruining her room."),
            ("me", "Rent a van from Home Depot for twenty bucks!"),
            ("them", "I live on the 5th floor with no elevator. You also need to carry it up the spiral stairs for me."),
            ("me", "Neighbor just loaded it into his pickup truck ten seconds ago. Have a wonderful day :)")
        ]
    },
    {
        "num": 55,
        "id": "story_55",
        "slug": "story_55_the_in_laws_80_thanksgiving_plate_fee",
        "title": "The In-Laws' $80 Thanksgiving Plate Fee",
        "hook": "Texts from the mother-in-law sending an invoice for Thanksgiving dinner before we even arrive",
        "contact_name": " Brenda (Mother-in-Law)",
        "audio_slug": "thanksgiving_plate_fee_01",
        "style_prompt": "explosive 2000s girl-rock / pop-punk, fast crashing cymbals, distorted guitars, sassy powerful vocals, 142 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Sending the Zelle link for Thanksgiving dinner! $85 per adult, children under twelve are $40!"),
            ("me", "Brenda... you are charging your own children and grandchildren for Thanksgiving dinner?!"),
            ("them", "Organic heirloom turkey was $140, plus artisanal sourdough stuffing and gas for heating the oven."),
            ("me", "We are literally bringing two homemade pies, three bottles of pinot noir, and fresh cranberry relish!"),
            ("them", "Side dishes don't offset the structural overhead of hosting twenty people in my dining room."),
            ("me", "We drove six hours through holiday traffic to spend quality time with family!"),
            ("them", "Family pays their fair share. Please send the $250 total before dinner is carved at five."),
            ("me", "Just turned the car around at exit 42. Booking a luxury steakhouse in town, enjoy your turkey balance :)")
        ]
    },
    {
        "num": 56,
        "id": "story_56",
        "slug": "story_56_the_coworkers_78_degree_space_heater_war",
        "title": "The Coworker's 78-Degree Space Heater War",
        "hook": "Texts from the cube neighbor running two industrial space heaters and turning the office into a sauna",
        "contact_name": " Gary (Cube Neighbor)",
        "audio_slug": "space_heater_war_01",
        "style_prompt": "bouncy comedic 2000s pop-punk, fast driving beat, punchy guitars, snarky male vocals, 145 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Hey man did you unplug the heavy black extension cord under my cube desk?"),
            ("me", "Gary you have two 1,500-watt ceramic space heaters blasting directly into our shared pod!"),
            ("them", "I have poor circulation in my extremities! My knuckles get stiff when it's under seventy-four degrees!"),
            ("me", "The thermometer at my monitor reads 84 degrees! I am sweating through my dress shirt!"),
            ("them", "Take off your cardigan then! Personal thermal comfort is protected under wellness guidelines!"),
            ("me", "I am down to a short-sleeve undershirt and drinking ice water from a thermal pitcher!"),
            ("them", "Plug them back in or I'm reporting workstation sabotage to facilities management."),
            ("me", "Facilities director is already walking over with an infrared heat scanner Gary. Unplug them yourself :)")
        ]
    },
    {
        "num": 57,
        "id": "story_57",
        "slug": "story_57_the_babysitters_25_doordash_delivery_audit",
        "title": "The Babysitter's $25 DoorDash Delivery Audit",
        "hook": "Texts from the parents who docked babysitting pay because I ordered my own Chipotle for dinner",
        "contact_name": " Mrs. Sterling (Parent)",
        "audio_slug": "babysitter_doordash_01",
        "style_prompt": "upbeat female-fronted 2000s pop-punk, punchy drum beats, energetic clean guitars, sarcastic delivery, 142 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Venmo sent for Saturday night babysitting! $75 after delivery fee adjustments."),
            ("me", "Mrs. Sterling we agreed on twenty dollars an hour for five hours! That was supposed to be $100!"),
            ("them", "Ring camera caught a DoorDash driver dropping off a burrito bowl on our front porch at 7 PM."),
            ("me", "I paid for that Chipotle with my own debit card on my own phone! You left zero dinner for me!"),
            ("them", "Ordering hot food deliveries creates porch foot traffic and exposes our home to courier liability."),
            ("me", "I walked outside, picked up the bag in three seconds, and the kids were eating macaroni at the table!"),
            ("them", "Our household rule forbids non-resident deliveries after sunset. The $25 covers gate security impact."),
            ("me", "Enjoy finding a new sitter for your anniversary weekend next Saturday. You're blocked :)")
        ]
    },
    {
        "num": 58,
        "id": "story_58",
        "slug": "story_58_the_airbnb_host_pool_floaties_confiscation",
        "title": "The Airbnb Host Pool Floaties Confiscation",
        "hook": "Texts from the Airbnb host who charged $150 for an 'unauthorized inflatable flamingo'",
        "contact_name": " Derek (Airbnb Host)",
        "audio_slug": "airbnb_pool_floaties_01",
        "style_prompt": "energetic 2000s skate-punk, fast driving distorted guitars, male vocals, punchy drums, 148 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Notice of property damage assessment: $150 billed through the Airbnb resolution center."),
            ("me", "Derek what damage? We cleaned the kitchen, stripped all beds, and ran the dishwasher!"),
            ("them", "My backyard security camera recorded an unauthorized pink inflatable flamingo floating in the heated pool."),
            ("me", "A blow-up flamingo pool toy we bought at Walgreens for twelve dollars?!"),
            ("them", "Inflatables disrupt the pool skimmer weir door and deposit microplastic particles into the pump filtration grid."),
            ("me", "It was floating in the shallow end for two hours while my kids splashed! We packed it in our trunk!"),
            ("them", "Pool equipment remediation requires an emergency chlorine backwash. Pay or get banned."),
            ("me", "I took photos of your filthy pool filter before we even checked in Derek. Support already refunded my entire cleaning fee :)")
        ]
    },
    {
        "num": 59,
        "id": "story_59",
        "slug": "story_59_the_gym_bros_50_minute_bench_press_towel_shield",
        "title": "The Gym Bro's 50-Minute Bench Press Towel Shield",
        "hook": "Texts from the gym bro who threw his towel on the bench press and texted for 45 minutes",
        "contact_name": " Chad (Gym Squatter)",
        "audio_slug": "gym_bench_towel_01",
        "style_prompt": "fast aggressive pop-punk, distorted power chords, driving bass, anthemic group vocals, 150 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Bro did you just move my shaker cup and red towel off the flat barbell bench?!"),
            ("me", "Yeah man you walked away 35 minutes ago to talk to the front desk girl and scroll TikTok!"),
            ("them", "I was resting between heavy working sets! Towel on the bench means the station is occupied!"),
            ("me", "There are four people waiting in line to bench press during 6 PM peak rush hour!"),
            ("them", "My muscle hypertrophy protocol requires eight-minute rest intervals for maximum central nervous recovery!"),
            ("me", "Your central nervous system has been watching Instagram reels by the water fountain!"),
            ("them", "Put my towel back or we're settling this in the parking lot bro."),
            ("me", "The gym manager just revoked your key fob at the front desk for aggressive conduct Chad. Bye :)")
        ]
    },
    {
        "num": 60,
        "id": "story_60",
        "slug": "story_60_the_landlords_400_refrigerator_bulb_deduct",
        "title": "The Landlord's $400 Refrigerator Bulb Deduct",
        "hook": "Texts from the landlord who docked $400 from my deposit to change a lightbulb inside the fridge",
        "contact_name": " Arthur (Landlord)",
        "audio_slug": "landlord_fridge_bulb_01",
        "style_prompt": "sarcastic comedic 2000s pop-punk, punchy rhythmic bass, snappy drums, energetic male vocals, 140 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Deposit return itemization sent. Balance returned is $1,100 after maintenance deductions."),
            ("me", "Arthur our deposit was $1,500! What did you deduct four hundred dollars for?!"),
            ("them", "The interior appliance illumination bulb in the Whirlpool refrigerator was burnt out upon move-out inspection."),
            ("me", "A refrigerator lightbulb costs $4.99 at Ace Hardware! Why on earth did that cost $400?!"),
            ("them", "Specialized appliance electrician service call ($250), plus after-hours trip fee ($100), plus certified Whirlpool OEM appliance bulb ($50)."),
            ("me", "You hired a licensed electrician to screw in a lightbulb with his bare hand?!"),
            ("them", "Tenant contracts mandate professional certified repairs for all electrical fixtures."),
            ("me", "I saved our move-in inspection video Arthur. The fridge light was already burnt out when we moved in two years ago. Small claims paperwork filed :)")
        ]
    },
    {
        "num": 61,
        "id": "story_61",
        "slug": "story_61_the_carpool_gas_money_6_month_backcharge",
        "title": "The Carpool Gas Money 6-Month Backcharge",
        "hook": "Texts from the coworker I drove to work for six months who sent ME a bill for tire wear",
        "contact_name": " Marcus (Carpool Freeloader)",
        "audio_slug": "carpool_backcharge_01",
        "style_prompt": "upbeat female-fronted 2000s pop-punk, punchy drum beats, energetic clean guitars, sarcastic delivery, 142 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Hey sent you an invoice for our shared commuting partnership over the last two quarters."),
            ("me", "Marcus... I picked you up at your front door every morning at 7:30 AM in MY car for six months!"),
            ("them", "Your Honda Civic has stiff suspension. Commuting forty miles a day in the passenger seat caused me chronic back strain."),
            ("me", "You never paid a single cent for gas, bridge tolls, or car washes! Not one dollar!"),
            ("them", "I provided morning conversation and navigation alerts. The invoice covers three ergonomic chiropractic visits ($360)."),
            ("me", "You slept with your mouth open with noise-canceling headphones the entire highway drive!"),
            ("them", "Pay by Friday or I'm bringing this to the HR department's alternative dispute resolution committee."),
            ("me", "Take the city bus on Monday morning Marcus. Route 42 leaves the transit center at 6:15 AM sharp :)")
        ]
    },
    {
        "num": 62,
        "id": "story_62",
        "slug": "story_62_the_wedding_guest_3_uninvited_cousins_text",
        "title": "The Wedding Guest 'I Brought 3 Uninvited Cousins' Text",
        "hook": "Texts from the wedding guest who brought three uninvited relatives and expected prime filet mignon",
        "contact_name": " Justin (College Acquaintance)",
        "audio_slug": "wedding_uninvited_cousins_01",
        "style_prompt": "dramatic 2000s female-fronted pop-punk, high-energy bouncy guitars, sassy bratty delivery, anthemic chorus, 138 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Hey bro we just got to the venue! Table 4 only has one seat with my name on it?"),
            ("me", "Justin your invitation was for one person! Who is 'we'?!"),
            ("them", "My cousins Kyle and Brett were in town for the weekend, plus my new girl Brittany! We're rolling four deep!"),
            ("me", "Plated dinner is $175 a head and catering finalized headcounts three weeks ago! There are zero extra seats!"),
            ("them", "Just tell the waitstaff to pull three chairs from the bar and fire three more filet mignons. It's a celebration!"),
            ("me", "I am not paying six hundred dollars for three strangers to eat steak at my wedding reception!"),
            ("them", "Bro don't be embarrassing in front of my date. You have an open bar, just make it happen."),
            ("me", "Venue security is escorting all four of you to the valet right now Justin. Enjoy Taco Bell on the highway :)")
        ]
    }
]

def generate():
    prompts_md_path = PHONESHARE_DIR / "PROMPTS_BATCH5.md"
    prompts_md = ["# BATCH 5 POP-PUNK TEXT SONG PROMPTS (STORIES 49-62)\n"]
    
    for item in BATCH5_STORIES:
        num = item["num"]
        slug = item["slug"]
        title = item["title"]
        hook = item["hook"]
        contact = item["contact_name"]
        audio_slug = item["audio_slug"]
        style = item["style_prompt"]
        messages = item["messages"]
        
        target_mp3 = f"{audio_slug}.mp3"
        output_mp4 = f"{slug.replace(f'story_{num}_', '')}.mp4"
        
        # Build story json
        story_json_data = {
            "id": f"story_{num}",
            "title": title,
            "cover_title": title.upper(),
            "hook": hook,
            "contact_name": contact,
            "audio_file": str(PHONESHARE_DIR / target_mp3),
            "output_file": str(PHONESHARE_DIR / output_mp4),
            "style_prompt": style,
            "messages": [
                {
                    "sender": sender,
                    "text": text,
                    "anchors": [w.lower().strip("!?,.") for w in text.split()[:5]]
                }
                for sender, text in messages
            ]
        }
        
        json_file_path = STORIES_DIR / f"{slug}.json"
        with open(json_file_path, "w", encoding="utf-8") as f:
            json.dump(story_json_data, f, indent=2)
        print(f"✅ Generated {json_file_path.name}")
        
        # Build prompt md
        lyrics_lines = []
        for sender, text in messages:
            tag = "[THEM]" if sender == "them" else "[ME]"
            lyrics_lines.append(f"{tag}: {text}")
        lyrics_str = "\n".join(lyrics_lines)
        
        prompts_md.append(f"## STORY_{num}: {title}\n")
        prompts_md.append(f"- **Target File:** `{target_mp3}`")
        prompts_md.append(f"- **Destination:** `{PHONESHARE_DIR / target_mp3}`")
        prompts_md.append(f"- **Output Video:** `{PHONESHARE_DIR / output_mp4}`\n")
        prompts_md.append(f"- **Style Prompt:**\n```text\n{style}\n```\n")
        prompts_md.append(f"- **Lyrics:**\n```text\n{lyrics_str}\n```\n")
        prompts_md.append("---\n")
        
    with open(prompts_md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(prompts_md))
    print(f"🎉 Generated {prompts_md_path}")

if __name__ == "__main__":
    generate()
