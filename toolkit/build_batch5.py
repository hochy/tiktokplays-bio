import json
import datetime
from pathlib import Path

def generate_slots(start_date_str: str, batch_num: int):
    start_dt = datetime.date.fromisoformat(start_date_str)
    daily_times = [
        # Sun (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Mon (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Tue (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Wed (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Thu (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Fri (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Sat (2 posts)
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

stories_b5 = [
    {
        "id": "short_81",
        "subreddit": "r/maliciouscompliance",
        "author": "u/ITOverlord99",
        "time_str": "6 hr. ago",
        "upvotes": "44.1k",
        "comments": "2.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "New manager ordered me to 'never touch a company server without written VP authorization.' So I watched our payroll server crash on Friday",
        "body": "I have been the senior systems administrator at our logistics headquarters for eight years. Last month, our company hired an outside executive manager who immediately accused our technical engineering team of making unauthorized infrastructure modifications. During a heated all-hands operations meeting, he slammed his clipboard onto the podium and issued a company-wide policy: under no circumstances was anyone permitted to access, reboot, or patch any corporate server rack without physical, signed paperwork personally authorized by the Vice President of Operations. The following Friday afternoon at two-fifteen, a memory leak triggered a cascading kernel panic on our primary corporate payroll database cluster. The Vice President of Operations was thirty thousand feet in the air on a transatlantic flight to Frankfurt with zero cell service. Following the manager's exact written protocol, I sat at my desk and left the frozen server untouched. Four thousand hourly warehouse drivers did not receive their direct deposits, creating a union walkout. The manager was terminated before breakfast Monday morning.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacedrama", "#instantkarma"]
    },
    {
        "id": "short_82",
        "subreddit": "r/pettyrevenge",
        "author": "u/TowelHogDestroyer",
        "time_str": "9 hr. ago",
        "upvotes": "38.5k",
        "comments": "1.9k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Entitled resort guest reserved six premium pool loungers with towels at sunrise then vanished for five hours. So I moved them all to lost-and-found",
        "body": "My family saved up for three years to spend a week at a luxury beachfront resort in Cabo. Every single morning at six AM, an entitled guest walked down in his bathrobe, draped designer neon beach towels over six prime oceanfront cabana loungers, and then vanished back to his suite until lunch. The resort had massive printed signs stating that reserving unoccupied chairs was strictly prohibited. On our third afternoon, after watching sixty frustrated families with young toddlers get turned away by an entire row of empty chairs, I took matters into my own hands. I walked over, neatly folded all six designer towels, gathered his abandoned sunscreen bottles and paperback books, and politely turned them into the resort's front desk lost-and-found locker as abandoned property. When he finally strolled down at one PM holding a cocktail, another family was happily building sandcastles in the shade. He spent ninety minutes arguing with security while wearing nothing but swim trunks.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#vacationdrama", "#entitledpeople"]
    },
    {
        "id": "short_83",
        "subreddit": "r/AmItheAsshole",
        "author": "u/SiblingInheritanceRage",
        "time_str": "12 hr. ago",
        "upvotes": "52.3k",
        "comments": "4.1k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for refusing to sell my late grandmother's house to my brother for fifty percent below market value so he could flip it?",
        "body": "When my grandmother passed away last year, she specifically deeded her historic three-bedroom craftsman bungalow directly to me in her will because I had spent four years living with her as her primary full-time caregiver. Last month, my older brother came over with a stack of pre-printed legal documents, demanding I sell the property to his newly registered real estate LLC for two hundred thousand dollars, which is less than half of its current appraised market value. He claimed it was his natural birthright as the oldest son and promised our extended family he would flip it into modern luxury rentals to create generational wealth. When I flatly refused to sign the paperwork, he launched a massive smear campaign across our family group chat, accusing me of financial manipulation and elder abuse. My parents called me selfish, claiming I was destroying our family unity over cold hard cash. I locked the front gate and told them if anyone trespassed, I would press criminal charges. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#familydrama", "#inheritance"]
    },
    {
        "id": "short_84",
        "subreddit": "r/tifu",
        "author": "u/BluetoothAudioNightmare",
        "time_str": "4 hr. ago",
        "upvotes": "61.7k",
        "comments": "3.3k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by accidentally broadcasting an aggressive heavy metal death growl playlist over my dentist's waiting room ceiling speakers",
        "body": "This morning I went into my neighborhood dental clinic for a routine wisdom tooth extraction. I am notoriously terrified of medical dental drills, so my dental surgeon suggested I put on wireless noise-canceling headphones to keep my heart rate down during the procedure. I opened my phone, put my phone on full blast, and cued up an intense Swedish death metal playlist featuring screaming demonic vocals and heavy double-kick blast drums. What I failed to realize was that when I walked through the clinic reception lobby ten minutes earlier, my smartphone had automatically paired to the dental office's smart Bluetooth surround-sound receiver instead of my earbuds. As soon as I hit play, roaring blast beats and guttural screams exploded across eight ceiling speakers in the waiting room at maximum concert volume. Three elderly patients spilled their hot chamomile tea, a toddler screamed in pure terror, and the dental hygienist dropped her sterile tray of titanium instruments. I am currently looking for a new dentist in another county.",
        "tags": ["#shorts", "#reddit", "#tifu", "#cringe", "#awkwardmoments"]
    },
    {
        "id": "short_85",
        "subreddit": "r/maliciouscompliance",
        "author": "u/CoffeeCupAuditor",
        "time_str": "14 hr. ago",
        "upvotes": "36.9k",
        "comments": "2.1k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Boss claimed providing free breakroom coffee filters was 'cutting into regional profit margins.' So we expensed four hundred dollars of artisanal Starbucks",
        "body": "Our regional accounting department generates nearly forty million dollars in annual enterprise revenue. Last month, our newly installed financial controller announced an aggressive cost-cutting austerity campaign to impress corporate executives. His first executive action was confiscating all bulk coffee grounds, sugar packets, and paper coffee filters from our third-floor employee breakroom, sending out an email declaring that morning beverages were an unearned luxury. However, our corporate employment handbook explicitly states under section four that any employee traveling offsite on company business is fully entitled to an eighteen-dollar daily per-diem breakfast refreshment allowance. The very next morning, our entire thirty-person auditing team walked across the boulevard to Starbucks at nine AM sharp, ordered sixty-dollar rounds of quad-shot iced caramel macchiatos, and submitted every single receipt as mandatory offsite team travel expenses. By the end of the business week, our department had billed over three thousand dollars in artisanal espresso. Corporate immediately reinstated our breakroom coffee bar with premium imported beans.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacerevenge", "#corporateculture"]
    },
    {
        "id": "short_86",
        "subreddit": "r/pettyrevenge",
        "author": "u/SpotStealerKarma",
        "time_str": "8 hr. ago",
        "upvotes": "48.2k",
        "comments": "2.4k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Driver zipped into the parking spot I was actively waiting for with my blinker on, so I zip-tied three heavy steel shopping carts to his door handles",
        "body": "It was the Saturday before Thanksgiving at our local wholesale supercenter, and the parking lot was completely gridlocked. I patiently waited with my left turn signal blinking for nearly seven minutes while an elderly couple loaded their groceries into their trunk. Just as they pulled out of the space, an aggressive driver in a modified sports coupe whipped around the corner from the opposite lane, cut directly in front of my hood, and aggressively stole the spot. When I rolled down my passenger window to object, he smirked, flipped me off with both hands, and vanished into the store. Luckily, I am a commercial HVAC contractor and keep two bags of industrial five-hundred-pound tensile-strength nylon zip ties in my truck bed. I gathered three heavy steel commercial flatbed shopping carts, wheeled them flush against his driver door, and secured them directly through his custom chrome door handles with eight thick industrial zip ties. He had to crawl through his hatchback in the rain.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#instantkarma", "#roadrage"]
    },
    {
        "id": "short_87",
        "subreddit": "r/AmItheAsshole",
        "author": "u/WeddingPlusOneWar",
        "time_str": "15 hr. ago",
        "upvotes": "41.5k",
        "comments": "3.7k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for uninviting my sister from my wedding after she demanded I pay for her luxury hair extensions and designer bridesmaids shoes?",
        "body": "My fiancé and I are paying for our entire sixty-person wedding completely out of our own personal savings. When I asked my younger sister to be my maid of honor, she immediately handed me an itemized spreadsheet totaling over two thousand dollars. The budget included eight-hundred-dollar human hair extensions, custom Italian stilettos, professional spray tanning sessions, and a designer skincare kit. She claimed that because she was standing next to me at the altar, it was my legal obligation as the bride to finance her aesthetic appearance so she wouldn't look impoverished in our professional wedding album. When I gently told her our modest floral budget couldn't accommodate personal styling requests, she threw a massive tantrum, telling our parents I was treating her like an unwanted second-class citizen. My mother demanded I take out a personal loan to keep the peace. Instead, I replaced her with my college roommate and hired armed venue security to check IDs at the front door. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#bridezilla", "#weddingdrama"]
    },
    {
        "id": "short_88",
        "subreddit": "r/tifu",
        "author": "u/SpeechToTextFail99",
        "time_str": "3 hr. ago",
        "upvotes": "54.8k",
        "comments": "2.9k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by accidentally dictating my spicy taco dinner order into my company's automated executive quarterly report draft",
        "body": "Yesterday afternoon I was burning the midnight oil trying to finalize our firm's third-quarter executive board presentation. My wrists were killing me from typing financial spreadsheets for twelve hours straight, so I enabled the automated speech-to-text transcription dictation feature on my laptop. Right as I was drafting the concluding summary slide regarding our fiscal fourth-quarter market projections, my roommate burst into my home office to ask what I wanted from our local authentic Mexican drive-thru restaurant. Without remembering to toggle the voice dictation microphone off, I passionately yelled: 'Get me four extra-greasy carnitas tacos, double hot habanero salsa, extra refried beans, and if you forget the pickled jalapenos again I will physically weep in the bathroom.' Ten minutes later, I hit export and automatically blasted the unreviewed PDF document to seventy-four corporate executives, senior partners, and board members across five regional corporate branch offices. My managing partner replied forty seconds later asking if refried beans would enhance our third-quarter dividend yield.",
        "tags": ["#shorts", "#reddit", "#tifu", "#workplacehumor", "#epicfail"]
    },
    {
        "id": "short_89",
        "subreddit": "r/maliciouscompliance",
        "author": "u/BathroomLogLegend",
        "time_str": "10 hr. ago",
        "upvotes": "49.1k",
        "comments": "3.1k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Call center manager timed my restroom visits down to the single second. So I documented ninety pages of clinical digestive symptoms",
        "body": "I work technical phone support for a major national telecommunications ISP provider. Our department hired a micromanaging shift supervisor who decided our team's average handle time was suffering due to what he called 'unproductive biological downtime.' He instituted an authoritarian attendance rule mandating that anytime an employee unhooked their headset to visit the restroom, they had to log a physical paper timestamp ticket detailing the exact second they departed and returned, along with a written medical explanation for any absence exceeding three minutes. I have medically documented chronic irritable bowel syndrome. Starting Monday morning, every time I stepped away from my cubicle desk, I filled out the official incident log with excruciatingly detailed anatomical descriptions, documenting gastrointestinal transit velocities and gastric distress symptoms in graphic clinical terminology. On Friday afternoon, I ceremoniously dropped forty-five comprehensive medical logs onto his glass desk in front of human resources. By Monday morning, the policy was officially rescinded with a formal corporate apology.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#badbosses", "#workplacedrama"]
    },
    {
        "id": "short_90",
        "subreddit": "r/pettyrevenge",
        "author": "u/HOALawnNinja",
        "time_str": "7 hr. ago",
        "upvotes": "43.7k",
        "comments": "2.2k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "HOA president measured my lawn grass with a plastic ruler and fined me fifty dollars. So I planted seventy native wildflower pollinator species",
        "body": "My suburban subdivision is governed by an overzealous homeowner association president who walks the neighborhood every Tuesday morning armed with a digital laser level and an acrylic measuring ruler. Last month, while I was recovering from emergency appendix surgery, he slipped a fifty-dollar municipal fine notice into my mailbox because my front Bermuda grass blades were measuring three-eighths of an inch above the mandated community aesthetic limit. When I tried explaining my medical condition, he sneered that personal physical health was no legal excuse for property degradation. What he failed to realize is that our state legislature recently passed a comprehensive environmental protection statute that explicitly prohibits homeowner associations from regulating native pollinator sanctuaries. The following weekend, I hired an ecological landscaping crew to completely excavate my front turf and plant seventy native bee-friendly wildflower species, milkweed patches, and certified butterfly preservation habitats. The HOA president can now do nothing while sixty varieties of native bees buzz outside his window.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#hoadrama", "#suburbanlife"]
    },
    {
        "id": "short_91",
        "subreddit": "r/AmItheAsshole",
        "author": "u/FlightSeatReclinerWar",
        "time_str": "13 hr. ago",
        "upvotes": "39.4k",
        "comments": "3.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for refusing to give up my paid extra-legroom airplane seat to an influencer who claimed she needed it to film content?",
        "body": "I am six-foot-five and have severe chronic lower lumbar nerve pain, so whenever I fly commercial airlines, I always pay sixty dollars extra weeks in advance to reserve the exit row with expanded legroom. On a recent five-hour flight from Chicago to Seattle, an aspiring travel influencer boarded the aircraft during final boarding, walked directly up to my row, and politely commanded that I swap seats with her so she could film an aesthetic sunset TikTok video. Her assigned seat was a middle seat in the absolute last row of the plane right next to the lavatories. When I politely declined and showed her my boarding pass, she threw an absolute fit, loudly announcing to the entire cabin that I was an unchivalrous misogynist who was intentionally sabotaging a young creator's professional media career. The flight attendant came over, verified my ticket, and told her to sit down immediately. Half the passengers applauded, but her boyfriend glared at me for five hours. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#airplanedrama", "#entitledpeople"]
    },
    {
        "id": "short_92",
        "subreddit": "r/tifu",
        "author": "u/LawnMowerDisaster99",
        "time_str": "5 hr. ago",
        "upvotes": "58.1k",
        "comments": "2.7k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by accidentally spraying liquid iron lawn fertilizer all over my neighbor's brand-new white luxury SUV",
        "body": "Yesterday morning I decided to tackle our backyard lawn care maintenance like an ambitious suburban homeowner. My grass was looking yellow and malnourished, so I purchased a commercial-grade high-pressure hose-end sprayer and filled the canister with concentrated liquid chelated iron fertilizer to give my turf a deep emerald green tint. What I completely neglected to factor into my scientific equation was that our local meteorological weather station had issued a twenty-five-mile-per-hour sustained wind advisory. As soon as I squeezed the trigger, a violent gust of crosswind caught the dark reddish-brown iron aerosol mist, lifting it directly over our six-foot cedar fence and coating my neighbor's spotless, freshly detailed white Range Rover with thousands of rusty orange droplets. By the time I noticed, the hot noon sun had baked the chemical iron spray directly into his white clear-coat paint, creating permanent industrial rust spots. My homeowner insurance deductible is currently crying and my neighbor has not spoken to me in twenty-four hours.",
        "tags": ["#shorts", "#reddit", "#tifu", "#neighborhooddrama", "#instantregret"]
    },
    {
        "id": "short_93",
        "subreddit": "r/maliciouscompliance",
        "author": "u/CustomerServiceSaint",
        "time_str": "11 hr. ago",
        "upvotes": "46.3k",
        "comments": "2.3k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Customer screamed that our return policy 'strictly guarantees cash refunds without exception.' So I refunded his three-hundred-dollar purchase in nickels",
        "body": "I manage a high-end commercial hardware supply store in downtown Dallas. On a busy Saturday afternoon, an arrogant customer marched up to our customer service desk, slammed a commercial power tool set onto the glass counter, and demanded an immediate cash refund. Our store policy clearly states that any returns without an original physical receipt can only be issued as store credit or merchandise exchange. The customer turned red in the face, pounded his fists on the counter, and screamed at the top of his lungs: 'The customer is always right, and your website guarantees cash on demand! Give me my cash right now or I will tear this store apart!' I calmly smiled and told him I would be delighted to honor his cash request. I walked into our back vault, retrieved six heavy industrial cloth bags containing six thousand unrolled five-cent nickels totaling three hundred dollars, and dumped seventy-five pounds of loose metal coins across his counter. He spent thirty minutes bagging loose coins into his pockets.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#retailhell", "#instantkarma"]
    },
    {
        "id": "short_94",
        "subreddit": "r/pettyrevenge",
        "author": "u/OfficeLunchVindicator",
        "time_str": "6 hr. ago",
        "upvotes": "53.6k",
        "comments": "3.5k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Coworker stole my labeled insulated thermos every single morning for his personal protein shakes, so I replaced the milk with vinegar",
        "body": "I work in a collaborative open-plan marketing agency where our shared employee refrigerator is treated like a public buffet. For three consecutive weeks, an arrogant sales executive kept grabbing my high-end insulated stainless-steel shaker bottle, using it to mix his strawberry whey protein powder, and leaving it unwashed in the sink. I left polite sticky notes, spoke to our office office manager, and even labeled my bottle with permanent industrial marker, but he just laughed and claimed that kitchenware in communal fridges was fair game. On Thursday morning, I prepared a special shaker bottle. I mixed two scoops of chalky vanilla protein powder with eight ounces of white distilled vinegar, a tablespoon of fish sauce, and three drops of concentrated garlic extract. At ten-thirty AM, I watched from behind my dual monitors as he confidently unscrewed the lid and took an enormous gulp. He gagged so violently he projectile-coughed across his glass whiteboard. He has brought his own disposable paper cups to work ever since.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#workplacejustice", "#officepolitics"]
    },
    {
        "id": "short_95",
        "subreddit": "r/AmItheAsshole",
        "author": "u/AirbnbCleaningHostRage",
        "time_str": "16 hr. ago",
        "upvotes": "47.8k",
        "comments": "4.6k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for leaving a scathing one-star review after an Airbnb host charged a three-hundred-dollar cleaning fee and demanded I clean his gutters?",
        "body": "My partner and I booked a mountain cabin in Colorado for a quiet weekend getaway to celebrate our fifth anniversary. When we arrived, the property was picturesque, but thirty minutes before our morning checkout, the host sent an automated checklist message outlining our mandatory tenant departure chores. The list required us to strip all linens, scrub the bathrooms, take all trash five miles down the mountain to the county dump, vacuum the carpets, and climb a twelve-foot aluminum ladder to clear pine needles out of the roof gutters. When I checked our initial reservation billing statement, we had already paid an mandatory upfront three-hundred-and-fifty-dollar professional cleaning fee. We washed our breakfast dishes, took out the kitchen trash bag, and left the cabin without touching the gutters or the ladder. The host immediately left a scathing guest review accusing us of property vandalism and attempted to charge my credit card an extra two-hundred-dollar penalty. I posted photos of his checklist online and filed a dispute with Airbnb support. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#airbnbhorrorstory", "#vacationdrama"]
    },
    {
        "id": "short_96",
        "subreddit": "r/tifu",
        "author": "u/ZoomCameraBlunder99",
        "time_str": "4 hr. ago",
        "upvotes": "63.2k",
        "comments": "3.8k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by accidentally wearing an inflatable dinosaur costume during a mandatory Zoom meeting with our corporate CEO",
        "body": "Yesterday was my six-year-old nephew's birthday party, and I promised my sister I would dress up in a giant inflatable green Tyrannosaurus Rex suit to surprise the kids in the backyard. Right as the party was wrapping up, my phone buzzed with an urgent high-priority calendar notification: our company's corporate chief executive officer had called an emergency all-hands video conference to announce our annual quarterly restructuring plans. Panicking because I was already two minutes late, I bolted into my home office, fired up my laptop, and clicked the join meeting link while still completely encased inside the seven-foot inflatable reptilian suit with the whirring battery-powered fan running at full blast. My webcam automatically snapped on with my camera active in high definition. The entire executive board fell dead silent as a seven-foot plastic dinosaur blinked on screen, took up the entire video grid, and let out a faint squeaking whirring fan noise. The CEO stared directly into my camera lens and asked if our division was experiencing operational inflation.",
        "tags": ["#shorts", "#reddit", "#tifu", "#workfromhome", "#epicfail"]
    },
    {
        "id": "short_97",
        "subreddit": "r/maliciouscompliance",
        "author": "u/OvertimeChampion99",
        "time_str": "12 hr. ago",
        "upvotes": "42.7k",
        "comments": "2.5k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Manager mandated that all project status updates 'must be submitted in handwritten triplicate paper forms.' So I spent twenty hours a week writing by hand",
        "body": "I work as a senior quality control inspector at a commercial manufacturing plant. Our newly appointed operations supervisor decided that modern digital enterprise software was making employees lazy and unaccountable. He instituted an archaic administrative edict requiring every single safety inspection, equipment audit, and defect status report to be submitted in physical, handwritten triplicate paper forms using carbon copy paper. Furthermore, our collective bargaining union contract clearly stipulates that all documentation must be completed on site during paid shift hours. Instead of logging safety checks in thirty seconds on my company tablet, I sat at my wooden desk for four hours every single afternoon, slowly and meticulously drafting three identical physical handwritten pages for every single assembly line bolt. By the end of the month, my production throughput had plummeted by sixty percent, while my overtime hours doubled. When corporate questioned why inspection costs had spiked by fifteen thousand dollars, I showed them his signed memo. The supervisor was transferred to another facility.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#pettycompliance", "#workplacerevenge"]
    },
    {
        "id": "short_98",
        "subreddit": "r/pettyrevenge",
        "author": "u/SprinklerJustice",
        "time_str": "7 hr. ago",
        "upvotes": "51.8k",
        "comments": "2.6k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Neighbor kept letting his giant unleashed dog use my manicured flower bed as a personal toilet, so I installed high-pressure motion-activated sprinklers",
        "body": "I spend nearly ten hours every weekend maintaining our front yard landscaping, planting prize-winning imported roses and manicuring fresh dark mulch. My next-door neighbor has a massive ninety-pound German Shepherd that he repeatedly lets out without a leash every single morning at six-thirty. The dog immediately sprinted across my property, dug holes in my flower beds, and left massive deposits directly on my blooming petunias. When I politely asked him to keep his pet on a leash, he waved his hand dismissively and told me that dogs naturally belong outdoors and that my flowers made excellent organic fertilizer. That afternoon, I purchased two commercial high-pressure motion-activated animal deterrent impact sprinklers and hooked them up to our culinary water spigot at ninety pounds per square inch of pressure. The next morning, as he casually stood on my sidewalk checking his smartphone, the motion sensor tripped, blasting him and his dog with an icy, deafening jet of high-pressure well water. He now crosses the street whenever he walks his dog.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#neighborwars", "#instantkarma"]
    },
    {
        "id": "short_99",
        "subreddit": "r/AmItheAsshole",
        "author": "u/HolidayDinnerFeud",
        "time_str": "15 hr. ago",
        "upvotes": "45.2k",
        "comments": "3.9k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for walking out of Thanksgiving dinner after my mother-in-law handed everyone an itemized bill for thirty-five dollars a plate?",
        "body": "Every year our extended family takes turns hosting Thanksgiving holiday dinner. This year, my mother-in-law insisted on hosting at her newly remodeled suburban residence, promising a traditional home-cooked feast with roasted turkey and all the seasonal trimmings. My husband and I drove four hours in holiday traffic, brought three bottles of premium imported wine, and contributed two homemade Dutch apple pies. Right as everyone finished dessert, she tapped her crystal glass with a spoon and handed every adult at the table a laminated invoice totaling thirty-five dollars per plate, complete with a QR code linked directly to her digital payment account. She announced that hosting was an expensive burden and that successful families share operational expenses. When my husband and I quietly packed our leftovers, gathered our coats, and walked out the front door without scanning her code, she began sobbing loudly, telling the rest of the family we were ungrateful freeloaders who ruined Thanksgiving. My brother-in-law texted calling me cheap. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#holidaydrama", "#familyfeud"]
    },
    {
        "id": "short_100",
        "subreddit": "r/tifu",
        "author": "u/SupermarketPagingFiasco",
        "time_str": "2 hr. ago",
        "upvotes": "67.4k",
        "comments": "4.5k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by accidentally activating the supermarket public address intercom while passionately singing along to my wireless earbuds",
        "body": "Yesterday afternoon I was shopping at our local mega-grocery store in the bulk cereal aisle. I was wearing my noise-canceling wireless earbuds and listening to my favorite nineties pop-rock power ballad at full volume. I was completely lost in the musical zone, happily air-guitaring and belting out the high falsetto chorus notes with my eyes closed. What I did not realize was that as I reached for a box of honey oat clusters on the top shelf, my heavy winter jacket sleeve caught the dangling curly telephone handset of the supermarket's emergency storewide public address paging system, unhooking it from the wall bracket and flipping the live broadcast switch on. For nearly three full minutes, my breathless, off-key, high-pitched shrieking was blasted across forty-eight ceiling horn speakers throughout the entire sixty-thousand-square-foot facility. Shoppers in the deli aisle froze in stunned confusion, cashiers doubled over laughing, and the store manager had to physically walk over and gently tap my shoulder. I abandoned my cart and sprinted to my car.",
        "tags": ["#shorts", "#reddit", "#tifu", "#embarrassingmoments", "#publicfail"]
    }
]

def build_batch5():
    slots = generate_slots("2026-10-25", 5)
    for i, story in enumerate(stories_b5):
        slot = slots[i]
        story["scheduled_slot"] = f"Day {slot['day_index']} - {slot['yt_time']}"
        story["schedule"] = slot
        story["related_vol"] = slot["related_vol"]
        
    out_file = Path("toolkit/batch_stories_batch5_20.json")
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(stories_b5, f, indent=2)
    print(f"🎉 Successfully built Batch 5 with {len(stories_b5)} stories: {out_file}")

if __name__ == "__main__":
    build_batch5()
