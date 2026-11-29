import json
from pathlib import Path

stories_dir = Path("stories/text_songs")
stories_dir.mkdir(parents=True, exist_ok=True)

new_stories = [
    {
        "id": "babysitter",
        "title": "The Babysitter Surge Fee",
        "hook": "Texts from the neighborhood babysitter who watched my kids for 3 hours and added peak hour surge pricing",
        "contact_name": " Lexi (Babysitter)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/babysitter_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_babysitter_surge_fee.mp4",
        "style_prompt": "2000s energetic pop-punk duet, female and female vocals, dramatic argument, driving electric guitars, 130 BPM, immediate vocals no intro",
        "messages": [
            {"sender": "them", "text": "Kids were great! Total for 3 hours is $340. Sent a Venmo request, please pay before midnight!", "anchors": ["great", "hours", "three", "forty", "midnight"]},
            {"sender": "me", "text": "Wait $340?! We agreed on $20 an hour! That should be $60!", "anchors": ["three", "sixty", "agreed", "twenty", "hour"]},
            {"sender": "them", "text": "Base is $20. But Friday 7-10 PM is a peak surge window, plus a $45 hazardous toy cleanup surcharge!", "anchors": ["base", "surge", "hazard", "cleanup", "surcharge"]},
            {"sender": "me", "text": "You put on Disney Plus and heated up frozen nuggets! What hazardous toy cleanup?!", "anchors": ["disney", "nuggets", "frozen", "hazardous", "cleanup"]},
            {"sender": "them", "text": "I stepped on a plastic Lego brick! Also $35 meal delivery fee for microwaving their mac & cheese.", "anchors": ["stepped", "lego", "delivery", "microwaving", "cheese"]},
            {"sender": "me", "text": "Just sent $60. My ring doorbell shows you sleeping on my couch for 2 hours. Never coming back Lexi :)", "anchors": ["sent", "sixty", "doorbell", "sleeping", "couch", "lexi"]}
        ]
    },
    {
        "id": "fantasy_football",
        "title": "The Fantasy Football Commissioner",
        "hook": "Texts from our fantasy football commissioner after I won 1st place and he refused to transfer the $1,200 prize pool",
        "contact_name": " Chad (Commissioner)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/fantasy_football_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_fantasy_football_commissioner.mp4",
        "style_prompt": "aggressive 2000s emo pop-rock duet, male and male vocals, heated confrontational dialogue, heavy guitars, 134 BPM, immediate vocals no intro",
        "messages": [
            {"sender": "me", "text": "Championship game is over! Won by 28 points! Send over that $1,200 LeagueSafe payout bro!", "anchors": ["championship", "twenty-eight", "twelve", "leaguesafe", "payout"]},
            {"sender": "them", "text": "Actually there was an unwritten commissioner waiver rule. The championship trophy is nullified!", "anchors": ["unwritten", "commissioner", "waiver", "nullified", "trophy"]},
            {"sender": "me", "text": "Nullified?! I went 12-2! The only person who complained about waivers is YOU because you came in 9th!", "anchors": ["twelve", "complained", "waivers", "ninth", "loser"]},
            {"sender": "them", "text": "As commissioner I absorbed significant administrative league stress. I am taking a 75% management fee.", "anchors": ["absorbed", "administrative", "management", "stress", "seventy-five"]},
            {"sender": "me", "text": "A $900 management fee for setting up a free ESPN app?! Are you smoking crack Chad?!", "anchors": ["nine", "management", "setting", "crack", "chad"]},
            {"sender": "them", "text": "I can give you $80 and a signed Kirk Cousins jersey from 2018. Take it or get banned from the league.", "anchors": ["eighty", "signed", "jersey", "cousins", "banned"]}
        ]
    },
    {
        "id": "dog_walker",
        "title": "The Dog Walker Hazard Charge",
        "hook": "Texts from the dog walker who charged me a $75 distraction penalty because my golden retriever sniffed a french fry",
        "contact_name": " Amber (Rover)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/dog_walker_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_dog_walker_hazard_charge.mp4",
        "style_prompt": "bouncy 2000s skate-punk duet, male and female vocals, comedic outrage, upbeat drums and energetic bass, 132 BPM, immediate vocals no intro",
        "messages": [
            {"sender": "them", "text": "Walk completed! Total is $115. Settle on Venmo today please!", "anchors": ["walk", "completed", "total", "fifteen", "venmo"]},
            {"sender": "me", "text": "Wait $115?! The Rover app quoted $25 for a 30-minute neighborhood walk!", "anchors": ["hundred", "twenty-five", "thirty", "minute", "walk"]},
            {"sender": "them", "text": "Base walk is $25. Barnaby exhibited acute food focus and inspected a discarded McDonald's bag.", "anchors": ["barnaby", "inspected", "mcdonald", "acute", "focus"]},
            {"sender": "me", "text": "He is a golden retriever! He sniffed an empty french fry box on the sidewalk!", "anchors": ["retriever", "sniffed", "empty", "french", "sidewalk"]},
            {"sender": "them", "text": "Curbside sodium residue poses respiratory risk! Added a $75 hazardous canine distraction fee.", "anchors": ["sodium", "respiratory", "hazard", "distraction", "seventy-five"]},
            {"sender": "me", "text": "I sent you $25. Your profile says dog whisperer not toxic food safety auditor. Canceled Rover Amber :)", "anchors": ["sent", "twenty-five", "whisperer", "toxic", "auditor", "canceled"]}
        ]
    },
    {
        "id": "wedding_cover",
        "title": "The Wedding Plus-One Cover Charge",
        "hook": "Texts from the bride who texted my husband a Venmo request while we were driving home from her wedding",
        "contact_name": " Tiffany (Bride)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/wedding_cover_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_wedding_plus_one_cover_charge.mp4",
        "style_prompt": "dramatic Broadway pop-punk duet, female and female vocals, theatrical petty argument, crunchy guitars and piano, 128 BPM, immediate vocals no intro",
        "messages": [
            {"sender": "them", "text": "Thanks for coming tonight! Sending a Venmo request for $180 for Mark's guest dinner fee!", "anchors": ["coming", "tonight", "eighty", "guest", "dinner"]},
            {"sender": "me", "text": "Guest fee?! Mark was my invited plus-one! We bought you a $300 KitchenAid mixer off your registry!", "anchors": ["invited", "three", "kitchenaid", "mixer", "registry"]},
            {"sender": "them", "text": "Only bridal party meals were complimentary! Plus-ones must offset their roasted chicken plate & champagne.", "anchors": ["complimentary", "offset", "chicken", "plate", "champagne"]},
            {"sender": "me", "text": "The chicken was frozen solid in the middle and you served warm tap water out of plastic pitchers!", "anchors": ["chicken", "frozen", "solid", "warm", "pitchers"]},
            {"sender": "them", "text": "Well Mark took 3 mini sliders from the appetizer table and our photographer captured him smiling!", "anchors": ["sliders", "appetizer", "photographer", "captured", "smiling"]},
            {"sender": "me", "text": "Returning your mixer to Williams Sonoma tomorrow morning. Enjoy your $180 chicken Tiffany :)", "anchors": ["returning", "mixer", "sonoma", "eighty", "tiffany", "goodbye"]}
        ]
    },
    {
        "id": "milk_audit",
        "title": "The Roommate Milk Audit",
        "hook": "Texts from my roommate who installed a camera in our fridge and sent this itemized invoice at 6 AM",
        "contact_name": " Derek (Roommate)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/milk_audit_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_roommate_milk_audit.mp4",
        "style_prompt": "snarky 2000s garage rock duet, male and male vocals, hilarious petty roommate feud, fuzzy guitar riffs, 130 BPM, immediate vocals no intro",
        "messages": [
            {"sender": "them", "text": "Noticed a micro-depletion in my almond milk carton. Sent a Venmo for $4.87 please settle today.", "anchors": ["micro", "depletion", "almond", "carton", "venmo"]},
            {"sender": "me", "text": "Four dollars and eighty-seven cents?! I splashed literally two teaspoons into my black coffee!", "anchors": ["four", "eighty-seven", "splashed", "teaspoons", "coffee"]},
            {"sender": "them", "text": "A whole half-gallon costs $5.29. Unsanctioned pouring compromises carton vacuum seal and shelf life!", "anchors": ["gallon", "twenty-nine", "vacuum", "seal", "shelf"]},
            {"sender": "me", "text": "You have been eating my peanut butter with a spoon for two weeks straight without asking once!", "anchors": ["peanut", "butter", "spoon", "weeks", "asking"]},
            {"sender": "them", "text": "Peanut butter was in shared pantry territory! The fridge door shelf is my designated sovereign zone.", "anchors": ["pantry", "territory", "door", "shelf", "sovereign"]},
            {"sender": "me", "text": "Putting a padlock on the pantry and withholding my half of the Wi-Fi bill. Enjoy your sovereign zone Derek :)", "anchors": ["padlock", "withholding", "wifi", "sovereign", "derek"]}
        ]
    },
    {
        "id": "squat_rack",
        "title": "The Gym Squat Rack Reserver",
        "hook": "Texts from the gym bro who reported me to front desk staff for moving his towel off the squat rack",
        "contact_name": " Brock (Gym Bro)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/squat_rack_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_gym_squat_rack_reserver.mp4",
        "style_prompt": "high-energy 2000s post-grunge pop-punk duet, male and male vocals, aggressive gym argument, heavy chugging guitars, 135 BPM, immediate vocals no intro",
        "messages": [
            {"sender": "them", "text": "Hey man front desk gave me your number. You touched my towel on rack 2 and broke gym etiquette.", "anchors": ["front", "desk", "towel", "rack", "etiquette"]},
            {"sender": "me", "text": "Your towel was sitting on an empty bar for 45 minutes while you were on FaceTime in the locker room!", "anchors": ["empty", "forty-five", "minutes", "facetime", "locker"]},
            {"sender": "them", "text": "I was super-setting between deadlifts and texting my real estate clients! The rack was occupied!", "anchors": ["super-setting", "deadlifts", "estate", "clients", "occupied"]},
            {"sender": "me", "text": "You cannot claim eminent domain over community gym iron with a damp microfiber cloth Brock!", "anchors": ["eminent", "domain", "community", "microfiber", "brock"]},
            {"sender": "them", "text": "I had 4 plates loaded on each side! You ruined my pre-workout pump and momentum!", "anchors": ["plates", "loaded", "ruined", "pre-workout", "momentum"]},
            {"sender": "me", "text": "Staff checked CCTV, saw you do zero reps in 50 minutes, and revoked your membership. Keep pumping Brock :)", "anchors": ["cctv", "zero", "reps", "fifty", "revoked", "pumping"]}
        ]
    },
    {
        "id": "marketplace_laptop",
        "title": "The FB Marketplace Laptop Swap",
        "hook": "Texts from the Facebook Marketplace buyer who tried to trade a 2011 iPad with a cracked screen for my M2 MacBook",
        "contact_name": " Tyler (Marketplace)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/marketplace_laptop_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_fb_marketplace_laptop_swap.mp4",
        "style_prompt": "2000s fast-paced comedy pop-punk duet, male and male vocals, fast snappy insults, driving guitars, 132 BPM, immediate vocals no intro",
        "messages": [
            {"sender": "them", "text": "Saw your M2 MacBook listed for $950. Trade you straight up for my mint condition Apple iPad!", "anchors": ["macbook", "nine", "trade", "straight", "ipad"]},
            {"sender": "me", "text": "You sent a photo of a 2011 iPad 2 with shattered glass held together by duct tape.", "anchors": ["photo", "shattered", "glass", "duct", "tape"]},
            {"sender": "them", "text": "The screen crack is aesthetic patina! It has vintage iOS 6 and Flappy Bird installed! Rare collector item!", "anchors": ["patina", "vintage", "flappy", "collector", "item"]},
            {"sender": "me", "text": "The battery expanded so hard it is literally bending the aluminum chassis in half!", "anchors": ["battery", "expanded", "bending", "aluminum", "chassis"]},
            {"sender": "them", "text": "Fine I will sweeten the deal. I will throw in a half-eaten bag of Takis and an expired Jiffy Lube coupon.", "anchors": ["sweeten", "deal", "takis", "expired", "coupon"]},
            {"sender": "me", "text": "I just sold it for $950 cash to a normal human being. Enjoy your vintage bomb Tyler :)", "anchors": ["sold", "nine", "normal", "human", "bomb", "tyler"]}
        ]
    },
    {
        "id": "wifi_notice",
        "title": "The Neighbor Wi-Fi Notice",
        "hook": "Texts from my upstairs neighbor who slid an angry note under my door when I changed my private Wi-Fi password",
        "contact_name": " Janice (Apt 4B)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/wifi_notice_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_neighbor_wifi_notice.mp4",
        "style_prompt": "catchy 2000s indie pop-punk duet, female and female vocals, dramatic neighbor argument, punchy guitars, 128 BPM, immediate vocals no intro",
        "messages": [
            {"sender": "them", "text": "My Netflix cut off mid-movie! Did you change your Wi-Fi password without letting me know?!", "anchors": ["netflix", "mid-movie", "change", "password", "letting"]},
            {"sender": "me", "text": "Janice, you have been mooching off my router for two years without contributing a single dime!", "anchors": ["janice", "mooching", "router", "years", "dime"]},
            {"sender": "them", "text": "Tenants have a cooperative community duty! Disconnecting without 30 days written notice is a utility violation!", "anchors": ["cooperative", "written", "notice", "utility", "violation"]},
            {"sender": "me", "text": "A utility violation?! You downloaded 400 gigabytes of 4K soap operas and throttled my Zoom work calls!", "anchors": ["gigabytes", "operas", "throttled", "zoom", "calls"]},
            {"sender": "them", "text": "I bake zucchini bread for building holidays! You are destroying neighborly tenant cohesion!", "anchors": ["zucchini", "bread", "destroying", "tenant", "cohesion"]},
            {"sender": "me", "text": "Spectrum charges $60 a month, go buy your own router Janice. Password stays changed :)", "anchors": ["spectrum", "sixty", "router", "janice", "stays", "changed"]}
        ]
    },
    {
        "id": "potluck_cleanup",
        "title": "The Potluck Host Itemization",
        "hook": "Texts from the neighborhood potluck host who sent a $45 invoice because I brought store-bought cookies",
        "contact_name": " Karen (Potluck)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/potluck_cleanup_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_potluck_host_itemization.mp4",
        "style_prompt": "sarcastic 2000s pop-rock duet, female and female vocals, dramatic petty suburban dispute, bright rhythm guitar, 130 BPM, immediate vocals no intro",
        "messages": [
            {"sender": "them", "text": "Sent a $45 Venmo request for your potluck deficit. Please settle before our next block association meeting.", "anchors": ["forty-five", "potluck", "deficit", "settle", "association"]},
            {"sender": "me", "text": "Potluck deficit?! It was a free neighborhood block party! I brought two dozen chocolate chip cookies!", "anchors": ["potluck", "neighborhood", "dozen", "chocolate", "cookies"]},
            {"sender": "them", "text": "They were generic grocery store cookies in plastic packaging! Rule 4 states all dishes must be homemade artisanal!", "anchors": ["generic", "grocery", "plastic", "homemade", "artisanal"]},
            {"sender": "me", "text": "Your husband brought three bags of plain Lay's potato chips and ate five pulled pork sandwiches!", "anchors": ["husband", "potato", "chips", "pulled", "sandwiches"]},
            {"sender": "them", "text": "My husband provided the folding tables and backyard ambiance! Your cookies caused paper plate waste.", "anchors": ["tables", "backyard", "ambiance", "paper", "waste"]},
            {"sender": "me", "text": "Declining your Venmo. Next year I am hosting my own BBQ and inviting everyone except you Karen :)", "anchors": ["declining", "venmo", "hosting", "bbq", "except", "karen"]}
        ]
    },
    {
        "id": "barber_fee",
        "title": "The Barber No-Show Fee",
        "hook": "Texts from the barber who showed up 40 minutes late to my appointment and charged my card a cancellation fee when I left",
        "contact_name": " Marco (Barber)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/barber_fee_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_barber_cancellation_fee.mp4",
        "style_prompt": "punchy 2000s rap-rock pop-punk duet, male and male vocals, fast snappy argument, crunchy power chords, 132 BPM, immediate vocals no intro",
        "messages": [
            {"sender": "them", "text": "Just charged your card on file a $65 no-show penalty. You were not in chair 3 when I unlocked the shop.", "anchors": ["charged", "sixty-five", "penalty", "chair", "unlocked"]},
            {"sender": "me", "text": "I had a 2 PM appointment! I sat on your curb until 2:40 PM while you were getting iced coffee across the street!", "anchors": ["appointment", "forty", "curb", "coffee", "street"]},
            {"sender": "them", "text": "Artists operate on creative flow! Sitting in waiting chairs builds client respect for the craft!", "anchors": ["artists", "creative", "waiting", "respect", "craft"]},
            {"sender": "me", "text": "I waited forty minutes and had to leave for my brother's wedding rehearsal! You abandoned your own shop!", "anchors": ["waited", "wedding", "rehearsal", "abandoned", "shop"]},
            {"sender": "them", "text": "Time reserved on Booksy is non-refundable client inventory! Dispute the fee and get blacklisted citywide!", "anchors": ["booksy", "inventory", "dispute", "blacklisted", "citywide"]},
            {"sender": "me", "text": "Called Chase bank, got a full fraudulent charge refund, and booked with Sal across town. Enjoy your iced coffee Marco :)", "anchors": ["chase", "fraudulent", "refund", "sal", "coffee", "marco"]}
        ]
    }
]

for idx, s in enumerate(new_stories, start=11):
    fn = f"story_{idx:02d}_{s['id']}.json"
    p = stories_dir / fn
    p.write_text(json.dumps(s, indent=2), encoding="utf-8")
    print(f"✅ Wrote {fn} ({s['title']})")

