import json
from pathlib import Path

STORIES_DIR = Path("/home/jeremy/Documents/antigravity/keen-rutherford/stories/text_songs")
PROMPTS_FILE = Path("/home/jeremy/PhoneShare/text_song_test/PROMPTS_BATCH4.md")
PROMPTS_FILE.parent.mkdir(parents=True, exist_ok=True)

BATCH4 = [
    # 35: Sun Nov 8 @ 12:00 PM CST
    {
        "id": "story_35",
        "title": "The Driveway EV Cable Bandit",
        "cover_title": "THE DRIVEWAY EV CABLE BANDIT",
        "hook": "Texts from my neighbor explaining why charging his Tesla from my porch outlet is free",
        "contact_name": " Dave (Unit 4B)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/neighbor_ev_charger_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_driveway_ev_cable_bandit.mp4",
        "style_prompt": "upbeat aggressive 2000s pop-punk, fast energetic driving guitars, male vocals, punchy drums, sarcastic suburban feud, 142 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Hey bro saw you unplugged the orange cord running across your lawn this morning.",
                "anchors": ["bro", "unplugged", "orange", "cord", "morning"]
            },
            {
                "sender": "me",
                "text": "Yeah Dave that cord was plugged into my exterior outlet charging your Tesla!",
                "anchors": ["dave", "cord", "plugged", "exterior", "tesla"]
            },
            {
                "sender": "them",
                "text": "It only pulls like two dollars overnight man we share a driveway it’s community vibes.",
                "anchors": ["pulls", "dollars", "overnight", "driveway", "community"]
            },
            {
                "sender": "me",
                "text": "My electric bill jumped sixty bucks last month because you treat my porch like a Supercharger!",
                "anchors": ["electric", "sixty", "bucks", "porch", "supercharger"]
            },
            {
                "sender": "them",
                "text": "If my battery dies before my meeting I'm sending you the invoice for the Uber.",
                "anchors": ["battery", "dies", "meeting", "invoice", "uber"]
            },
            {
                "sender": "me",
                "text": "Send it Dave! I just installed a padlock on the outlet box enjoy the walk :)",
                "anchors": ["send", "installed", "padlock", "outlet", "enjoy"]
            }
        ]
    },
    # 36: Sun Nov 8 @ 7:00 PM CST
    {
        "id": "story_36",
        "title": "The $650 Bridesmaid Hair Tax",
        "cover_title": "THE $650 BRIDESMAID HAIR TAX",
        "hook": "Texts from the bride demanding $650 for her celebrity stylist because photos are a team sport",
        "contact_name": " Madison (Bridezilla)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/bridesmaid_hair_tax_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_650_bridesmaid_hair_tax.mp4",
        "style_prompt": "dramatic 2000s female-fronted pop-punk, high-energy bouncy guitars, sassy bratty delivery, anthemic chorus, 138 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Hey girls sent the Venmo requests for wedding day glam! $650 per person due today!",
                "anchors": ["girls", "venmo", "wedding", "six", "today"]
            },
            {
                "sender": "me",
                "text": "Madison what?! We specifically agreed everyone is doing their own hair and makeup!",
                "anchors": ["madison", "agreed", "everyone", "hair", "makeup"]
            },
            {
                "sender": "them",
                "text": "My celebrity bridal stylist requires a minimum package or she won't fly out from Miami.",
                "anchors": ["celebrity", "stylist", "minimum", "package", "miami"]
            },
            {
                "sender": "me",
                "text": "I already spent seven hundred on the dress! I am not paying for your personal glam team!",
                "anchors": ["spent", "seven", "dress", "paying", "personal"]
            },
            {
                "sender": "them",
                "text": "If you show up with DIY curls you're deliberately sabotaging my lifelong aesthetic.",
                "anchors": ["show", "curls", "deliberately", "sabotaging", "aesthetic"]
            },
            {
                "sender": "me",
                "text": "Keep the deposit Madison! Have fun walking down the aisle with four less bridesmaids :)",
                "anchors": ["deposit", "walking", "aisle", "four", "bridesmaids"]
            }
        ]
    },
    # 37: Mon Nov 9 @ 12:00 PM CST
    {
        "id": "story_37",
        "title": "The 12-Cent Butter Invoice",
        "cover_title": "THE 12-CENT BUTTER INVOICE",
        "hook": "Texts from my roommate billing me $0.12 for three pats of Kerrygold butter on an itemized PDF",
        "contact_name": " Chad (Roommate)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/butter_invoice_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_12_cent_butter_invoice.mp4",
        "style_prompt": "nerdy comedic 2000s skate-punk, fast tempos, witty snarky male vocals, punchy bassline, 148 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Just emailed you the October Shared Household Consumables Audit please remit by Friday.",
                "anchors": ["emailed", "shared", "consumables", "audit", "friday"]
            },
            {
                "sender": "me",
                "text": "Chad you billed me twelve cents for Kerrygold butter and eight cents for paper towels?!",
                "anchors": ["chad", "twelve", "butter", "eight", "towels"]
            },
            {
                "sender": "them",
                "text": "You made two slices of sourdough on Tuesday. I weighed the remaining stick with a digital scale.",
                "anchors": ["slices", "sourdough", "tuesday", "weighed", "digital"]
            },
            {
                "sender": "me",
                "text": "You drank half a bottle of my bourbon last weekend and left empty pizza boxes on the rug!",
                "anchors": ["drank", "bourbon", "weekend", "pizza", "boxes"]
            },
            {
                "sender": "them",
                "text": "Hospitality exemptions apply on game days. The butter wasn't pre-authorized in the fridge charter.",
                "anchors": ["hospitality", "game", "butter", "pre-authorized", "charter"]
            },
            {
                "sender": "me",
                "text": "I left twenty cents taped to the butter dish Chad. Keep the change you accountant weirdo :)",
                "anchors": ["twenty", "cents", "dish", "change", "weirdo"]
            }
        ]
    },
    # 38: Mon Nov 9 @ 7:00 PM CST
    {
        "id": "story_38",
        "title": "The Borrowed Lawnmower Engine",
        "cover_title": "THE BORROWED LAWNMOWER ENGINE",
        "hook": "Texts from my neighbor after putting diesel into my lawnmower and asking me to pay for disposal",
        "contact_name": " Gary (Next Door)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/borrowed_lawnmower_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_borrowed_lawnmower_engine.mp4",
        "style_prompt": "heavy gritty Midwestern 2000s pop-punk / garage rock, loud distorted guitars, raspy angry male vocals, 136 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Hey neighbor bringing your Honda mower back. She started smoking pretty hard on the back acre.",
                "anchors": ["neighbor", "bringing", "mower", "smoking", "acre"]
            },
            {
                "sender": "me",
                "text": "Smoking hard?! That mower was brand new! What did you put in the gas tank Gary?!",
                "anchors": ["smoking", "mower", "brand", "tank", "gary"]
            },
            {
                "sender": "them",
                "text": "Filled her up with the yellow can from my shed. Figure fuel is fuel she should run fine.",
                "anchors": ["filled", "yellow", "shed", "fuel", "fine"]
            },
            {
                "sender": "me",
                "text": "The yellow can is DIESEL Gary! You poured commercial diesel into a small gas engine!",
                "anchors": ["yellow", "diesel", "gary", "engine", "poured"]
            },
            {
                "sender": "them",
                "text": "Well the engine seized so I left it in your driveway. Charge me twenty bucks for scrap metal.",
                "anchors": ["engine", "seized", "driveway", "twenty", "scrap"]
            },
            {
                "sender": "me",
                "text": "You owe me six hundred dollars Gary or small claims court is cutting your grass next week :)",
                "anchors": ["owe", "six", "claims", "cutting", "grass"]
            }
        ]
    },
    # 39: Tue Nov 10 @ 12:00 PM CST
    {
        "id": "story_39",
        "title": "The 4th Floor Walkup Couch Delivery",
        "cover_title": "THE 4TH FLOOR WALKUP COUCH DELIVERY",
        "hook": "Texts from a Marketplace buyer demanding free delivery and 4 flights of stairs for a $20 couch",
        "contact_name": " Kevin (Marketplace)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/marketplace_couch_stairs_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_4th_floor_walkup_couch_delivery.mp4",
        "style_prompt": "fast bouncy pop-punk, catchy chorus, energetic powerchords, expressive frustrated male vocals, 144 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Hey man I bought the $20 sectional on Marketplace! When are you dropping it off at my apartment?",
                "anchors": ["twenty", "sectional", "marketplace", "dropping", "apartment"]
            },
            {
                "sender": "me",
                "text": "Dropping it off?! The listing says in bold letters: PICKUP ONLY, MUST BRING A TRUCK!",
                "anchors": ["dropping", "listing", "bold", "pickup", "truck"]
            },
            {
                "sender": "them",
                "text": "I drive a Prius bro be reasonable. My building is on 4th street you can carry it up.",
                "anchors": ["drive", "prius", "reasonable", "street", "carry"]
            },
            {
                "sender": "me",
                "text": "I am not loading a ten-foot couch into a trailer and carrying it up four flights of stairs for twenty bucks!",
                "anchors": ["loading", "couch", "trailer", "stairs", "twenty"]
            },
            {
                "sender": "them",
                "text": "I already told my girlfriend we have a sofa tonight. You're ruining our anniversary man.",
                "anchors": ["girlfriend", "sofa", "tonight", "ruining", "anniversary"]
            },
            {
                "sender": "me",
                "text": "Take your girlfriend to dinner with the twenty dollars Kevin! Deal is canceled :)",
                "anchors": ["girlfriend", "dinner", "twenty", "dollars", "canceled"]
            }
        ]
    },
    # 40: Tue Nov 10 @ 7:00 PM CST
    {
        "id": "story_40",
        "title": "The Thermostat Padlock War",
        "cover_title": "THE THERMOSTAT PADLOCK WAR",
        "hook": "Texts from the coworker who padlocked our office AC at 78 degrees in July",
        "contact_name": " Pam (AC Warden)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/thermostat_padlock_war_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_thermostat_padlock_war.mp4",
        "style_prompt": "intense 2000s punk-rock, driving drums, distorted riffs, female and male vocal back-and-forth, 140 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Whoever keeps lowering the thermostat to 68 degrees is creating a hostile medical environment for me.",
                "anchors": ["lowering", "thermostat", "sixty-eight", "hostile", "environment"]
            },
            {
                "sender": "me",
                "text": "Pam it is ninety-four degrees outside and thirty developers are sweating through their shirts!",
                "anchors": ["pam", "degrees", "outside", "developers", "shirts"]
            },
            {
                "sender": "them",
                "text": "My circulation is delicate. I bought a heavy-duty acrylic lockbox with a combo code for the wall.",
                "anchors": ["circulation", "delicate", "lockbox", "combo", "wall"]
            },
            {
                "sender": "me",
                "text": "You padlocked the central building thermostat at seventy-eight degrees?!",
                "anchors": ["padlocked", "central", "building", "seventy-eight", "degrees"]
            },
            {
                "sender": "them",
                "text": "Wear a winter parka if you are chilly. Facilities gave me full temperature stewardship.",
                "anchors": ["parka", "chilly", "facilities", "temperature", "stewardship"]
            },
            {
                "sender": "me",
                "text": "Facilities just arrived with bolt cutters Pam. Prepare for the polar vortex :)",
                "anchors": ["facilities", "bolt", "cutters", "polar", "vortex"]
            }
        ]
    },
    # 41: Wed Nov 11 @ 12:00 PM CST
    {
        "id": "story_41",
        "title": "The Barefoot Seat 14B Airdrop",
        "cover_title": "THE BAREFOOT SEAT 14B AIRDROP",
        "hook": "Texts with the passenger who put bare feet on my airplane armrest",
        "contact_name": " Seat 14B (Flight 442)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/airdrop_plane_feet_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_barefoot_seat_14b_airdrop.mp4",
        "style_prompt": "punchy 2000s pop-punk, high-speed acoustic into explosive drums, sarcastic vocals, 145 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "me",
                "text": "Did you just accept an AirDrop of a high-res photo of your bare toes on my armrest?",
                "anchors": ["accept", "airdrop", "photo", "bare", "armrest"]
            },
            {
                "sender": "them",
                "text": "Who is this?! Why are you taking candid photographs of my feet on a commercial flight?!",
                "anchors": ["taking", "photographs", "feet", "commercial", "flight"]
            },
            {
                "sender": "me",
                "text": "I am seat 13B directly in front of you! Your bare heel is touching my left elbow!",
                "anchors": ["seat", "front", "bare", "touching", "elbow"]
            },
            {
                "sender": "them",
                "text": "My ankles swell up at high altitudes bro you don't own the shared armrest space.",
                "anchors": ["ankles", "altitudes", "shared", "armrest", "space"]
            },
            {
                "sender": "me",
                "text": "Put your socks back on before I accidentally spill this boiling black coffee backward.",
                "anchors": ["socks", "accidentally", "spill", "coffee", "backward"]
            },
            {
                "sender": "them",
                "text": "Fine they are back in my sneakers! You didn't have to AirDrop the whole cabin!",
                "anchors": ["fine", "sneakers", "airdrop", "whole", "cabin"]
            }
        ]
    },
    # 42: Wed Nov 11 @ 7:00 PM CST
    {
        "id": "story_42",
        "title": "The 2-Minute Dog Bark Fine",
        "cover_title": "THE 2-MINUTE DOG BARK FINE",
        "hook": "Texts from my upstairs neighbor invoicing me $75 because my dog barked at the mailman",
        "contact_name": " Karen (Apt 302)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/dog_bark_noise_fee_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_2_minute_dog_bark_fine.mp4",
        "style_prompt": "energetic female-fronted 2000s pop-punk, fast drum fills, heavy rhythm section, sarcastic attitude, 140 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Slid an invoice under your door. $75 residential acoustic disturbance surcharge due in 24 hours.",
                "anchors": ["slid", "invoice", "seventy-five", "acoustic", "hours"]
            },
            {
                "sender": "me",
                "text": "Karen are you serious?! My golden retriever barked twice at the FedEx driver at 2 PM on a Tuesday!",
                "anchors": ["karen", "serious", "retriever", "barked", "fedex"]
            },
            {
                "sender": "them",
                "text": "I was hosting an executive mindfulness sound bath in my living room. Your canine shattered our frequency.",
                "anchors": ["hosting", "mindfulness", "living", "canine", "frequency"]
            },
            {
                "sender": "me",
                "text": "You blast Irish river dancing at midnight every Thursday and drop bowling balls on your ceiling!",
                "anchors": ["blast", "irish", "midnight", "bowling", "ceiling"]
            },
            {
                "sender": "them",
                "text": "That is traditional folk expression! Barking is an uncultivated urban nuisance.",
                "anchors": ["traditional", "folk", "barking", "uncultivated", "nuisance"]
            },
            {
                "sender": "me",
                "text": "I fed your invoice to the dog Karen. Let him know if he owes you a receipt :)",
                "anchors": ["fed", "invoice", "dog", "karen", "receipt"]
            }
        ]
    },
    # 43: Thu Nov 12 @ 12:00 PM CST
    {
        "id": "story_43",
        "title": "The $200 Friend Tent Rental Fee",
        "cover_title": "THE $200 FRIEND TENT RENTAL FEE",
        "hook": "Texts from my buddy charging me $200 'tent depreciation fee' on our camping trip",
        "contact_name": " Brad (Camp Leader)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/camping_tent_rental_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_200_friend_tent_rental_fee.mp4",
        "style_prompt": "upbeat bouncy pop-punk, loud acoustic intro to electric burst, hilarious lyrics, driving hook, 142 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Sent the Venmo for the camping trip bro! $215 total for your gear allocation.",
                "anchors": ["sent", "venmo", "camping", "total", "allocation"]
            },
            {
                "sender": "me",
                "text": "Brad I brought my own food, firewood, and beer! What is this $200 line item for?!",
                "anchors": ["brad", "food", "firewood", "two", "item"]
            },
            {
                "sender": "them",
                "text": "You slept in my 4-person Coleman tent for two nights. That's $100 per night equipment wear and tear.",
                "anchors": ["slept", "coleman", "nights", "hundred", "equipment"]
            },
            {
                "sender": "me",
                "text": "You bought that tent at Walmart for eighty bucks in 2019! You want two hundred dollars for nylon?!",
                "anchors": ["bought", "walmart", "eighty", "hundred", "nylon"]
            },
            {
                "sender": "them",
                "text": "Glamping resorts charge $300 a night man. I gave you the friends and family rate.",
                "anchors": ["glamping", "charge", "three", "friends", "rate"]
            },
            {
                "sender": "me",
                "text": "A muddy tarp in the rain isn't a resort Brad! Delete the request before I bill you for the firewood :)",
                "anchors": ["muddy", "tarp", "resort", "delete", "firewood"]
            }
        ]
    },
    # 44: Thu Nov 12 @ 7:00 PM CST
    {
        "id": "story_44",
        "title": "The $40 Carpool Crumb Surcharge",
        "cover_title": "THE $40 CARPOOL CRUMB SURCHARGE",
        "hook": "Texts from my coworker charging a $40 'micro-crumb detailing fee' after a 10-minute carpool",
        "contact_name": " Greg (Carpool)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/carpool_snack_fee_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_40_carpool_crumb_surcharge.mp4",
        "style_prompt": "fast sarcastic skate-punk, driving riffs, punchy bass, energetic male vocals, 146 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Sent you a $40 Zelle request for yesterday's ride home from the office.",
                "anchors": ["sent", "forty", "zelle", "yesterday", "office"]
            },
            {
                "sender": "me",
                "text": "Greg we live two miles away! You offered to drop me off because it was pouring rain!",
                "anchors": ["greg", "miles", "offered", "pouring", "rain"]
            },
            {
                "sender": "them",
                "text": "You ate a granola bar in my passenger seat. I found three sesame seeds on the floor mat.",
                "anchors": ["granola", "passenger", "found", "seeds", "floor"]
            },
            {
                "sender": "me",
                "text": "Three sesame seeds?! You drive a 2006 Honda Civic with peeling clear coat and a missing hubcap!",
                "anchors": ["seeds", "drive", "civic", "peeling", "hubcap"]
            },
            {
                "sender": "them",
                "text": "Interior detailing preserves vehicle equity bro. Pay the fee or find another ride.",
                "anchors": ["interior", "detailing", "equity", "fee", "ride"]
            },
            {
                "sender": "me",
                "text": "I'll walk in the thunderstorm before stepping foot in your rolling biohazard Greg :)",
                "anchors": ["walk", "thunderstorm", "stepping", "rolling", "greg"]
            }
        ]
    },
    # 45: Fri Nov 13 @ 12:00 PM CST
    {
        "id": "story_45",
        "title": "The Towel Bench Press Reservation",
        "cover_title": "THE TOWEL BENCH PRESS RESERVATION",
        "hook": "Texts with the gym guy who reserved 3 benches for 45 minutes with a sweaty towel",
        "contact_name": " Gym Bro (Bench Warden)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/gym_bench_reservation_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_towel_bench_press_reservation.mp4",
        "style_prompt": "heavy energetic 2000s pop-punk / post-hardcore, chunky guitars, intense breakdown hook, 138 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Bro why did you move my neon shaker cup and gym bag off the incline bench?!",
                "anchors": ["move", "neon", "shaker", "incline", "bench"]
            },
            {
                "sender": "me",
                "text": "Because you've been pacing around talking on FaceTime in the lobby for forty minutes!",
                "anchors": ["pacing", "around", "facetime", "lobby", "forty"]
            },
            {
                "sender": "them",
                "text": "I am running a triple giant drop set across all three benches you broke gym etiquette bro.",
                "anchors": ["running", "triple", "drop", "benches", "etiquette"]
            },
            {
                "sender": "me",
                "text": "There are forty people waiting in line at 6 PM! You can't claim real estate with a moist sweat towel!",
                "anchors": ["forty", "waiting", "estate", "moist", "towel"]
            },
            {
                "sender": "them",
                "text": "I have two more sets of four reps. Don't touch my dumbbells or we got beef.",
                "anchors": ["sets", "reps", "touch", "dumbbells", "beef"]
            },
            {
                "sender": "me",
                "text": "Front desk just revoked your guest pass bro! Hit your drop set in the parking lot :)",
                "anchors": ["front", "desk", "revoked", "drop", "parking"]
            }
        ]
    },
    # 46: Fri Nov 13 @ 7:00 PM CST
    {
        "id": "story_46",
        "title": "The $800 Nail Hole Move-Out Charge",
        "cover_title": "THE $800 NAIL HOLE MOVE-OUT CHARGE",
        "hook": "Texts from my landlord charging $800 to fix two tiny picture nail holes on move-out",
        "contact_name": " Landlord Greg",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/landlord_paint_charge_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_800_nail_hole_move_out_charge.mp4",
        "style_prompt": "punchy driving 2000s pop-punk, anthem guitars, raspy anthemic vocals, huge catchy hook, 144 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Finished your move-out inspection. Withholding $800 from your security deposit for wall repairs.",
                "anchors": ["finished", "inspection", "withholding", "eight", "deposit"]
            },
            {
                "sender": "me",
                "text": "Eight hundred dollars?! The apartment was professionally cleaned and spotless!",
                "anchors": ["eight", "dollars", "apartment", "cleaned", "spotless"]
            },
            {
                "sender": "them",
                "text": "You hung two framed posters in the bedroom. That caused structural sheetrock perforation.",
                "anchors": ["framed", "bedroom", "structural", "sheetrock", "perforation"]
            },
            {
                "sender": "me",
                "text": "Greg those are tiny pinhole picture nails! That is textbook normal wear and tear under state law!",
                "anchors": ["greg", "tiny", "picture", "normal", "state"]
            },
            {
                "sender": "them",
                "text": "Contractor had to repaint the entire living room to match the eggshell tint. Labor isn't free.",
                "anchors": ["contractor", "repaint", "living", "tint", "labor"]
            },
            {
                "sender": "me",
                "text": "State law awards triple damages for bad-faith deposit deductions Greg! See you in court :)",
                "anchors": ["triple", "damages", "faith", "deductions", "court"]
            }
        ]
    },
    # 47: Sat Nov 14 @ 12:00 PM CST
    {
        "id": "story_47",
        "title": "The Babysitter Apple Juice Deduction",
        "cover_title": "THE BABYSITTER APPLE JUICE DEDUCTION",
        "hook": "Texts from the mom who docked my babysitting pay for drinking a single juice box",
        "contact_name": " Mrs. Higgins (Parent)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/babysitter_snack_deduction_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_babysitter_apple_juice_deduction.mp4",
        "style_prompt": "upbeat female-fronted 2000s pop-punk, punchy drum beats, energetic clean guitars, sarcastic delivery, 142 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Sent your Venmo for babysitting Friday night! Total came out to $102 after inventory deductions.",
                "anchors": ["sent", "venmo", "babysitting", "total", "deductions"]
            },
            {
                "sender": "me",
                "text": "Mrs. Higgins we agreed on twenty dollars an hour for six hours! That should be $120!",
                "anchors": ["higgins", "agreed", "twenty", "six", "hundred"]
            },
            {
                "sender": "them",
                "text": "Checked the pantry camera. You drank an organic Mott's apple juice and had two string cheeses.",
                "anchors": ["checked", "camera", "drank", "juice", "cheeses"]
            },
            {
                "sender": "me",
                "text": "You told me when you left: Please help yourself to anything in the fridge!",
                "anchors": ["told", "left", "please", "anything", "fridge"]
            },
            {
                "sender": "them",
                "text": "I meant tap water and saltines. Organic snacks are reserved exclusively for the children.",
                "anchors": ["water", "saltines", "organic", "reserved", "children"]
            },
            {
                "sender": "me",
                "text": "Consider that eighteen-dollar juice box your cancellation fee for date night next week :)",
                "anchors": ["eighteen", "juice", "cancellation", "date", "week"]
            }
        ]
    },
    # 48: Sat Nov 14 @ 7:00 PM CST
    {
        "id": "story_48",
        "title": "The Tap Water Birthday Split",
        "cover_title": "THE TAP WATER BIRTHDAY SPLIT",
        "hook": "Texts from the birthday girl demanding an even split after ordering $300 in steak and tequila",
        "contact_name": " Tiffany (Birthday Girl)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/dinner_birthday_water_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_tap_water_birthday_split.mp4",
        "style_prompt": "explosive 2000s girl-rock / pop-punk, fast crashing cymbals, distorted guitars, sassy powerful vocals, 144 BPM, immediate vocals no intro",
        "messages": [
            {
                "sender": "them",
                "text": "Hey babe sent the Splitwise for dinner! Total is $185 per person please pay tonight!",
                "anchors": ["babe", "splitwise", "dinner", "eighty-five", "tonight"]
            },
            {
                "sender": "me",
                "text": "Tiffany I ordered a side salad and drank ice water! My meal was eighteen dollars!",
                "anchors": ["tiffany", "salad", "water", "eighteen", "dollars"]
            },
            {
                "sender": "them",
                "text": "It was my 25th birthday celebration! We always split the table evenly so nobody feels awkward.",
                "anchors": ["birthday", "celebration", "split", "table", "awkward"]
            },
            {
                "sender": "me",
                "text": "You and your boyfriend ordered wagyu ribeyes, oyster platters, and four rounds of patron shots!",
                "anchors": ["boyfriend", "ribeyes", "oyster", "rounds", "patron"]
            },
            {
                "sender": "them",
                "text": "If you couldn't afford to celebrate me you should have stayed home. Real friends don't nickel-and-dime.",
                "anchors": ["afford", "celebrate", "stayed", "friends", "nickel"]
            },
            {
                "sender": "me",
                "text": "I just sent twenty-five bucks for my salad and tip Tiffany. Happy birthday to you and your wagyu :)",
                "anchors": ["twenty-five", "salad", "tip", "birthday", "wagyu"]
            }
        ]
    }
]

