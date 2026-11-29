#!/usr/bin/env python3
"""
Generates Batch 10 (short_181 to short_200) for @TiktokPlaysGames.
Target week: Sunday Nov 29 to Saturday Dec 05, 2026.
Associated Longform Anchor Compilations: Vol. 19 & Vol. 20.
"""

import json
import datetime
from pathlib import Path

def generate_slots(start_date_str: str, batch_num: int):
    start_dt = datetime.date.fromisoformat(start_date_str)
    daily_times = [
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 1: Sun Nov 29
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 2: Mon Nov 30
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 3: Tue Dec 01
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 4: Wed Dec 02
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 5: Thu Dec 03
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 6: Fri Dec 04
        [("10:00 AM", "10", "00"), ("4:00 PM", "16", "00")],                          # Day 7: Sat Dec 05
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

b10_raw = [
    {
        "id": "short_181",
        "subreddit": "r/maliciouscompliance",
        "author": "u/KeycardAuditSpecialist",
        "time_str": "4 hr. ago",
        "upvotes": "51.4k",
        "comments": "3.1k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "New CEO mandated that anyone clocking in at 9:01 AM gets a full day of pay docked. So the entire engineering team walked out at 9:02",
        "body": "Our fintech startup was acquired by a private equity firm that installed a hardline operational consultant as interim CEO. On his third day, he held an all-hands meeting to announce a strict punctuality doctrine: arriving at 9:01 AM or later would automatically trigger an eight-hour payroll deduction for excessive tardiness. On Monday morning, twenty-eight senior backend and infrastructure engineers arrived at the glass lobby at 9:02 AM after a minor subway delay. Seeing that the electronic badge readers registered 9:02, our principal architect calmly announced to the room that since none of them were being paid for the day, working would constitute labor law non-compliance. All twenty-eight engineers turned around, walked across the plaza, and spent the entire workday drinking cold brew on the patio while production payment gateways threw fatal five-hundred errors. The board fired the interim CEO before market close.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#instantkarma", "#workplacedrama"]
    },
    {
        "id": "short_182",
        "subreddit": "r/pettyrevenge",
        "author": "u/ReservedParkingGuardian",
        "time_str": "7 hr. ago",
        "upvotes": "44.8k",
        "comments": "2.8k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Neighbor kept parking his oversized lifted diesel across my deeded driveway. So I legally rented my space to a concrete crane crew",
        "body": "I own a deeded private parking pad next to a suburban townhouse cluster. My neighbor bought an eighty-thousand-dollar lifted diesel dually that couldn't fit in his two-car garage, so he began parking diagonally across my driveway every Friday evening, blocking my sedan completely. When I asked him politely to move, he laughed and told me to buy a smaller car if I wanted clearance. Instead of calling a tow truck that he kept bribing off, I contacted a local structural masonry crew that was repointing brickwork down the street. I leased my deeded pad to them for fifty dollars a week to stage a thirty-ton mobile counterweight crane, fully permitting the placement with the city. His truck was pinned against our concrete retaining wall with two inches of clearance on either side for twenty-one straight days. He had to ride an electric scooter to work in forty-degree drizzle.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#neighborsfromhell", "#instantkarma"]
    },
    {
        "id": "short_183",
        "subreddit": "r/EntitledPeople",
        "author": "u/BoardroomEspressoTech",
        "time_str": "5 hr. ago",
        "upvotes": "38.6k",
        "comments": "1.9k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Entitled partner demanded I give up my booked private conference room for his fantasy football draft. Security escorted him out",
        "body": "I booked the primary executive presentation suite three weeks in advance to run a live demonstration for a four-million-dollar international prospective client. Ten minutes before our kickoff call, a senior litigation partner marched in with six of his corporate associates, clutching boxes of buffalo wings and draft clipboards. He snapped his fingers at my dual monitor setup and commanded me to pack up my presentation cables because they had an emergency draft room reservation. When I showed him my calendar confirmation approved by managing partners, he physically unplugged my HDMI cable and laughed that associates don't outrank equity holders. I quietly stepped outside, flagged building security and our managing director, and watched four security guards confiscate their beer coolers and escort the screaming partner out of the commercial tower for gross misconduct.",
        "tags": ["#shorts", "#reddit", "#entitledpeople", "#karmainstant", "#corporatelife"]
    },
    {
        "id": "short_184",
        "subreddit": "r/tifu",
        "author": "u/SmartSprinklerDisaster",
        "time_str": "8 hr. ago",
        "upvotes": "62.3k",
        "comments": "4.1k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by automating my lawn irrigation system to trigger whenever my smart doorbell detected motion",
        "body": "I live near a popular downtown walking district where bar patrons frequently cut across my manicured front lawn at two in the morning. Thinking I was an engineering genius, I wrote an automated home assistant script tying my smart security cameras to high-pressure rotary sprinkler valves. Any human motion detected between eleven PM and five AM would instantly trigger thirty seconds of icy well water. What I completely forgot was that our municipal utility company had scheduled an overnight safety inspection of underground natural gas meters on our block. At three in the morning, two fully uniformed gas company technicians stepped onto my grass with infrared sniffers. My automated system fired eighty PSI of pressurized sulfur groundwater straight into their safety goggles. They flagged my residence as a bio-hazard obstruction and shut off our neighborhood's gas line until dawn.",
        "tags": ["#shorts", "#reddit", "#tifu", "#homeautomation", "#epicfail"]
    },
    {
        "id": "short_185",
        "subreddit": "r/maliciouscompliance",
        "author": "u/StrictSafetyInspector",
        "time_str": "11 hr. ago",
        "upvotes": "49.5k",
        "comments": "3.3k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "VP yelled at me to 'Follow OSHA guidelines to the absolute exact comma, no exceptions!' So I shut down our entire manufacturing plant",
        "body": "I work as a lead environmental health and safety technician at an automotive stamping facility. Our regional operations VP flew in to chew out our maintenance department for a two-hour downtime delay caused by harness inspections. He screamed at me in front of thirty mechanics that if I loved regulatory protocol so much, I should enforce every OSHA guideline to the absolute exact comma without using any personal discretion. I thanked him for the executive clarity. Within forty-five minutes, I audited the factory floor, documented fifty-two minor non-compliances including unpainted safety yellow lines around pallet jacks and uncertified emergency eye-wash water temperatures, and locked out the main electrical sub-breakers. The plant ground to an absolute halt for three entire shifts while seventy union contractors charged double overtime. The VP never visited our floor again.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacestories", "#prorevenge"]
    },
    {
        "id": "short_186",
        "subreddit": "r/pettyrevenge",
        "author": "u/QuietSuburbanLawn",
        "time_str": "6 hr. ago",
        "upvotes": "41.2k",
        "comments": "2.2k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Entitled HOA president cited me thirty dollars for a garden hose left coiled by my spigot. So I audited his entire property",
        "body": "Our HOA board president is infamous for patrolling the subdivision with a clipboard and measuring tape. Last Tuesday, he dropped a certified violation notice on my porch with a thirty-dollar fine because my brass garden hose was coiled on a decorative wall hanger instead of inside an enclosed plastic bin. I decided thirty dollars was well worth purchasing a complete PDF copy of our neighborhood covenants and restrictions. Over that weekend, I inspected his corner lot from public sidewalks. I documented sixteen active violations: unapproved exterior solar spotlights, non-matching roof shingles on his garden shed, an unshielded heat pump condenser, and three non-native azalea bushes. I submitted the compiled sixty-page photographic dossier to the community management company. He was billed eighteen hundred dollars in cumulative retroactive fines and resigned from the board by Friday.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#hoadrama", "#instantkarma"]
    },
    {
        "id": "short_187",
        "subreddit": "r/EntitledPeople",
        "author": "u/FirstClassSeatProtector",
        "time_str": "12 hr. ago",
        "upvotes": "57.8k",
        "comments": "4.5k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Entitled passenger demanded I switch my lay-flat international business class seat so her teenage influencer daughter could film TikToks",
        "body": "I was boarding a fourteen-hour transpacific flight from Los Angeles to Tokyo in a lie-flat business class suite that I had booked eight months in advance using two hundred thousand hard-earned frequent flyer miles. As I was settling in with my noise-canceling headphones, a woman from row twenty-eight dragged her teenage daughter up the carpeted aisle and demanded I swap seats with her daughter so she could film an aesthetic sunset vlog out of my window. When I politely declined, she threw a hysterical tantrum in front of the purser, accusing me of ruining a young creator's brand potential and shouting that business travelers should respect youth culture. The lead flight attendant asked her once to return to her assigned economy seat, but when she attempted to physically shove her luggage into my private overhead bin, the captain returned the aircraft to the gate and had airport police remove both of them from the manifest.",
        "tags": ["#shorts", "#reddit", "#entitledpeople", "#airplanetravel", "#karmainstant"]
    },
    {
        "id": "short_188",
        "subreddit": "r/tifu",
        "author": "u/SmartBulbSyncDisaster",
        "time_str": "14 hr. ago",
        "upvotes": "36.9k",
        "comments": "2.1k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by setting my smart home colored lights to strobe whenever my favorite football team scored a touchdown",
        "body": "Before the Thanksgiving football game, I configured thirty-four smart RGB bulbs across our entire two-story house to flash intense strobe red and green whenever an automated sports API pushed a scoring notification. What I did not account for was that the third-party API service experienced a database server loop during the second quarter. The script entered an infinite callback cycle, pulsing all thirty-four light fixtures at twelve cycles per second at maximum brightness while blasting our smart speaker sirens at volume ten. My mother-in-law dropped a seventeen-pound roasted turkey directly onto our Persian dining room rug, our golden retriever broke through the basement screen door, and three neighboring patrol cruisers arrived within eight minutes responding to suspected armed home invasion alarm codes.",
        "tags": ["#shorts", "#reddit", "#tifu", "#thanksgivingfail", "#epicdisaster"]
    },
    {
        "id": "short_189",
        "subreddit": "r/maliciouscompliance",
        "author": "u/StrictOvertimeAuditor",
        "time_str": "9 hr. ago",
        "upvotes": "46.7k",
        "comments": "2.9k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Hospital administrator warned nurses 'Never work a single second off the clock or face instant termination.' We followed it during shift handover",
        "body": "Our regional hospital administration brought in an outside operational efficiency firm that accused pediatric nurses of padding overtime by spending fifteen minutes updating incoming shift staff on critical patient vitals. The senior administrator sent a stern registered letter stating that logging even thirty seconds past assigned shift end would result in immediate disciplinary termination without severance. The very next morning at precisely seven-zero-zero AM, twenty-four ICU nurses logged out of electronic terminals mid-sentence, gathered their coats, and walked out of the building. The incoming shift had zero handoff documentation on forty ventilated patients and had to page emergency on-call physicians to review every individual medication chart from scratch. Doctors flooded the medical board with patient endangerment grievances. The efficiency firm's contract was terminated within seventy-two hours.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#healthcareheroes", "#instantkarma"]
    },
    {
        "id": "short_190",
        "subreddit": "r/pettyrevenge",
        "author": "u/SubwayTailgaterBlocker",
        "time_str": "10 hr. ago",
        "upvotes": "52.3k",
        "comments": "3.7k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Aggressive driver tailgated me within six inches with high beams on in a blizzard. He ended up stuck on a snowbank",
        "body": "I was driving forty miles an hour on a two-lane state highway during a heavy lake-effect snowstorm where stopping distance was essentially non-existent. A lifted black pickup truck raced up behind me, flashing ultra-bright LED light bars and riding less than six feet from my bumper while laying on his horn. Passing was completely illegal on that winding mountain pass, but he kept revving his engine and trying to force me onto the icy shoulder. Knowing the terrain intimately, I signaled right and gently veered into what looked like a cleared passing lane, but was actually the paved municipal turnout for a snowplow turnaround. As he aggressively punched his throttle to blow past me, he hit an unplowed four-foot snow drift at fifty miles an hour, high-centering his truck completely. I waved politely through my rear window as he climbed out into waist-deep slush with no cell service.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#roadrage", "#instantkarma"]
    },
    {
        "id": "short_191",
        "subreddit": "r/EntitledPeople",
        "author": "u/BakeryWeddingSpecialist",
        "time_str": "15 hr. ago",
        "upvotes": "39.4k",
        "comments": "2.4k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Bride demanded a five-tiered custom wedding cake for forty dollars because 'Exposure on my Pinterest is worth thousands'",
        "body": "I run an artisanal boutique bakery specializing in tiered wedding cakes. A bride-to-be came in demanding a five-tier gold-leaf vanilla bean cake with intricate handcrafted sugar peonies designed to serve two hundred guests. When I presented her with the invoice of fourteen hundred dollars, she looked offended, threw two twenty-dollar bills on the counter, and told me that her Pinterest mood board had twenty thousand followers and that the exposure would make my business famous across the tri-state area. When I explained that exposure doesn't pay for imported European butter or twenty hours of manual sugar art, she threatened to leave one-star Yelp reviews calling us scam artists. I printed our standard contract policy, stamped 'Declined Due to Lack of Consideration' across the cover, and forwarded her screenshots to the wedding venue director, who canceled her reception booking for policy violations.",
        "tags": ["#shorts", "#reddit", "#entitledpeople", "#weddingdrama", "#choosingbeggars"]
    },
    {
        "id": "short_192",
        "subreddit": "r/maliciouscompliance",
        "author": "u/StrictITAssetAuditor",
        "time_str": "13 hr. ago",
        "upvotes": "61.0k",
        "comments": "4.2k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Director refused to approve fifty dollars for dual monitors because 'Laptops have screens.' So I presented all quarterly slides at 1080p scale",
        "body": "I work as a financial data visualization analyst building comprehensive quarterly revenue dashboards for executive stakeholders. Our department director rejected my fifty-dollar requisition for a second desktop monitor, writing in the ticketing system that laptops already come with a built-in screen and modern workers are too spoiled by extraneous hardware. During the annual board presentation in the main auditorium, I connected my standard thirteen-inch company laptop to the massive seventy-foot projector display. Instead of formatted side-by-side executive summaries, every financial model, spreadsheet cell, and pivot table was rendered in microscopic eight-point font, requiring the CEO and board chairman to stand up and squint from ten feet away. When the CEO asked why the dashboard wasn't formatted across dual viewports, I displayed the director's rejection ticket on the screen. Dual monitors were placed on every desk by noon.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#corporatepetty", "#workplacerevenge"]
    },
    {
        "id": "short_193",
        "subreddit": "r/pettyrevenge",
        "author": "u/QuietNeighborLawnWatch",
        "time_str": "16 hr. ago",
        "upvotes": "47.9k",
        "comments": "3.1k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Neighbor kept blowing his wet autumn leaves under my wooden fence. So I mulched them into fine organic dust and blew it back",
        "body": "Every autumn, my neighbor spends five hours raking his two massive oak trees, but instead of bagging the wet leaves, he uses a commercial backpack blower to blast them under our six-foot cedar fence into my landscaped flowerbeds. When I asked him to stop, he claimed the wind was a natural act of God and that he wasn't responsible for boundary physics. The following Saturday, I rented an industrial forty-horsepower gas wood-and-leaf chipper. I spent two hours running all twelve bags of his wet oak leaves through the shredder until they were reduced to fine, powdery organic brown dust. That evening, as the wind blew directly toward his freshly washed luxury cars, I emptied the mulch collector over the fence. His pristine white sports car was covered in an impenetrable layer of wet organic muck that baked in the Sunday sun.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#neighborfeud", "#instantkarma"]
    },
    {
        "id": "short_194",
        "subreddit": "r/tifu",
        "author": "u/RobotVacuumCatTastrophe",
        "time_str": "18 hr. ago",
        "upvotes": "73.2k",
        "comments": "5.6k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by letting my autonomous robot vacuum run a scheduled clean while our cat had an upset stomach",
        "body": "I had just installed a brand-new top-of-the-line robotic vacuum with smart lidar navigation and scheduled it to run an automated deep clean of our ground floor at two in the morning. Unfortunately, our elderly Persian cat had gotten into a bowl of leftover dairy dip earlier that evening and suffered catastrophic gastrointestinal distress across our living room hardwood. The autonomous vacuum, lacking adequate vision obstacle avoidance for liquids, faithfully engaged its dual rotary brushes and high-suction intake. It proceeded to paint an intricate, continuous geometric spiral pattern across eighteen hundred square feet of white oak flooring, wool area rugs, and baseboards before docking itself to charge. The smell woke the entire household up at four in the morning, and the vacuum had to be discarded in a hazardous waste drum.",
        "tags": ["#shorts", "#reddit", "#tifu", "#robotvacuum", "#catastrophicepicfail"]
    },
    {
        "id": "short_195",
        "subreddit": "r/maliciouscompliance",
        "author": "u/RetailDiscountEnforcer",
        "time_str": "17 hr. ago",
        "upvotes": "43.5k",
        "comments": "2.7k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Store manager insisted 'Read the entire terms of service aloud for any coupon customer.' I did, and a line of fifty people cheered me on",
        "body": "I worked as a retail cashier at a major electronics chain during the holiday rush. Our district manager was obsessed with suppressing coupon redemptions to protect retail profit margins, so he issued an official memorandum stating that cashiers must verbally read all two thousand words of promotional fine print to any customer using a digital coupon before scanning it. On Black Friday afternoon with sixty shoppers queued at my register, an elderly woman handed me a twenty percent off printer cartridge coupon. Remembering the manager's threat of immediate firing for skipping protocol, I pulled up the terms of service on my register screen and began reading every single legal clause aloud in a clear, measured voice. After four minutes of arbitration clauses and copyright indemnities, the entire queue began laughing, clapping, and filming the manager as he desperately ran over to override the rule.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#blackfriday", "#retailhell"]
    },
    {
        "id": "short_196",
        "subreddit": "r/EntitledPeople",
        "author": "u/FlightSeatSwapDeclined",
        "time_str": "20 hr. ago",
        "upvotes": "58.1k",
        "comments": "4.3k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Man took my pre-booked exit row aisle seat and told me 'Find another seat, I am six-foot-four.' Flight crew had him moved to the back row",
        "body": "I paid seventy dollars extra for an emergency exit row aisle seat on a cross-country flight to have adequate legroom for my knee recovery. When I boarded in group three, a tall man was already sprawled across my seat with his shoes off and his tray table down. When I politely showed him my boarding pass, he rolled his eyes, pointed at his long legs, and declared that nature made him six-foot-four so he was entitled to the seat while I could go sit in row thirty-six near the lavatory. I called the flight attendant over. When he refused her direct order to vacate the seat and began raising his voice about airline seat discrimination, the captain delayed departure, had security board the plane, and re-assigned him to the middle seat in the very last row between two freight workers. The entire cabin applauded.",
        "tags": ["#shorts", "#reddit", "#entitledpeople", "#seatstealer", "#instantkarma"]
    },
    {
        "id": "short_197",
        "subreddit": "r/pettyrevenge",
        "author": "u/OfficeLunchLover",
        "time_str": "21 hr. ago",
        "upvotes": "45.6k",
        "comments": "2.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Coworker stole my labeled homemade lasagna every Tuesday. So I substituted ghost pepper marinara",
        "body": "For three consecutive weeks, my carefully labeled glass container of homemade four-cheese beef lasagna vanished from our breakroom refrigerator before noon. HR claimed they couldn't review refrigerator security footage without formal union grievances, so I decided to take culinary countermeasures. On Monday evening, I prepared an identical batch of lasagna, but infused the middle ricotta layer with pure ghost pepper and Carolina Reaper chili extract that registered over one million Scoville units. At twelve-fifteen the next afternoon, a frantic commotion erupted in the marketing department as a senior account executive sprinted to the water fountain with tears streaming down his beet-red face, chugging half a gallon of coffee creamer straight from the carton. He confessed to eating my food in front of our department head and never touched the fridge again.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#lunchthief", "#instantkarma"]
    },
    {
        "id": "short_198",
        "subreddit": "r/maliciouscompliance",
        "author": "u/CorporateUniformRebel",
        "time_str": "23 hr. ago",
        "upvotes": "54.2k",
        "comments": "3.5k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Boss banned sneakers and told men 'Wear formal leather dress shoes every single second on the warehouse floor.' The steel-toe audit crushed him",
        "body": "Our logistics warehouse director was embarrassed when visiting regional executives saw warehouse managers wearing comfortable athletic sneakers during inventory counts. He issued a company-wide dress code edict requiring all male supervisors to wear classic polished leather oxford dress shoes at all times on the concrete floor, explicitly threatening dismissal for non-compliance. What he forgot was that municipal occupational safety laws strictly mandate ASTM-certified steel-toe safety footwear on all active logistics docks. The following morning, all six floor supervisors arrived wearing polished dress oxfords and immediately filed formal safety refusal forms under state labor codes, halting all forklift traffic until compliant protective footwear was provided. The company had to pay twelve thousand dollars to rush-deliver custom steel-toe dress boots while sixty freight trucks waited outside.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacerevenge", "#oshafail"]
    },
    {
        "id": "short_199",
        "subreddit": "r/tifu",
        "author": "u/DroneRoofCrashEpic",
        "time_str": "1 day ago",
        "upvotes": "68.4k",
        "comments": "4.9k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "TIFU by using a high-powered 4K drone to inspect my gutters instead of climbing an eight-foot aluminum ladder",
        "body": "I had a minor leaf blockage in my roof gutters and decided it would be much cooler and safer to use my brand-new four-thousand-dollar cinema drone to inspect the downspouts instead of climbing an eight-foot stepladder. I fired up the drone from my back patio, hovered two feet above the shingles, and hit the sports mode toggle by accident. The high-torque brushless motors surged forward, sucked twelve feet of decorative holiday string lights into the carbon-fiber rotors, and careened directly into my neighbor's custom stained-glass skylight. The drone shattered through the double-pane glass, crashed onto their mahogany dining table in the middle of a family dinner, and began shredding their antique linen tablecloth. Total damages exceeded seven thousand dollars, and I still had to clean my gutters with the ladder.",
        "tags": ["#shorts", "#reddit", "#tifu", "#dronefail", "#epicdisaster"]
    },
    {
        "id": "short_200",
        "subreddit": "r/pettyrevenge",
        "author": "u/GymEquipmentHoarderNemesis",
        "time_str": "1 day ago",
        "upvotes": "56.7k",
        "comments": "3.8k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Gym bro hogged four cable machines for forty minutes while scrolling on his phone. I claimed every single weight pin",
        "body": "At our crowded downtown commercial gym during five PM peak hours, a guy decided to claim four adjacent cable crossover towers by draping his sweaty gym towels, water jugs, and gym bags across each station so he could run a fictional super-set while spending eight minutes between sets scrolling social media. When three people asked to work in, he arrogantly waved them away and told them to wait their turn. While he walked across the gym to hit the drinking fountain, I quietly stepped over to each of the four towers, removed all four magnetic selector weight pins, and slid them under the heavy rubber dumbbell rack thirty feet away. When he returned to resume his workout, he spent twenty minutes wandering around the weight room searching for pins before giving up and storming out.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#gymdrama", "#instantkarma"]
    }
]

def main():
    slots = generate_slots("2026-11-29", 10)
    for i, story in enumerate(b10_raw):
        slot = slots[i]
        story["scheduled_slot"] = f"Day {slot['day_index']} - {slot['yt_time']}"
        story["schedule"] = slot
        story["related_vol"] = slot["related_vol"]
        
    out_file = Path("/home/jeremy/Documents/antigravity/keen-rutherford/toolkit/batch_stories_batch10_20.json")
    out_file.write_text(json.dumps(b10_raw, indent=2), encoding="utf-8")
    print(f"🎉 Generated Batch 10 with {len(b10_raw)} curated stories at {out_file}")

if __name__ == "__main__":
    main()
