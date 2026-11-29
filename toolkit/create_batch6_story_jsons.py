#!/usr/bin/env python3
"""
Generates the 14 story JSON definitions and PROMPTS_BATCH6.md for FourLights Pop-Punk Songs (Stories 63-76).
Covers Nov 22 to Nov 28, 2026.
"""

import json
from pathlib import Path

STORIES_DIR = Path("/home/jeremy/Documents/antigravity/keen-rutherford/stories/text_songs")
PHONESHARE_DIR = Path("/home/jeremy/PhoneShare/text_song_test")
STORIES_DIR.mkdir(parents=True, exist_ok=True)
PHONESHARE_DIR.mkdir(parents=True, exist_ok=True)

BATCH6_STORIES = [
    {
        "num": 63,
        "id": "story_63",
        "slug": "story_63_the_neighbors_3_am_leaf_blower_revenge",
        "title": "The Neighbor's 3 AM Leaf Blower Revenge",
        "hook": "Texts from the neighbor who fired up a commercial leaf blower at 3 AM because I parked near his curb",
        "contact_name": " Gary (Next Door)",
        "audio_slug": "leaf_blower_revenge_01",
        "style_prompt": "fast 2000s skate-punk, aggressive driving guitars, male vocals, punchy drums, 150 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Hope you're enjoying the sweet sound of two-stroke gas power outside your bedroom window!"),
            ("me", "Gary it is literally 3:15 in the morning! Why are you blowing dry leaves in pitch black darkness?!"),
            ("them", "Your Honda Civic was parked four inches in front of my mailbox. Mail carriers need unobstructed curb approach."),
            ("me", "The postal service does not deliver mail at three in the morning Gary! Turn that leaf blower off!"),
            ("them", "Municipal quiet hours end when yard maintenance begins. I have sixty pounds of damp oak leaves to mulch."),
            ("me", "You are blowing the exact same pile back and forth across my asphalt driveway!"),
            ("them", "Wind currents are unpredictable. Move your car to the public street or this leaf blower stays on full throttle."),
            ("me", "Police dispatch just arrived at your curb Gary. Have fun explaining your 3 AM lawn landscaping to the patrol officer :)")
        ]
    },
    {
        "num": 64,
        "id": "story_64",
        "slug": "story_64_the_120_wedding_cash_bar_venmo_audit",
        "title": "The $120 Wedding Cash Bar Venmo Audit",
        "hook": "Texts from the bride who invoiced wedding guests $120 on Venmo for 'artisanal drink ice cubes'",
        "contact_name": " Brittany (Bride)",
        "audio_slug": "wedding_cash_bar_audit_01",
        "style_prompt": "upbeat female-fronted 2000s pop-punk, punchy drum beats, energetic clean guitars, sarcastic delivery, 142 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Hey sent you a Venmo request for $120! Please settle before Sunday so our honeymoon budget balances!"),
            ("me", "Brittany your wedding invitation literally said 'Open Bar Hosted by the Bride and Groom'?!"),
            ("them", "Open bar meant standard lukewarm tap water and ginger ale. You had three gin and tonics with clear craft ice."),
            ("me", "Forty dollars a drink for basic well gin in a plastic cup at a suburban banquet hall?!"),
            ("them", "The venue charged thirty dollars per bucket for crystal directional-freeze spheres. Guests who consumed craft ice must cover expenses."),
            ("me", "I gave you and Tyler a three-hundred-dollar Le Creuset Dutch oven off your gift registry!"),
            ("them", "Registry gifts are blessings of love. Bar beverage invoices are contractual catering pass-through fees."),
            ("me", "Venmo request declined. Sending Tyler the Amazon gift receipt so he knows his wife bills wedding guests for frozen tap water :)")
        ]
    },
    {
        "num": 65,
        "id": "story_65",
        "slug": "story_65_the_coworkers_microwaved_salmon_retaliation",
        "title": "The Coworker's Microwaved Salmon Retaliation",
        "hook": "Texts from the cubicle coworker who microwaved leftover Atlantic salmon for six minutes at 9 AM",
        "contact_name": " Derek (Sales Desk)",
        "audio_slug": "microwaved_salmon_crime_01",
        "style_prompt": "energetic 2000s pop-punk, crunchy rhythm guitars, punchy dynamic bass, snarky male vocals, 145 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Someone ripped the breakroom microwave plug out of the drywall. Did you sabotage my breakfast?"),
            ("me", "Derek the entire fourth floor smells like a decaying fishing trawler baked in low-tide sun!"),
            ("them", "Wild Alaskan sockeye salmon has essential omega-3 fatty acids for sales calls. I need brain fuel."),
            ("me", "You put it on power level ten for six full minutes with no paper towel cover! It exploded on the roof of the unit!"),
            ("them", "Fish skin requires sustained radiant heat to achieve optimal crispy texture in a microwave."),
            ("me", "The vice president canceled a fifteen-million-dollar investor meeting because the conference room smells like hot brine!"),
            ("them", "Dietary shaming violates workplace wellness standards. I am reporting this breakroom hostility to HR."),
            ("me", "HR already checked the security camera. Enjoy cleaning burnt fish grease with Lysol wipes for the rest of the day Derek :)")
        ]
    },
    {
        "num": 66,
        "id": "story_66",
        "slug": "story_66_the_airbnb_hosts_500_dirty_spoon_fine",
        "title": "The Airbnb Host's $500 'Dirty Spoon' Cleaning Fine",
        "hook": "Texts from the vacation rental host who kept our $500 deposit because of a teaspoon in the drying rack",
        "contact_name": " Kimberly (Superhost)",
        "audio_slug": "airbnb_dirty_spoon_fine_01",
        "style_prompt": "upbeat female-fronted 2000s pop-punk, driving distorted guitars, sarcastic delivery, 144 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Checkout audit complete. I deducted your entire $500 security deposit for gross sanitation neglect."),
            ("me", "Kimberly we stripped the linens, bleached the countertops, and took our trash to the municipal dump!"),
            ("them", "My cleaning technician found a stainless steel teaspoon resting horizontally on the chrome dish drying mat."),
            ("me", "It was washed with boiling soapy water and placed there to air dry before our nine AM flight!"),
            ("them", "Rule eighteen of the guest welcome binder clearly states 'All cutlery must be towel-dried and placed in drawers'."),
            ("me", "You charged us a $350 mandatory professional departure cleaning fee on our credit card!"),
            ("them", "The cleaning fee covers ambient dust removal. Violating utensil storage protocols requires specialized sanitization."),
            ("me", "I took timestamped walkthrough 4K video of every single cabinet. Airbnb Trust and Safety already refunded our deposit Kimberly :)")
        ]
    },
    {
        "num": 67,
        "id": "story_67",
        "slug": "story_67_the_gym_bros_6_machine_circuit_lockout",
        "title": "The Gym Bro's 6-Machine Circuit Lockout",
        "hook": "Texts from the gym influencer who claimed six weight machines at 5 PM using sweat towels and water bottles",
        "contact_name": " Chad (Gym Influencer)",
        "audio_slug": "gym_circuit_lockout_01",
        "style_prompt": "heavy driving 2000s skate-punk, aggressive bassline, energetic drums, male vocals, 152 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Yo did you just move my shaker cup off the seated cable row machine?!"),
            ("me", "You have six different machines claimed across the weight room during peak five PM rush hour!"),
            ("them", "I'm running a high-intensity non-stop hypertrophy super-set circuit for my TikTok fitness channel bro."),
            ("me", "There are twenty people waiting in line to do back exercises while you film thirty-second mirror selfies!"),
            ("them", "If my heart rate drops below one-forty between sets my entire metabolic conditioning window collapses."),
            ("me", "You were sitting on the hamstring curl bench talking on speakerphone for twenty-two minutes!"),
            ("them", "I was negotiating a brand sponsorship deal with an energy drink company. Do not touch my equipment."),
            ("me", "Gym front desk staff just revoked your tripod filming pass and confiscated your six sweat towels Chad :)")
        ]
    },
    {
        "num": 68,
        "id": "story_68",
        "slug": "story_68_the_marketplace_50_mile_free_delivery_buyer",
        "title": "The Marketplace 'Deliver 50 Miles for Free' Buyer",
        "hook": "Texts from the Facebook Marketplace buyer who demanded I drive 50 miles to deliver a $15 toaster oven",
        "contact_name": " Brenda (Marketplace)",
        "audio_slug": "marketplace_free_delivery_01",
        "style_prompt": "upbeat female-fronted 2000s pop-punk, punchy drum beats, energetic clean guitars, sarcastic delivery, 142 BPM, immediate vocals no intro",
        "messages": [
            ("them", "I'll take the stainless steel toaster oven for ten dollars. Bring it to my house in Kenosha tonight."),
            ("me", "The listing says fifteen dollars firm and local pickup only in downtown Chicago. Kenosha is fifty miles away!"),
            ("them", "I don't drive on interstate highways after dark. A good seller accommodates disabled buyers by offering door delivery."),
            ("me", "Gasoline and highway tolls alone would cost me thirty dollars to bring you a ten-dollar used toaster oven!"),
            ("them", "You can combine it with your personal weekend shopping errands. I will be home between eight and eight-fifteen PM."),
            ("me", "I am not spending two hours in heavy rush hour traffic to lose twenty dollars selling household appliances!"),
            ("them", "I already told my granddaughter we were making personal pizzas tonight! You are breaking a child's heart!"),
            ("me", "Tell your granddaughter that pizzas bake in regular ovens, and find a seller who doubles as a free Uber driver Brenda :)")
        ]
    },
    {
        "num": 69,
        "id": "story_69",
        "slug": "story_69_the_thanksgiving_turkey_bathtub_invasion",
        "title": "The Thanksgiving Turkey Bathtub Invasion",
        "hook": "Texts from the mother-in-law who thawed a 24-pound frozen Butterball turkey in our master bathroom jacuzzi tub",
        "contact_name": " Donna (Mother-in-Law)",
        "audio_slug": "turkey_bathtub_thaw_01",
        "style_prompt": "energetic 2000s pop-punk, driving rhythms, male vocals, punchy drums, sarcastic tone, 146 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Turned on the jets in your master bathroom whirlpool tub! The birds are floating nicely!"),
            ("me", "Donna why is a twenty-four-pound frozen raw poultry carcass bobbing in our master jacuzzi tub?!"),
            ("them", "Your kitchen double sink was filled with dirty mixing bowls. Hydrotherapy jets accelerate ice crystallization melting!"),
            ("me", "You put raw unbagged poultry in our heated soaking tub where we bathe our newborn daughter?!"),
            ("them", "I sprinkled two cups of kosher sea salt and fresh rosemary in the water. It acts as an automated brining cycle."),
            ("me", "Salmonella bacteria is currently circulating through thirty-six internal plumbing suction pipes!"),
            ("them", "You young people are hysterical about microscopic germs. Our family has thawed holiday meat in bathtubs for decades."),
            ("me", "That bird is going straight into the outdoor garbage bin and we are ordering Chinese takeout for Thanksgiving Donna :)")
        ]
    },
    {
        "num": 70,
        "id": "story_70",
        "slug": "story_70_the_landlords_750_wall_scuff_moveout_fine",
        "title": "The Landlord's $750 'Wall Scuff' Move-Out Extortion",
        "hook": "Texts from the landlord who withheld $750 from my security deposit for two pencil-sized hallway marks",
        "contact_name": " Richard (Landlord)",
        "audio_slug": "landlord_wall_scuff_extortion_01",
        "style_prompt": "punchy 2000s skate-punk, aggressive bass, male vocals, loud drums, 150 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Sent your security deposit breakdown. Retained $750 for specialized drywall architectural remediation."),
            ("me", "Richard I spent forty hours deep cleaning that entire unit! What architectural remediation?!"),
            ("them", "There are two pencil-eraser sized friction scuffs on the hallway wall near the linen closet door."),
            ("me", "That is textbook normal wear and tear after living in an apartment for four consecutive years!"),
            ("them", "Our luxury residential leasing standards require completely repainting the entire two-bedroom apartment floor to ceiling."),
            ("me", "A Magic Eraser sponge and ten seconds of warm water would make those two tiny marks vanish instantly!"),
            ("them", "Magic Erasers degrade chemical paint gloss sheen. State law permits deduction for restoring pristine move-in condition."),
            ("me", "State tenant statutes mandate triple damages for bad-faith deposit deductions. Small claims court paperwork filed Richard :)")
        ]
    },
    {
        "num": 71,
        "id": "story_71",
        "slug": "story_71_the_carpooler_smoothie_theft_confrontation",
        "title": "The Carpooler Smoothie Theft Confrontation",
        "hook": "Texts from the coworker who drank my $14 organic green smoothie out of my car's center cup holder",
        "contact_name": " Marcus (Carpool)",
        "audio_slug": "carpool_smoothie_theft_01",
        "style_prompt": "upbeat 2000s pop-punk, energetic clean guitars, snarky male vocals, punchy drums, 144 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Thanks for the morning detox smoothie bro! That spirulina pineapple ginger blend hit the spot!"),
            ("me", "Marcus did you literally drink the thirty-ounce insulated tumbler sitting in my driver center console?!"),
            ("them", "You left it in the cup holder right next to the passenger seat. I thought it was a complimentary carpool refreshment."),
            ("me", "Complimentary refreshment?! Who leaves a fourteen-dollar organic smoothie with a personal straw for someone else?!"),
            ("them", "If you offer morning ride-share hospitality you should expect passengers to enjoy available refreshments."),
            ("me", "You haven't chipped in a single penny for gas or tolls in three months Marcus! Send fifteen dollars on Cash App!"),
            ("them", "Charging a close work colleague for shared blended fruit juice shows serious corporate boundary issues."),
            ("me", "Enjoy finding your own sixty-minute bus route in sub-zero snow tomorrow morning Marcus :)")
        ]
    },
    {
        "num": 72,
        "id": "story_72",
        "slug": "story_72_the_hoa_presidents_ruler_measured_lawn_laser",
        "title": "The HOA President's Ruler-Measured Lawn Laser",
        "hook": "Texts from the HOA president who used a digital laser level to fine me for grass blades 0.2 inches over the limit",
        "contact_name": " Brenda (HOA Pres)",
        "audio_slug": "hoa_ruler_laser_fine_01",
        "style_prompt": "upbeat female-fronted 2000s pop-punk, punchy drum beats, energetic clean guitars, sarcastic delivery, 142 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Formal notice: you have been assessed a $150 penalty for excessive turf blade height on your front lawn."),
            ("me", "Brenda our professional landscaper mowed and edged our entire lawn yesterday afternoon at four PM!"),
            ("them", "I conducted a digital ultrasonic laser survey at seven AM. Fourteen blades near your sprinkler head measured 3.2 inches."),
            ("me", "Our neighborhood covenants state three inches maximum! You are fining me over two-tenths of an inch of Kentucky bluegrass?!"),
            ("them", "Rules are objective mathematical standards. Letting turf exceed height limits depresses collective subdivision property values."),
            ("me", "You were crawling on your hands and knees in my front garden bed with an industrial metal ruler at seven in the morning?!"),
            ("them", "Enforcing aesthetic standards requires rigorous dedication. Re-mow by noon or the fine doubles to $300."),
            ("me", "My security camera caught you trampling our newly planted hydrangeas. Sending the video to the HOA board today Brenda :)")
        ]
    },
    {
        "num": 73,
        "id": "story_73",
        "slug": "story_73_the_black_friday_line_placeholder_scam",
        "title": "The Black Friday Line Place-Holder Scam",
        "hook": "Texts from the friend who asked me to hold his spot in a 14-hour line then showed up with eight relatives",
        "contact_name": " Jason (Line Scout)",
        "audio_slug": "black_friday_line_scam_01",
        "style_prompt": "driving 2000s skate-punk, heavy dynamic drums, male vocals, loud guitars, 150 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Hey pulling into the Best Buy parking lot now! We're ready to slide into the front row with you!"),
            ("me", "Jason I have been freezing on this concrete sidewalk since four PM yesterday so you could get your TV!"),
            ("them", "Yeah you're a lifesaver bro! I brought my brother, my three cousins, and my in-laws so we can grab doorbusters!"),
            ("me", "You brought eight grown adults to cut ahead of three hundred people who camped out in thirty-degree frost?!"),
            ("them", "You held the spot for our whole party man. Group line etiquette allows core members to hold communal space."),
            ("me", "The people behind me have been drinking lukewarm thermos coffee for twelve hours. They will literally riot!"),
            ("them", "Just tell store security we stepped away to get hot egg sandwiches and bathroom breaks."),
            ("me", "I already told the general manager and local police officer. Go straight to the back of the six-block line Jason :)")
        ]
    },
    {
        "num": 74,
        "id": "story_74",
        "slug": "story_74_the_roommates_cast_iron_dishwasher_disaster",
        "title": "The Roommate's Cast Iron Dishwasher Disaster",
        "hook": "Texts from the roommate who ran my great-grandmother's 1930s Wagner Ware cast iron skillet through the heavy dishwasher cycle",
        "contact_name": " Kyle (Roommate)",
        "audio_slug": "cast_iron_dishwasher_disaster_01",
        "style_prompt": "punchy 2000s pop-punk, distorted rhythm guitars, snarky male vocals, high energy drums, 146 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Bro did a huge kitchen reset! Cleaned that crusty black heavy metal pan on your stove for you!"),
            ("me", "Kyle tell me you did not put my great-grandmother's ninety-year-old vintage seasoned cast iron pan in the dishwasher?!"),
            ("them", "It was covered in baked-on black gunk man. Ran it on the heavy pots and pans cycle with double Cascade soap pods!"),
            ("me", "That 'black gunk' was nine decades of flawless polymerized culinary seasoning! It is completely orange with rust!"),
            ("them", "The rust just means the metal is breathing. You can scrape it with steel wool and it'll look brand new."),
            ("me", "You stripped a family heirloom that cooked Sunday dinners during the Great Depression down to raw corroded iron!"),
            ("them", "I spent forty minutes scrubbing kitchen counters and this is the appreciation I get? Unbelievable."),
            ("me", "Next time your limited edition designer sneakers get muddy I'll make sure to run them on heavy sanitize cycle Kyle :)")
        ]
    },
    {
        "num": 75,
        "id": "story_75",
        "slug": "story_75_the_babysitters_10_item_doordash_prime_rib_invoice",
        "title": "The Babysitter's 10-Item DoorDash Prime Rib Invoice",
        "hook": "Texts from the teenage babysitter who ordered $180 of DoorDash gourmet prime rib on our credit card while our kids slept",
        "contact_name": " Chloe (Babysitter)",
        "audio_slug": "babysitter_doordash_invoice_01",
        "style_prompt": "upbeat female-fronted 2000s pop-punk, punchy drum beats, energetic clean guitars, sarcastic delivery, 142 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Kids were asleep by eight! Total for tonight is fifty dollars babysitting plus the dinner reimbursement!"),
            ("me", "Chloe why did our Chase bank card just get billed $184.50 from a five-star downtown steakhouse?!"),
            ("them", "You told me before you left for your anniversary dinner to 'feel free to order dinner on DoorDash'."),
            ("me", "We meant a sixteen-dollar cheese pizza, not prime rib sliders, garlic butter lobster mac, and molten lava cakes!"),
            ("them", "You didn't specify an expenditure cap. Growing high school track athletes need clean red meat protein."),
            ("me", "You also ordered two forty-dollar filet mignon meals to-go and gave the delivery courier a forty-dollar tip!"),
            ("them", "The extra meals were for my meal prep lunch tomorrow at school. Hospitality etiquette includes caregiver nutrition."),
            ("me", "Your fifty-dollar babysitting payout is forfeited and your mother already sent us the remaining balance Chloe :)")
        ]
    },
    {
        "num": 76,
        "id": "story_76",
        "slug": "story_76_the_secret_santa_5_gift_card_swap_bandit",
        "title": "The Secret Santa $5 Gift Card Swap Bandit",
        "hook": "Texts from the coworker who took my $50 AirPods at the office holiday exchange and gave me an expired $5 Subway card",
        "contact_name": " Trevor (Accounting)",
        "audio_slug": "secret_santa_swap_bandit_01",
        "style_prompt": "fast 2000s skate-punk, driving energetic drums, snarky male vocals, sarcastic delivery, 148 BPM, immediate vocals no intro",
        "messages": [
            ("them", "Hey thanks so much for putting brand new AirPods in the department Secret Santa pool! Best gift of the year!"),
            ("me", "Trevor our department exchange rules clearly stated fifty dollars minimum so everyone received a great gift!"),
            ("them", "Yeah I brought a premium dining gift card! Everyone loves custom submarine sandwich artisan lunches."),
            ("me", "I tried to use that card at lunch today. It had a remaining balance of two dollars and forty-two cents and expired in 2021!"),
            ("them", "Oh wow the cashier must have had network connection issues. Subway balances never technically expire by federal law."),
            ("me", "The paper receipt inside the card sleeve shows you bought a six-inch tuna sub in a highway rest stop five years ago!"),
            ("them", "Gift giving is about holiday camaraderie and friendship, not obsessive monetary calculation. Be grateful man."),
            ("me", "I showed HR the receipt Trevor. Hand over the sealed AirPods or your holiday bonus covers the reimbursement :)")
        ]
    }
]