def main():
    print("Writing Batch 4 Story JSONs...")
    prompts_md = ["# BATCH 4 POP-PUNK TEXT SONG PROMPTS (STORIES 35-48)\n"]
    
    for s in BATCH4:
        # 1. Write JSON
        filename = f"{s['id']}_{s['title'].lower().replace(' ', '_').replace('$', '').replace('-', '_')}.json"
        json_path = STORIES_DIR / filename
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(s, f, indent=2)
        print(f"  ✅ Created: {filename}")
        
        # 2. Add to PROMPTS_BATCH4.md
        lyrics = []
        for m in s["messages"]:
            lyrics.append(f"[{m['sender'].upper()}]: {m['text']}")
        lyrics_text = "\n".join(lyrics)
        
        mp3_name = Path(s["audio_file"]).name
        prompts_md.append(f"""## STORY_{s['id'].split('_')[1]}: {s['title']}

- **Target File:** `{mp3_name}`
- **Destination:** `{s['audio_file']}`
- **Output Video:** `{s['output_file']}`

- **Style Prompt:**
```text
{s['style_prompt']}
```

- **Lyrics:**
```text
{lyrics_text}
```

---
""")

    with open(PROMPTS_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(prompts_md))
        
    print(f"\n🎉 Successfully created all 14 story JSONs in {STORIES_DIR}")
    print(f"📄 Prompts file saved to: {PROMPTS_FILE}")

if __name__ == "__main__":
    main()
