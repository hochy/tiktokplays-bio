import json
from pathlib import Path

stories_dir = Path("stories/text_songs")
stories_dir.mkdir(parents=True, exist_ok=True)

batch3_stories = [
    {
        "id": "story_21",
        "file_id": "hoa_laser",
        "title": "The HOA Lawn Laser Inspection",
        "cover_title": "THE HOA LAWN LASER INSPECTION",
        "hook": "Texts from our HOA president who measured my front yard grass with a digital laser and fined me $120 for 0.2 inches",
        "contact_name": " Brenda (HOA Board)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/hoa_laser_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_hoa_lawn_laser_inspection.mp4",
        "style_prompt": "fast 2000s skate-punk duet, female and male vocals, petty neighborhood dispute, driving power chords, snappy drums, 136 BPM, immediate vocals no intro",
        "tiktok_caption": "When the HOA president measures your grass with a laser micrometer at 7 AM 💀 #texts #textsong #drama #relatable #viral",
        "day": 1,
        "hour": "12",
        "min": "00",
        "messages": [
            {"sender": "them", "text": "Notice of Infraction: Your Kentucky Bluegrass measured at 3.2 inches. Community maximum is 3.0 inches. $120 citation issued.", "anchors": ["notice", "bluegrass", "inches", "maximum", "citation"]},
            {"sender": "me", "text": "You crawled onto my lawn on your hands and knees at 7 AM with a digital micrometer?!", "anchors": ["crawled", "lawn", "knees", "morning", "micrometer"]},
            {"sender": "them", "text": "It is an optical laser surveyor. Your excess 0.2 inches compromises suburban property valuations.", "anchors": ["optical", "laser", "excess", "property", "valuations"]},
            {"sender": "me", "text": "It rained yesterday! I was literally starting the lawnmower right now!", "anchors": ["rained", "yesterday", "starting", "mower", "right"]},
            {"sender": "them", "text": "Too late. Added a $45 administrative fee for hazardous yard confrontation. Pay by 5 PM.", "anchors": ["forty-five", "administrative", "hazard", "confrontation", "five"]},
            {"sender": "me", "text": "I just mowed 'BRENDA GET A LIFE' into the grass. Enjoy the satellite view Brenda :)", "anchors": ["mowed", "brenda", "life", "satellite", "view"]}
        ]
    },
    {
        "id": "story_22",
        "file_id": "splitwise_birthday",
        "title": "The Splitwise Birthday Tax",
        "cover_title": "THE SPLITWISE BIRTHDAY TAX",
        "hook": "Texts from the friend who ordered three lobster tails at her own birthday and split the bill equally on Splitwise",
        "contact_name": " Chloe (Birthday Girl)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/splitwise_birthday_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_splitwise_birthday_tax.mp4",
        "style_prompt": "energetic 2000s pop-punk duet, female and male vocals, comedic diner fight, upbeat rhythm, bouncy guitars, 132 BPM, immediate vocals no intro",
        "tiktok_caption": "When the birthday girl orders 3 lobster tails and splits the bill evenly on Splitwise 💀 #texts #textsong #drama #relatable #viral",
        "day": 1,
        "hour": "19",
        "min": "00",
        "messages": [
            {"sender": "them", "text": "Hey besties! Sent the Splitwise for my birthday dinner! Total came to $185 each!", "anchors": ["besties", "splitwise", "birthday", "eighty-five", "each"]},
            {"sender": "me", "text": "Wait $185?! I had a side salad and a tap water! My meal was $14!", "anchors": ["hundred", "salad", "water", "fourteen", "meal"]},
            {"sender": "them", "text": "Yeah but we all agreed to celebrate together! It's bad vibes to itemize on my special day.", "anchors": ["agreed", "celebrate", "vibes", "itemize", "special"]},
            {"sender": "me", "text": "You ordered two rounds of wagyu sliders, three lobster tails, and four espresso martinis!", "anchors": ["wagyu", "sliders", "lobster", "martinis", "four"]},
            {"sender": "them", "text": "I was manifesting abundance for my 26th year! Don't project your financial trauma onto my birthday.", "anchors": ["manifesting", "abundance", "twenty-six", "trauma", "financial"]},
            {"sender": "me", "text": "I sent you $18. Enjoy manifesting abundance with the collection agency Chloe :)", "anchors": ["eighteen", "manifesting", "abundance", "collection", "agency"]}
        ]
    },
    {
        "id": "story_23",
        "file_id": "air_filter_scam",
        "title": "The Mechanic Air Filter Scam",
        "cover_title": "THE MECHANIC AIR FILTER SCAM",
        "hook": "Texts from the auto shop mechanic who brought out a dirty cabin air filter from a completely different car",
        "contact_name": " Rick (Lube & Tune)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/air_filter_scam_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_mechanic_air_filter_scam.mp4",
        "style_prompt": "grungy 2000s pop-punk rock duet, male and male vocals, heated garage argument, heavy distorted guitars, 134 BPM, immediate vocals no intro",
        "tiktok_caption": "When the mechanic brings out a dirty filter for a car you bought 3 days ago 💀 #texts #textsong #drama #relatable #viral",
        "day": 2,
        "hour": "12",
        "min": "00",
        "messages": [
            {"sender": "them", "text": "Hey man, doing your oil change. Your cabin air filter is black with toxic mold. Need $140 to replace it immediately.", "anchors": ["oil", "change", "toxic", "mold", "hundred"]},
            {"sender": "me", "text": "Bro my car is an electric Nissan Leaf with 1,200 miles on it. I bought it last Tuesday.", "anchors": ["electric", "leaf", "twelve", "bought", "tuesday"]},
            {"sender": "them", "text": "Yeah well the atmospheric humidity in our zip code degrades synthetic intake pleats rapidly.", "anchors": ["humidity", "zip", "synthetic", "intake", "rapidly"]},
            {"sender": "me", "text": "I took a photo of that exact same leaf-covered filter on your counter when I walked in!", "anchors": ["photo", "filter", "counter", "walked", "busted"]},
            {"sender": "them", "text": "That was an educational demonstration unit! Plus I already unclipped your glovebox, so $60 labor fee applies.", "anchors": ["educational", "demonstration", "glovebox", "sixty", "labor"]},
            {"sender": "me", "text": "I'm looking through your shop window watching you play Candy Crush. Lower my car Rick :)", "anchors": ["looking", "window", "candy", "crush", "lower"]}
        ]
    },
    {
        "id": "story_24",
        "file_id": "secret_santa",
        "title": "The Secret Santa Re-Gifter",
        "cover_title": "THE SECRET SANTA RE-GIFTER",
        "hook": "Texts from my coworker who drew my name for the $50 Secret Santa and gave me company swag from the closet",
        "contact_name": " Todd (Accounting)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/secret_santa_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_secret_santa_regifter.mp4",
        "style_prompt": "punchy 2000s melodic punk duet, male and male vocals, office drama comedy, aggressive driving tempo, 135 BPM, immediate vocals no intro",
        "tiktok_caption": "When your coworker gives you supply closet company swag for the $50 Secret Santa 💀 #texts #textsong #drama #relatable #viral",
        "day": 2,
        "hour": "19",
        "min": "00",
        "messages": [
            {"sender": "them", "text": "Hope you liked your Secret Santa gift! Put a lot of thought into curating that holiday package!", "anchors": ["liked", "secret", "santa", "thought", "curating"]},
            {"sender": "me", "text": "Todd, you gave me a branded stress ball, a 2022 company calendar, and a lanyard from the supply closet.", "anchors": ["branded", "stress", "calendar", "lanyard", "closet"]},
            {"sender": "them", "text": "The budget was $50! That premium matte stainless lanyard has executive enterprise value.", "anchors": ["budget", "fifty", "matte", "enterprise", "value"]},
            {"sender": "me", "text": "I got you a $50 Bose Bluetooth speaker! The box you gave me still had HR's name taped on the bottom!", "anchors": ["bose", "bluetooth", "speaker", "bottom", "taped"]},
            {"sender": "them", "text": "Recycling promotional assets reduces our departmental carbon footprint. It is a thought leadership gift.", "anchors": ["recycling", "carbon", "footprint", "leadership", "gift"]},
            {"sender": "me", "text": "I just regifted your Bose speaker to the receptionist. Enjoy your 2022 calendar Todd :)", "anchors": ["regifted", "speaker", "receptionist", "calendar", "todd"]}
        ]
    },
    {
        "id": "story_25",
        "file_id": "airbnb_thermostat",
        "title": "The Airbnb Thermostat Lockdown",
        "cover_title": "THE AIRBNB THERMOSTAT LOCKDOWN",
        "hook": "Texts from the Airbnb host who put a padlocked metal cage over the thermostat set to 82 degrees",
        "contact_name": " Gary (Superhost)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/airbnb_thermostat_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_airbnb_thermostat_lockdown.mp4",
        "style_prompt": "angsty 2000s emo-punk duet, male and male vocals, sarcastic outrage, pulsing bass, fast drums, 130 BPM, immediate vocals no intro",
        "tiktok_caption": "When the Airbnb superhost padlocks the AC thermostat at 82 degrees in Miami 💀 #texts #textsong #drama #relatable #viral",
        "day": 3,
        "hour": "12",
        "min": "00",
        "messages": [
            {"sender": "me", "text": "Hey Gary, the metal lockbox over the AC is set to 82 degrees in Miami. Can you unlock the code?", "anchors": ["gary", "lockbox", "eighty-two", "miami", "code"]},
            {"sender": "them", "text": "Our eco-conscious green villa policy restricts cooling below 80. Keeps the compressor healthy.", "anchors": ["eco", "villa", "cooling", "eighty", "compressor"]},
            {"sender": "me", "text": "We are sweating through our bedsheets! There are four fans blowing humid heat in circles!", "anchors": ["sweating", "bedsheets", "fans", "humid", "circles"]},
            {"sender": "them", "text": "Opening windows promotes natural Atlantic airflow. Tampering with lockbox violates house rules.", "anchors": ["windows", "airflow", "tampering", "lockbox", "rules"]},
            {"sender": "me", "text": "I put an ice pack from the freezer directly on the thermostat sensor. AC is blasting 64 now Gary.", "anchors": ["pack", "freezer", "sensor", "sixty-four", "blasting"]},
            {"sender": "them", "text": "REMOVING THE ICE PACK IMMEDIATELY! That is thermal manipulation and breach of contract!", "anchors": ["removing", "thermal", "manipulation", "breach", "contract"]}
        ]
    },
    {
        "id": "story_26",
        "file_id": "borrowed_saw",
        "title": "The Borrowed Tool Hostage",
        "cover_title": "THE BORROWED TOOL HOSTAGE",
        "hook": "Texts from the neighbor who borrowed my $400 DeWalt table saw and returned it with a broken blade and missing motor",
        "contact_name": " Dave (Next Door)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/borrowed_saw_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_borrowed_tool_hostage.mp4",
        "style_prompt": "raw 2000s pop-punk duet, male and male vocals, loud confrontation, distorted power chords, 138 BPM, immediate vocals no intro",
        "tiktok_caption": "When your neighbor borrows a $400 table saw and returns it broken in pieces 💀 #texts #textsong #drama #relatable #viral",
        "day": 3,
        "hour": "19",
        "min": "00",
        "messages": [
            {"sender": "me", "text": "Dave, you borrowed my DeWalt table saw three months ago. When can I get it back?", "anchors": ["dave", "dewalt", "saw", "three", "months"]},
            {"sender": "them", "text": "Dropped it on your porch! Good as new bro, thanks for letting me use it!", "anchors": ["dropped", "porch", "good", "thanks", "letting"]},
            {"sender": "me", "text": "The blade is snapped in half, the safety guard is gone, and the motor smells like burning plastic!", "anchors": ["blade", "snapped", "guard", "motor", "burning"]},
            {"sender": "them", "text": "Yeah I had to cut through some wet reinforced railroad ties. That's standard wear and tear.", "anchors": ["railroad", "ties", "standard", "wear", "tear"]},
            {"sender": "me", "text": "It's a precision woodworking saw! You owe me $400 for a replacement!", "anchors": ["precision", "woodworking", "four", "hundred", "replacement"]},
            {"sender": "them", "text": "Borrowing carries implied material depreciation. I can give you half a bag of quick-dry cement.", "anchors": ["implied", "depreciation", "bag", "cement", "quick"]}
        ]
    },
    {
        "id": "story_27",
        "file_id": "group_project_ghost",
        "title": "The Group Project Ghost",
        "cover_title": "THE GROUP PROJECT GHOST",
        "hook": "Texts from the college group partner who disappeared for four weeks and asked for his name on the final presentation",
        "contact_name": " Kyle (Bio 201)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/group_project_ghost_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_group_project_ghost.mp4",
        "style_prompt": "catchy 2000s Warped Tour pop-punk duet, male and male vocals, righteous fury, dynamic guitar riffs, 136 BPM, immediate vocals no intro",
        "tiktok_caption": "When the group project partner disappears for a month and asks for credit 💀 #texts #textsong #drama #relatable #viral",
        "day": 4,
        "hour": "12",
        "min": "00",
        "messages": [
            {"sender": "them", "text": "Yo presentation is tomorrow at 8 AM! What slide am I reading? Just put my name on the title deck!", "anchors": ["presentation", "tomorrow", "eight", "slide", "title"]},
            {"sender": "me", "text": "Kyle, you ignored seventeen group texts, missed five lab meetings, and went to Cabo for spring break.", "anchors": ["seventeen", "texts", "missed", "cabo", "spring"]},
            {"sender": "them", "text": "My family emergency was mental health decompression in Mexico! We are a team, you gotta hold it down!", "anchors": ["emergency", "mental", "mexico", "team", "hold"]},
            {"sender": "me", "text": "The professor literally asked if you dropped out. We submitted the 40-page deck three days ago.", "anchors": ["professor", "dropped", "forty", "deck", "submitted"]},
            {"sender": "them", "text": "Dude if you leave my name off I fail the semester and lose my frat house standing! Don't be toxic!", "anchors": ["fail", "semester", "frat", "standing", "toxic"]},
            {"sender": "me", "text": "Already submitted slide 1 with 'Solo Research by Me'. Good luck repeating Bio 201 Kyle :)", "anchors": ["submitted", "solo", "research", "repeating", "kyle"]}
        ]
    },
    {
        "id": "story_28",
        "file_id": "marketplace_lowballer",
        "title": "The Marketplace Cash-in-Hand",
        "cover_title": "THE MARKETPLACE CASH-IN-HAND",
        "hook": "Texts from the guy who showed up to buy my $600 iPhone with $85 and a bag of collectible hockey cards",
        "contact_name": " Tyler (FB Buyer)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/marketplace_lowballer_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_marketplace_cash_in_hand.mp4",
        "style_prompt": "fast comedic pop-punk duet, male and male vocals, ridiculous bargaining, energetic guitars, 134 BPM, immediate vocals no intro",
        "tiktok_caption": "When the Marketplace buyer says cash in hand and shows up with $85 and hockey cards 💀 #texts #textsong #drama #relatable #viral",
        "day": 4,
        "hour": "19",
        "min": "00",
        "messages": [
            {"sender": "them", "text": "I'm in your driveway! Got cash in hand for the iPhone 15 Pro!", "anchors": ["driveway", "cash", "hand", "iphone", "pro"]},
            {"sender": "me", "text": "Great! Price we agreed on is $600 cash. Coming down now.", "anchors": ["great", "agreed", "six", "hundred", "coming"]},
            {"sender": "them", "text": "Sweet! I got $85 in twenties, plus a mint condition 1994 Wayne Gretzky trading card worth $550 easily!", "anchors": ["eighty-five", "mint", "gretzky", "trading", "five"]},
            {"sender": "me", "text": "Are you insane?! We confirmed $600 CASH five minutes ago!", "anchors": ["insane", "confirmed", "cash", "five", "minutes"]},
            {"sender": "them", "text": "Cash in hand means I'm here right now! Gretzky is appreciating faster than Apple stock bro!", "anchors": ["hand", "here", "gretzky", "appreciating", "apple"]},
            {"sender": "me", "text": "My driveway camera is watching you count your loose pennies. Back out before I call the tow truck Tyler :)", "anchors": ["camera", "watching", "pennies", "truck", "tyler"]}
        ]
    },
    {
        "id": "story_29",
        "file_id": "flight_seat_swap",
        "title": "The Flight Seat Switcher",
        "cover_title": "THE FLIGHT SEAT SWITCHER",
        "hook": "Texts to my sister after the passenger next to me demanded my extra legroom exit row seat for her middle seat in row 38",
        "contact_name": " Sis (Flight 842)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/flight_seat_swap_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_flight_seat_switcher.mp4",
        "style_prompt": "bouncy 2000s female pop-punk anthem, female vocals, comedic airplane venting, punchy drums, 132 BPM, immediate vocals no intro",
        "tiktok_caption": "When the passenger demands your $90 exit row seat for her middle seat in row 38 💀 #texts #textsong #drama #relatable #viral",
        "day": 5,
        "hour": "12",
        "min": "00",
        "messages": [
            {"sender": "me", "text": "I am literally trapped on the tarmac. Lady in 38B just asked me to switch out of my $90 paid exit row seat.", "anchors": ["tarmac", "lady", "ninety", "exit", "row"]},
            {"sender": "them", "text": "Tell me you said no!! Where is her seat?!", "anchors": ["tell", "said", "no", "where", "seat"]},
            {"sender": "me", "text": "Between two bodybuilders next to the rear lavatory! She said 'We need to look out for each other as women.'", "anchors": ["bodybuilders", "lavatory", "women", "sisterhood", "solidarity"]},
            {"sender": "them", "text": "LMAO the fake solidarity when the seat is between two linebackers!", "anchors": ["fake", "solidarity", "between", "two", "linebackers"]},
            {"sender": "me", "text": "Now she called the flight attendant crying that she has mild claustrophobia in middle seats.", "anchors": ["attendant", "crying", "claustrophobia", "middle", "seats"]},
            {"sender": "them", "text": "Put your noise-canceling headphones on, recline that extra legroom, and sip your ginger ale queen!", "anchors": ["headphones", "recline", "legroom", "ginger", "queen"]}
        ]
    },
    {
        "id": "story_30",
        "file_id": "wedding_cash_bar",
        "title": "The Wedding Cash Bar Surprise",
        "cover_title": "THE WEDDING CASH BAR SURPRISE",
        "hook": "Texts from my cousin after traveling to her destination wedding and discovering a $14-per-beer cash bar",
        "contact_name": " Vanessa (Bridezilla)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/wedding_cash_bar_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_wedding_cash_bar_surprise.mp4",
        "style_prompt": "theatrical 2000s pop-punk / emo duet, female and female vocals, dramatic reception meltdown, heavy power chords, 135 BPM, immediate vocals no intro",
        "tiktok_caption": "When you travel to Mexico for an 'all-inclusive' wedding and the bar charges $18 a drink 💀 #texts #textsong #drama #relatable #viral",
        "day": 5,
        "hour": "19",
        "min": "00",
        "messages": [
            {"sender": "me", "text": "Vanessa, the bartender at your reception just charged me $18 for a plastic cup of warm Chardonnay?!", "anchors": ["bartender", "reception", "eighteen", "plastic", "chardonnay"]},
            {"sender": "them", "text": "Our venue minimum exceeded our aesthetic floral budget! We wanted guests to invest in our union!", "anchors": ["minimum", "floral", "budget", "invest", "union"]},
            {"sender": "me", "text": "We paid $1,400 for flights and hotels to Mexico! You said 'all-inclusive luxury celebration' on the invite!", "anchors": ["fourteen", "hundred", "mexico", "inclusive", "invite"]},
            {"sender": "them", "text": "The DJ and sunset views are all-inclusive! Alcohol is a personal lifestyle choice!", "anchors": ["sunset", "views", "inclusive", "alcohol", "choice"]},
            {"sender": "me", "text": "There is literally an ATM in the bridal tent with a $9 convenience surcharge!", "anchors": ["bridal", "tent", "atm", "nine", "surcharge"]},
            {"sender": "them", "text": "That ATM pays for our honeymoon excursions! Stop spreading negative energy on my special night!", "anchors": ["honeymoon", "excursions", "negative", "energy", "special"]}
        ]
    },
    {
        "id": "story_31",
        "file_id": "gym_cancellation",
        "title": "The Gym Cancellation Maze",
        "cover_title": "THE GYM CANCELLATION MAZE",
        "hook": "Texts from the corporate gym manager after I tried canceling my $45 membership and was told I need a notarized letter",
        "contact_name": " Brad (FitZone)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/gym_cancellation_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_gym_cancellation_maze.mp4",
        "style_prompt": "frantic 2000s skate-punk duet, male and male vocals, customer service nightmare, driving bassline, fast drum fills, 136 BPM, immediate vocals no intro",
        "tiktok_caption": "When the gym says canceling your $45 membership requires a notarized letter sent to Ohio 💀 #texts #textsong #drama #relatable #viral",
        "day": 6,
        "hour": "12",
        "min": "00",
        "messages": [
            {"sender": "them", "text": "Hi! We got your cancel request. Per clause 14, cancelation requires an in-person meeting with our regional director.", "anchors": ["cancel", "clause", "fourteen", "director", "meeting"]},
            {"sender": "me", "text": "I moved to Denver three weeks ago! Just stop billing my credit card $45 every month!", "anchors": ["moved", "denver", "three", "billing", "forty-five"]},
            {"sender": "them", "text": "You may mail a notarized written statement on parchment paper to our processing warehouse in Ohio.", "anchors": ["notarized", "statement", "parchment", "warehouse", "ohio"]},
            {"sender": "me", "text": "I literally emailed a copy of my Colorado apartment lease and electric utility bill!", "anchors": ["emailed", "colorado", "lease", "electric", "bill"]},
            {"sender": "them", "text": "Lease scans do not satisfy biometric identity verification. Added an $89 account freeze maintenance charge.", "anchors": ["biometric", "identity", "eighty-nine", "freeze", "maintenance"]},
            {"sender": "me", "text": "I just reported my credit card stolen. Enjoy chasing that charge in Ohio Brad :)", "anchors": ["reported", "stolen", "card", "chasing", "brad"]}
        ]
    },
    {
        "id": "story_32",
        "file_id": "lunch_thief_trap",
        "title": "The Office Lunch Thief Trap",
        "cover_title": "THE OFFICE LUNCH THIEF TRAP",
        "hook": "Texts from my coworker after he ate my labeled chipotle bowl from the breakroom fridge and discovered ghost pepper sauce",
        "contact_name": " Greg (Sales)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/lunch_thief_trap_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_office_lunch_thief_trap.mp4",
        "style_prompt": "blistering 2000s pop-punk / hardcore punk duet, male and male vocals, hilarious workplace confrontation, thrashing guitars, 138 BPM, immediate vocals no intro",
        "tiktok_caption": "When the office lunch thief eats your labeled Chipotle and hits the ghost pepper sauce 💀 #texts #textsong #drama #relatable #viral",
        "day": 6,
        "hour": "19",
        "min": "00",
        "messages": [
            {"sender": "them", "text": "Did you put chemical warfare in that burrito bowl?! My mouth is blistering and I'm crying in bathroom stall 2!", "anchors": ["chemical", "warfare", "burrito", "blistering", "stall"]},
            {"sender": "me", "text": "Greg... was that YOUR lunch with 'JEREMY - DO NOT TOUCH' written in giant black Sharpie across the lid?!", "anchors": ["greg", "jeremy", "touch", "sharpie", "lid"]},
            {"sender": "them", "text": "I was having a hypoglycemic blood sugar dip! You can't booby trap communal corporate sustenance!", "anchors": ["sugar", "dip", "trap", "communal", "sustenance"]},
            {"sender": "me", "text": "It's my homemade Carolina Reaper salsa! I eat it every single Thursday!", "anchors": ["homemade", "carolina", "reaper", "salsa", "thursday"]},
            {"sender": "them", "text": "I am reporting you to HR for aggravated reckless seasoning and biological workplace endangerment!", "anchors": ["reporting", "seasoning", "biological", "endangerment", "stall"]},
            {"sender": "me", "text": "Drink some breakroom oat milk Greg. Next time don't steal my carnitas :)", "anchors": ["drink", "breakroom", "milk", "steal", "carnitas"]}
        ]
    },
    {
        "id": "story_33",
        "file_id": "uber_detour",
        "title": "The Uber 20-Mile Detour",
        "cover_title": "THE UBER 20-MILE DETOUR",
        "hook": "Texts to my Uber driver after he drove 14 miles in the opposite direction on the highway to run up the fare",
        "contact_name": " Sergei (Uber)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/uber_detour_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_uber_20_mile_detour.mp4",
        "style_prompt": "upbeat 2000s pop-punk duet, male and male vocals, hilarious travel dispute, bouncy bassline, punchy electric guitars, 133 BPM, immediate vocals no intro",
        "tiktok_caption": "When the Uber driver takes a 14-mile highway detour into another state to run up the fare 💀 #texts #textsong #drama #relatable #viral",
        "day": 7,
        "hour": "12",
        "min": "00",
        "messages": [
            {"sender": "me", "text": "Hey Sergei, my airport flight boards in 35 minutes. Why did you take the interstate loop heading into Wisconsin?!", "anchors": ["sergei", "airport", "thirty-five", "interstate", "wisconsin"]},
            {"sender": "them", "text": "Heavy construction on main route! AI algorithm dynamic reroute for optimal velocity!", "anchors": ["construction", "algorithm", "dynamic", "reroute", "velocity"]},
            {"sender": "me", "text": "We passed the same dairy barn three times! The highway was completely clear!", "anchors": ["dairy", "barn", "three", "highway", "clear"]},
            {"sender": "them", "text": "My GPS detects invisible satellite micro-congestion. Fare adjustment is standard premium routing.", "anchors": ["detects", "invisible", "satellite", "congestion", "premium"]},
            {"sender": "me", "text": "I'm looking at Google Maps right now. You added $68 and 35 minutes to a 5-mile ride!", "anchors": ["maps", "sixty-eight", "thirty-five", "five", "detour"]},
            {"sender": "them", "text": "Please rate 5 stars and 20% tip for professional navigational foresight.", "anchors": ["five", "stars", "twenty", "tip", "foresight"]}
        ]
    },
    {
        "id": "story_34",
        "file_id": "bachelorette_invoice",
        "title": "The Bachelorette $4,000 Invoice",
        "cover_title": "THE BACHELORETTE $4,000 INVOICE",
        "hook": "Texts from the maid of honor demanding $4,200 each for a mandatory 5-day bachelorette trip to Tulum",
        "contact_name": " Ashley (MOH)",
        "audio_file": "/home/jeremy/PhoneShare/text_song_test/bachelorette_invoice_01.mp3",
        "output_file": "/home/jeremy/PhoneShare/text_song_test/the_bachelorette_4000_invoice.mp4",
        "style_prompt": "epic 2000s girl-rock / pop-punk duet, female and female vocals, dramatic bridal explosion, anthemic guitars, 134 BPM, immediate vocals no intro",
        "tiktok_caption": "When the maid of honor demands $4,200 each for a mandatory bachelorette trip to Tulum 💀 #texts #textsong #drama #relatable #viral",
        "day": 7,
        "hour": "19",
        "min": "00",
        "messages": [
            {"sender": "them", "text": "Hey girls! Finalizing the Tulum bachelorette itinerary! Total per bridesmaid is $4,200 due tonight!", "anchors": ["tulum", "bachelorette", "bridesmaid", "forty-two", "tonight"]},
            {"sender": "me", "text": "Ashley what?! The group chat voted on a $600 weekend beach house in Galveston!", "anchors": ["ashley", "group", "six", "hundred", "galveston"]},
            {"sender": "them", "text": "Brittany deserves a spiritual luxury jungle immersion! That includes our daily matcha shaman and yacht photoshoot.", "anchors": ["spiritual", "jungle", "matcha", "shaman", "yacht"]},
            {"sender": "me", "text": "Four grand is literally two months of rent for me! I cannot afford a private catamaran!", "anchors": ["four", "grand", "months", "rent", "catamaran"]},
            {"sender": "them", "text": "If you don't come you're proving you don't value Brittany's lifelong sisterhood. We have mandatory linen outfits.", "anchors": ["proving", "sisterhood", "mandatory", "linen", "outfits"]},
            {"sender": "me", "text": "Consider my sisterhood subscription expired. Best of luck with the Tulum yacht photoshoot Ashley :)", "anchors": ["sisterhood", "subscription", "expired", "tulum", "ashley"]}
        ]
    }
]