def main():
    print(f"Creating {len(BATCH6_STORIES)} story JSONs in {STORIES_DIR}...")
    schedule_items = []
    
    # Days Nov 22 to Nov 28
    day_map = [
        (63, 22, "12", "00"),
        (64, 22, "19", "00"),
        (65, 23, "12", "00"),
        (66, 23, "19", "00"),
        (67, 24, "12", "00"),
        (68, 24, "19", "00"),
        (69, 25, "12", "00"),
        (70, 25, "19", "00"),
        (71, 26, "12", "00"),
        (72, 26, "19", "00"),
        (73, 27, "12", "00"),
        (74, 27, "19", "00"),
        (75, 28, "12", "00"),
        (76, 28, "19", "00"),
    ]
    
    prompts_md = ["# PROMPTS BATCH 6: FourLights Pop-Punk Songs (Stories 63-76)\n"]
    
    for story_def in BATCH6_STORIES:
        s_num = story_def["num"]
        s_id = story_def["id"]
        slug = story_def["slug"]
        title = story_def["title"]
        audio_slug = story_def["audio_slug"]
        
        mp4_path = str(PHONESHARE_DIR / f"{slug.replace(f'story_{s_num}_', '')}.mp4")
        mp3_path = str(PHONESHARE_DIR / f"{audio_slug}.mp3")
        
        # Build story JSON
        messages_json = []
        lyrics_lines = []
        for sender, text in story_def["messages"]:
            words = text.split()
            anchors = [w.lower().strip(".,!?:;'\"") for w in words[:5]]
            messages_json.append({
                "sender": sender,
                "text": text,
                "anchors": anchors
            })
            lyrics_lines.append(f"[{'Her' if sender == 'them' else 'Me'}]: {text}")
            
        story_obj = {
            "id": s_id,
            "title": title,
            "cover_title": title.upper(),
            "hook": story_def["hook"],
            "contact_name": story_def["contact_name"],
            "audio_file": mp3_path,
            "output_file": mp4_path,
            "style_prompt": story_def["style_prompt"],
            "messages": messages_json
        }
        
        json_file = STORIES_DIR / f"{slug}.json"
        with open(json_file, "w", encoding="utf-8") as f:
            json.dump(story_obj, f, indent=2)
            
        print(f"  ✅ Saved story: {json_file.name}")
        
        # Schedule item
        matching_day = next(d for d in day_map if d[0] == s_num)
        caption_tags = "#poppunk #texts #relatable #viral #fourlights"
        schedule_items.append({
            "id": s_id,
            "title": title,
            "file_path": mp4_path,
            "audio_file": mp3_path,
            "day": matching_day[1],
            "hour": matching_day[2],
            "min": matching_day[3],
            "tiktok_caption": f"When {title.lower()}... 💀 Drop a follow for daily drama 💀 {caption_tags}"
        })
        
        # Markdown prompt
        prompts_md.append(f"## Story {s_num}: {title}")
        prompts_md.append(f"**Target MP3**: `{mp3_path}`")
        prompts_md.append(f"**Style Prompt**: `{story_def['style_prompt']}`")
        prompts_md.append("**Lyrics**:")
        prompts_md.append("```text")
        prompts_md.extend(lyrics_lines)
        prompts_md.append("```\n")
        
    schedule_file = STORIES_DIR / "songs_batch6_schedule.json"
    with open(schedule_file, "w", encoding="utf-8") as f:
        json.dump(schedule_items, f, indent=2)
    print(f"\n🎉 Saved schedule file: {schedule_file}")
    
    prompts_file = STORIES_DIR / "PROMPTS_BATCH6.md"
    prompts_file.write_text("\n".join(prompts_md), encoding="utf-8")
    print(f"🎉 Saved prompts markdown: {prompts_file}")

if __name__ == "__main__":
    main()