# Write individual story JSON files
schedule_entries = []

for s in batch3_stories:
    story_json_path = stories_dir / f"{s['id']}_{s['file_id']}.json"
    data = {
        "id": s["id"],
        "title": s["title"],
        "cover_title": s["cover_title"],
        "hook": s["hook"],
        "contact_name": s["contact_name"],
        "audio_file": s["audio_file"],
        "output_file": s["output_file"],
        "style_prompt": s["style_prompt"],
        "messages": s["messages"]
    }
    story_json_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"✅ Wrote: {story_json_path}")

    schedule_entries.append({
        "id": s["id"],
        "title": s["title"],
        "file_path": s["output_file"],
        "tiktok_caption": s["tiktok_caption"],
        "day": s["day"],
        "hour": s["hour"],
        "min": s["min"]
    })

# Write schedule JSON
schedule_file = stories_dir / "songs_batch3_schedule.json"
schedule_file.write_text(json.dumps(schedule_entries, indent=2), encoding="utf-8")
print(f"✅ Wrote schedule to: {schedule_file} ({len(schedule_entries)} total stories)")

# Write Prompts Markdown for Suno AI
prompts_md_path = Path("/home/jeremy/PhoneShare/text_song_test/PROMPTS_BATCH3.md")
md_lines = [
    "# FourLights Text-to-Song Batch 3: Suno & Lyria Prompts (Stories 21-34)\n",
    "Full 7-day schedule (14 total videos) covering Sunday Nov 1 through Saturday Nov 7.\n\n",
    "> [!NOTE]\n",
    "> Save generated audio as the target MP3 filename in `/home/jeremy/PhoneShare/text_song_test/`.\n\n",
    "---\n\n"
]

for s in batch3_stories:
    md_lines.append(f"## {s['id'].upper()}: {s['title']}\n\n")
    md_lines.append(f"- **Target File:** `{Path(s['audio_file']).name}`\n")
    md_lines.append(f"- **Cover Badge:** `{s['cover_title']}`\n")
    md_lines.append(f"- **Scheduled Date:** Nov {s['day']}, 2026 at {s['hour']}:{s['min']}\n")
    md_lines.append(f"- **Style Prompt:**\n```text\n{s['style_prompt']}\n```\n")
    md_lines.append(f"- **Lyrics:**\n```text\n")
    for i, m in enumerate(s["messages"], 1):
        role = "Them" if m["sender"] == "them" else "Me"
        md_lines.append(f"[{role} - Verse {i}]\n{m['text']}\n\n")
    md_lines.append("```\n\n---\n\n")

prompts_md_path.write_text("".join(md_lines), encoding="utf-8")
print(f"✅ Wrote Suno prompt guide to: {prompts_md_path}")
