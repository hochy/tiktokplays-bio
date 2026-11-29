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
    print(f"🎉 Generated Batch {batch_num} with {len(stories_raw)} stories ({out_file})")

# Batch 6: short_101 to short_120 (Nov 1 - Nov 7, 2026)
b6_data = [
    {
        "id": "short_101",
        "subreddit": "r/maliciouscompliance",
        "author": "u/KeycardPolice",
        "time_str": "5 hr. ago",
        "upvotes": "46.2k",
        "comments": "2.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Security manager told me 'Never let anyone through the lobby turnstile without physical ID badge, even if you know them.' So I locked out the CEO",
        "body": "I worked corporate facilities reception at a major biotech pharmaceutical campus in Boston. Our newly hired building security manager instituted an uncompromising access policy: under zero exceptions was any employee permitted through the lobby turnstile without their physical RFID credentials. He explicitly told me that even if I recognized an executive personally, failing to demand an ID badge would result in immediate disciplinary suspension. The very next rainy Tuesday morning, our corporate Chief Executive Officer arrived at eight-forty-five AM accompanied by a delegation of international venture capital investors. He had accidentally left his leather briefcase containing his wallet and building badge inside his limousine. When he attempted to breeze past the security gate, I stepped directly in front of the scanner and politely informed him he was denied entry without physical credentials or a government passport. He screamed that he signed my paychecks, but I showed him the manager's signed policy memo. He had to wait in the damp vestibule for forty-five minutes while his assistant drove back in traffic. The security manager was let go by noon.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#corporatekarma", "#workplacedrama"]
    },
    {
        "id": "short_102",
        "subreddit": "r/pettyrevenge",
        "author": "u/LeafBlowerVindicator",
        "time_str": "8 hr. ago",
        "upvotes": "39.1k",
        "comments": "2.2k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Neighbor repeatedly blew his wet yard leaves directly across my clean driveway at 6 AM on Saturdays, so I purchased an industrial barn fan",
        "body": "My retired next-door neighbor spends six hours every Saturday morning operating a loud two-stroke commercial backpack leaf blower. Instead of raking or bagging his fallen oak foliage, he made a weekly routine of aggressively blasting hundreds of pounds of damp brown leaves directly across our property line, completely burying my freshly swept concrete driveway and garden beds. When I politely asked him to angle his blower nozzle toward his own compost pile, he scoffed and told me wind patterns were an act of God. The following Friday, I rented a four-foot commercial high-velocity livestock drum fan from our local agricultural supply depot, rolled it out to my property boundary, and plugged it into my garage twenty-amp outlet. At six-fifteen AM, right as he revved his blower engine and started blasting leaves toward my car, I flipped the drum fan to maximum hurricane speed. The sixty-mile-per-hour headwind caught every single leaf, sending a massive cloud of damp mud and wet foliage slamming directly back into his open garage and patio furniture. He rakes with a plastic broom now.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#neighborwars", "#instantkarma"]
    },
    {
        "id": "short_103",
        "subreddit": "r/AmItheAsshole",
        "author": "u/WeddingPlusOneDrama99",
        "time_str": "11 hr. ago",
        "upvotes": "51.4k",
        "comments": "4.2k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for refusing to give up my paid vacation days to a coworker because 'she has children and I am single'?",
        "body": "I have worked as a clinical pediatric pharmacist at our county hospital network for six years. Because our department requires twenty-four-seven staffing, holiday scheduling operates on a strict seniority-based bidding lottery submitted nine months in advance. Back in February, I successfully secured Christmas Eve through New Year's Day off so I could travel abroad to visit my elderly grandparents in Norway. Last week, a coworker who joined our department eight months ago marched into our staff breakroom and demanded I trade my holiday shifts with her. She argued that because she had two elementary school children, it was socially unethical for a childless single person to take Christmas off while a mother worked. When I politely declined, she burst into tears and filed a formal grievance with human resources, claiming I was creating a hostile work environment for working parents. Half of our department has stopped speaking to me, calling me heartless. I told my supervisor that my personal family relationships are just as valid as anyone else's. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#workplacedrama", "#familyfirst"]
    },
    {
        "id": "short_104",
        "subreddit": "r/tifu",
        "author": "u/CarWashMoonroofFiasco",
        "time_str": "4 hr. ago",
        "upvotes": "64.8k",
        "comments": "3.5k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by accidentally venting my car panoramic moonroof right before entering an automated industrial soft-touch car wash",
        "body": "Yesterday afternoon I decided to treat my vehicle to the executive deluxe package at our local high-pressure automated touchless car wash. As I pulled onto the conveyor track, the interior of my car felt a little humid, so I reached up to toggle the cabin air circulation button on my center console. What I actually pressed in my distracted state was the overhead power switch that opens the panoramic glass moonroof into tilt-ventilation mode. The mechanical roller wheels pulled my vehicle into the dark tunnel, and the automated sensors engaged. Before I could process what was happening, four heavy industrial oscillating spray nozzles blasted fifty gallons of pressurized soapy hot chemical water and neon pink tri-color wax directly through the tilted roof gap. It was like sitting directly underneath Niagara Falls with strawberry detergent. My leather upholstery, dashboard touchscreen, and wool suit were completely drenched in hot foaming suds. I had to sit there for four terrifying minutes while giant foam scrubbers wiped my soaked face. My car currently smells like a tropical carnauba bubble bath.",
        "tags": ["#shorts", "#reddit", "#tifu", "#instantregret", "#epicfail"]
    },
    {
        "id": "short_105",
        "subreddit": "r/maliciouscompliance",
        "author": "u/UniformStitchStrict",
        "time_str": "13 hr. ago",
        "upvotes": "43.8k",
        "comments": "2.1k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Manager wrote me up because my socks had a tiny logo, citing our 'one hundred percent solid black footwear rule.' So I wore black gothic knee-high combat boots",
        "body": "I work front desk guest services at an upscale boutique hotel downtown. Our general manager is infamous for pacing our lobby with a clipboard, inspecting employee appearances down to the millimeter. Last month, he gave me a formal written disciplinary citation because my black dress socks featured a tiny embroidered gray swoosh logo measuring half an inch above my ankle. He pointed to section three of our employee grooming handbook, which states that all guest-facing personnel must wear 'one hundred percent solid black, unbranded, formal footwear.' I decided to follow his instructions to the absolute literal letter. I went home and dusted off a pair of solid black, eighteen-eyelet, knee-high industrial steel-toe gothic combat boots with zero logos or markings. When I marched behind the marble front desk the next afternoon, my manager gasped in horror. He called human resources to fire me on the spot, but HR reviewed our corporate manual and confirmed my footwear was completely unbranded and solid black. The manager had to rewrite the entire company handbook.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacerevenge", "#badbosses"]
    },
    {
        "id": "short_106",
        "subreddit": "r/pettyrevenge",
        "author": "u/TailgateBrakeKarma",
        "time_str": "7 hr. ago",
        "upvotes": "48.9k",
        "comments": "2.4k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Aggressive pickup truck driver tailgated me six inches from my bumper with his high beams on, so I washed my windshield for twelve miles",
        "body": "I was driving home on a two-lane winding country highway late on a rainy Tuesday evening. The speed limit was fifty-five miles per hour, and I was cruising comfortably at fifty-seven. Out of nowhere, a massive lifted pickup truck zoomed up behind me, riding so close to my rear bumper that I couldn't even see his headlights in my rearview mirror. Instead of passing me in the clear oncoming lane, he flipped on his aftermarket LED light bar, completely blinding me with ten thousand lumens of glare. Luckily, my vintage station wagon is equipped with high-pressure dual rear windshield washer fluid spray nozzles that shoot slightly upward and backward. Every thirty seconds, I tapped my washer stalk, sending a fine mist of blue solvent spray flying over my roof and directly onto his windshield. Because it was freezing outside, the blue fluid instantly smeared with road grime on his windshield, forcing him to repeatedly wipe his glass. He finally got frustrated, slowed down, and dropped back two hundred yards.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#roadrage", "#instantkarma"]
    },
    {
        "id": "short_107",
        "subreddit": "r/AmItheAsshole",
        "author": "u/FamilyBabysitAudit",
        "time_str": "15 hr. ago",
        "upvotes": "42.1k",
        "comments": "3.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for charging my sister fifty dollars an hour to watch her three toddlers after she claimed babysitting wasn't real work?",
        "body": "I am a certified pediatric nurse and work thirty-six hours a week at our children's hospital. For two years, my older sister treated my days off like her complimentary on-demand childcare agency, repeatedly dropping off her three energetic toddlers under age five without warning so she could attend gym classes and brunch. Whenever I gently asked if she could contribute to groceries or pay a modest babysitting fee, she laughed in my face and told me that entertaining family members was fun leisure, not real labor. Last month, her regular daycare closed unexpectedly for emergency plumbing repairs on the exact day she had an important real estate licensing exam. She called me in a panic begging me to watch all three kids for six hours. I calmly replied that my private emergency pediatric childcare rate was fifty dollars an hour, cash upfront, or she could find another sitter. She screamed that I was exploiting family during a crisis and our mother called me greedy. I refused to open my door until she sent three hundred dollars on Venmo. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#familyfeud", "#entitledparents"]
    },
    {
        "id": "short_108",
        "subreddit": "r/tifu",
        "author": "u/SmartThermostatDisaster",
        "time_str": "3 hr. ago",
        "upvotes": "59.3k",
        "comments": "2.9k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by accidentally programming my smart home thermostat to ninety-five degrees while leaving for a two-week Caribbean cruise",
        "body": "Two weeks ago my spouse and I departed for an all-inclusive cruise throughout the eastern Caribbean. Before heading to the airport, I opened our smart home automation app to set our central air conditioning system to vacation mode so we wouldn't waste electricity cooling an empty house. In my rushed morning packing frenzy, I accidentally adjusted the emergency winter heat setpoint instead of the cooling threshold, programming our gas furnace to maintain an internal ambient temperature of ninety-five degrees Fahrenheit. While we were sipping fruity drinks on a catamaran in Saint Thomas, our industrial furnace ran continuously for fourteen days straight. When we opened our front door yesterday, a wave of sweltering desert heat hit us like an open pizza oven. All of our wax candles had melted into puddles across the hardwood floors, our indoor potted houseplants were turned to crisps, and our municipal natural gas bill was over eleven hundred dollars. Our home currently feels like a biological terrarium.",
        "tags": ["#shorts", "#reddit", "#tifu", "#smarthomefail", "#epicfail"]
    },
    {
        "id": "short_109",
        "subreddit": "r/maliciouscompliance",
        "author": "u/SoftwareSprintRebel",
        "time_str": "10 hr. ago",
        "upvotes": "47.5k",
        "comments": "2.6k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Agile coach declared that 'any task taking longer than four hours must be broken into separate Jira tickets.' So I created two hundred tickets for one button",
        "body": "I work as a senior backend software engineer for a financial enterprise tech corporation. Our management hired an outside agile scrum consultant who decided our engineering velocity was dragging because our technical tickets were too complex. During our Monday sprint kickoff meeting, he announced a draconian decree: any engineering task estimated to take longer than four hours must be decomposed into granular individual tickets, and no code could be committed without a corresponding ticket ID. I was assigned to implement a single database authentication submit button on our web portal, an architectural task that typically takes about three days of full-stack testing. Complying with his methodology, I spent my entire Tuesday drafting two hundred separate Jira tickets. I created individual tickets for importing CSS files, creating button shadow borders, writing unit tests for hover animations, and verifying cursor pointer clicks. By Wednesday afternoon, our sprint burndown chart looked like a nuclear explosion. The agile consultant spent three days reviewing tickets before corporate quietly terminated his contract.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#developerlife", "#corporatehumor"]
    },
    {
        "id": "short_110",
        "subreddit": "r/pettyrevenge",
        "author": "u/GymLockerBanditJustice",
        "time_str": "6 hr. ago",
        "upvotes": "52.1k",
        "comments": "3.1k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Gym member kept using three lockers simultaneously to store his clothes, gym bag, and business suit. So I put padlocks on all of them",
        "body": "Our downtown fitness club gets severely crowded during the five-to-seven PM post-work rush, and open day-use lockers are notoriously scarce. For over a month, an entitled financial broker made a habit of claiming three adjacent lockers in the locker room. He put his sneakers and sweaty gym clothes in one locker, hung his designer suit in a second, and placed his leather briefcase in a third, leaving them completely unpadlocked so nobody else could use the row. When several members asked him to consolidate his belongings into a single locker, he scoffed and told us that expensive wool suits require adequate breathing space. The next evening, I brought three heavy-duty combination brass padlocks from home. While he was out on the gym floor taking vanity mirror selfies, I snapped a padlock onto all three of his locker latches, scrambled the dials, and tossed the key into our local recycling bin. He had to wait until closing time for facilities maintenance to bring out an electric angle grinder.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#instantkarma", "#gymdrama"]
    },
    {
        "id": "short_111",
        "subreddit": "r/AmItheAsshole",
        "author": "u/RestaurantTippingWar",
        "time_str": "14 hr. ago",
        "upvotes": "44.6k",
        "comments": "4.3k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for tipping zero dollars after a bistro added an automatic twenty-five percent service charge, an employee wellness fee, and an administrative fee?",
        "body": "Last Friday evening my wife and I celebrated our wedding anniversary at a trendy contemporary Italian bistro downtown. The food was delicious, but when our server presented our final guest check, the total was nearly double what we anticipated. Below our food and beverage subtotal, the restaurant had added an mandatory twenty-five percent kitchen service fee, a four percent employee wellness healthcare surcharge, and a three-dollar digital transaction processing fee. At the very bottom of the credit card receipt, there was still an empty gratuity line suggesting additional tips starting at twenty percent. When I asked our server if the mandatory twenty-five percent service charge went directly to front-of-house staff, she nervously admitted that management kept seventy percent of it to cover general restaurant overhead. I crossed out the tip line, wrote zero dollars, and paid the exact printed total. The restaurant floor manager followed us out to the sidewalk, loudly confronting us for being ungenerous diners. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#restaurantdrama", "#tippingculture"]
    },
    {
        "id": "short_112",
        "subreddit": "r/tifu",
        "author": "u/RobotVacuumCatChaos",
        "time_str": "4 hr. ago",
        "upvotes": "66.3k",
        "comments": "3.7k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by scheduling my automated robotic vacuum to clean at 3 AM right after my indoor cat knocked over a gallon of olive oil",
        "body": "Two nights ago my rescue tabby cat got into the pantry while I was sound asleep and managed to knock a glass gallon jug of extra virgin Spanish olive oil off the bottom shelf, shattering it across our kitchen hardwood floors. What made this unfortunate incident an absolute biological nightmare was that my smart robot vacuum was programmed on an automated schedule to sweep our downstairs living areas at three AM sharp. The robotic vacuum dutifully rolled out of its charging dock, encountered the enormous lake of oil, and spent two uninterrupted hours spreading slippery cooking grease in perfect geometric overlapping zig-zag lines across fifteen hundred square feet of hardwood floors, designer wool rugs, and plush carpeting. When I stepped out of bed at six AM, my bare feet hit the floor like an ice skater on a frozen pond. I slid twelve feet across our kitchen, slammed into the refrigerator, and bruised my tailbone. My living room looked like an oil slick.",
        "tags": ["#shorts", "#reddit", "#tifu", "#catsoftiktok", "#epicfail"]
    },
    {
        "id": "short_113",
        "subreddit": "r/maliciouscompliance",
        "author": "u/PrintLimitHero",
        "time_str": "9 hr. ago",
        "upvotes": "41.9k",
        "comments": "2.3k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "School administrator restricted teachers to twenty printed copies per week to 'save paper.' So I projected forty pages of handwritten notes on the whiteboard",
        "body": "I teach advanced placement United States history at a large public high school with over two thousand students. Our newly appointed vice principal decided the fastest way to balance our school district's operating budget was to impose a strict hard cap of twenty printed pages per teacher per week. For an instructor teaching five classes of thirty-two students, twenty pages is mathematically useless for examinations and study guides. When our faculty senate pushed back, she condescendingly told us to 'leverage modern visual classroom pedagogical resources.' The very next morning, instead of handing out printed test review packets, I brought in high-intensity colored dry-erase markers and spent sixty minutes transcribing eight thousand words of dense historical analysis directly onto the whiteboard in microscopic handwriting. I told my students that per administrative policy, they were required to copy every single syllable into their notebooks before the bell rang. By Wednesday, dozens of furious parents were calling the school board complaining of acute wrist cramps. The print restriction was abolished by Friday.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#teachersoftiktok", "#schoolhumor"]
    },
    {
        "id": "short_114",
        "subreddit": "r/pettyrevenge",
        "author": "u/CinemaPhoneSilencer",
        "time_str": "8 hr. ago",
        "upvotes": "49.7k",
        "comments": "2.5k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Movie theater patron refused to turn down her blinding phone screen during a film, so I held my oversized bucket of popcorn directly over her shoulder",
        "body": "I paid twenty-two dollars to see an IMAX screening of a newly released sci-fi blockbuster on opening night. Five minutes after the movie began, the woman sitting directly in the row in front of me pulled out an enormous tablet-sized smartphone with her screen brightness set to maximum blinding white light. She proceeded to casually scroll through TikTok fashion hauls and respond to group chats with loud keyboard clicking sounds enabled. When three different patrons politely asked her to put her screen away, she snapped that she had a right to multitask and that if we didn't like it, we could move to another seat. I am six-foot-four and was holding our theater's oversized jumbo refillable popcorn tub. I casually rested my arms on the back of her headrest, holding the bottom of my popcorn bucket two inches above her phone screen, completely blocking her view of her display. Every time she moved her hands, the popcorn tub followed. She gave up after five minutes and shoved her phone into her purse.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#movietheater", "#instantjustice"]
    },
    {
        "id": "short_115",
        "subreddit": "r/AmItheAsshole",
        "author": "u/DogParkEntitlementWar",
        "time_str": "12 hr. ago",
        "upvotes": "45.8k",
        "comments": "3.9k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for banning a woman from bringing her purebred show cat on a leash into our fenced-in public dog park?",
        "body": "I volunteer on our neighborhood municipal municipal park advisory committee. Our local public park features a designated double-gated, fenced-in off-leash dog run specifically built for dogs to sprint and socialize safely. Last Saturday morning, while nearly twenty large dogs were happily chasing tennis balls, a woman walked through the safety gates holding a fluffy white Persian show cat on a thin retractable harness leash. Within thirty seconds, five energetic golden retrievers and a German Shepherd caught scent of the cat and charged over in pure excitement. The cat hissed violently, scratched a puppy across the nose, and scrambled up a chain-link fence post while the owner began screaming hysterically that everyone's dogs were aggressive monsters that needed to be euthanized. As committee chair, I stepped in and politely told her that bringing a cat into a designated off-leash canine exercise enclosure was reckless endangerment and instructed her to leave immediately. She filed an official harassment complaint with the city council. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#dogparkdrama", "#entitledpeople"]
    },
    {
        "id": "short_116",
        "subreddit": "r/tifu",
        "author": "u/WaxStripArmpitDisaster",
        "time_str": "3 hr. ago",
        "upvotes": "68.2k",
        "comments": "4.1k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by trying to save twenty dollars by using professional-grade industrial salon body wax on my own beard",
        "body": "Yesterday afternoon I had a sudden burst of misguided grooming confidence. I wanted to clean up my neck beard line before a formal dinner party, but our local barbershop was fully booked for the weekend. I found a canister of high-strength industrial hot body wax in my bathroom cabinet that my roommate had left behind. Instead of testing a tiny patch, I generously slathered three thick coats of molten blue resin wax across my entire jawline, chin, and upper neck. What the instruction manual clearly warned was that coarse facial hair roots are anchored three times deeper than leg hair. When the wax hardened into an immovable solid acrylic helmet, I grasped the edge and gave it an energetic pull. The pain was so sharp my vision went completely black for two seconds, and exactly four hairs came out. The rest of the solid hardened wax was permanently cemented into my beard. I had to spend two hours in an emergency urgent care clinic having medical solvent applied while three nurses snickered.",
        "tags": ["#shorts", "#reddit", "#tifu", "#groomingfail", "#instantregret"]
    },
    {
        "id": "short_117",
        "subreddit": "r/maliciouscompliance",
        "author": "u/CustomerDiagnosticFee",
        "time_str": "11 hr. ago",
        "upvotes": "44.7k",
        "comments": "2.4k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Customer demanded an itemized breakdown of our ten-dollar shop supply fee down to the penny. So I billed him forty dollars for administrative audit labor",
        "body": "I own an independent automotive repair garage specializing in European imports. A notoriously difficult client brought his sedan in for a routine oil change and brake rotor inspection. When presented with his invoice, he pointed angrily at our standard ten-dollar shop supply fee, which covers shop rags, parts cleaner, and hazardous fluid recycling. He slammed his fist on our counter and screamed that he was an attorney and would sue us for consumer fraud unless I provided an itemized forensic receipt proving the exact dollar value of every single paper towel used on his vehicle. I pointed to our posted customer agreement notice, which explicitly states in section two that custom forensic billing audits requested by clients are billed at our standard commercial diagnostic rate of eighty dollars an hour. I spent thirty minutes meticulously measuring brake cleaner milliliters and weighing used shop rags, generating a two-page report, and added a forty-dollar administrative accounting fee to his bill. He quietly swiped his credit card.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#mechaniclife", "#instantkarma"]
    },
    {
        "id": "short_118",
        "subreddit": "r/pettyrevenge",
        "author": "u/CommuterTrainSeatSaver",
        "time_str": "7 hr. ago",
        "upvotes": "50.3k",
        "comments": "2.8k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Commuter placed her wet umbrella and designer handbag on the last open train seat during rush hour, so I sat directly on her umbrella",
        "body": "I take an express commuter passenger train into the city every morning during peak rush hour. The train cars are always standing-room-only with exhausted workers packed like sardines. This morning, an entitled businesswoman took up two seats in the center aisle, placing her soaking wet dripping umbrella and leather luxury tote bag across the open adjacent velvet chair. When an elderly gentleman with a cane politely asked if he could sit down, she scoffed loudly, put in her AirPods, and announced that her bag was worth three thousand dollars and couldn't touch the floor. I watched this unfold from two feet away. I tapped the elderly gentleman on the shoulder, guided him toward my spot, turned around, and firmly sat my two-hundred-pound frame directly onto her seat, squashing her wet umbrella flat against the cushion. She shrieked in horror, yanked her bag away, and spent the entire forty-minute commute glaring at me while holding a bent metal umbrella frame.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#publictransit", "#instantkarma"]
    },
    {
        "id": "short_119",
        "subreddit": "r/AmItheAsshole",
        "author": "u/WeddingCakeTastingWar",
        "time_str": "13 hr. ago",
        "upvotes": "43.5k",
        "comments": "3.6k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for walking out of my best friend's bridal shower after she charged all guests twenty dollars to enter her living room?",
        "body": "My childhood best friend is getting married in December, and her bridal party organized a cozy bridal shower at her mother's home. I spent forty dollars on a personalized silk robe and contributed a homemade fruit tart platter. When I arrived at the front door, her maid of honor was seated behind a folding card table with a square payment tablet, informing every guest that there was a mandatory twenty-five-dollar cover charge to offset the cost of paper napkins and backyard string lights. When I looked inside, there was no catered food, just a bowl of store-bought chips and tap water. I took my gift off the present table, turned around, and walked straight back to my car. The bride called me sobbing thirty minutes later, accusing me of abandoning her on her special day and embarrassing her in front of her future in-laws over twenty-five measly bucks. Several bridesmaids texted calling me unsupportive. I told her friendship doesn't come with an admission ticket. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#weddingdrama", "#bridezilla"]
    },
    {
        "id": "short_120",
        "subreddit": "r/tifu",
        "author": "u/AutomatedReplyBlunder",
        "time_str": "2 hr. ago",
        "upvotes": "69.1k",
        "comments": "4.8k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by setting my email out-of-office autoreply to 'I am sleeping, do not bother me' before leaving on a company-wide retreat",
        "body": "Yesterday our firm embarked on an annual three-day corporate leadership retreat in the mountains. Before logging off my laptop, I meant to configure my corporate email autoresponder with our standard professional out-of-office message. As a private joke to my immediate desk pod coworker, I quickly typed: 'I am taking a nap and ignoring all emails because this company doesn't pay me enough to care. Do not contact me under any circumstances.' My plan was to delete it ten seconds later and paste our standard marketing template. However, right as I hit save, our office fire alarm began blaring due to burnt popcorn in the breakroom, and our building was evacuated. The joke autoreply remained live. Over the next forty-eight hours, every single email sent to me by enterprise clients, regional partners, and our global corporate CEO received an instantaneous automated notification declaring that I was sleeping because my compensation was insufficient. My HR meeting is scheduled for nine AM on Monday.",
        "tags": ["#shorts", "#reddit", "#tifu", "#workplacehumor", "#epicfail"]
    }
]

build_batch(6, "2026-11-01", b6_data)

# Batch 7: short_121 to short_140 (Nov 8 - Nov 14, 2026)
b7_data = [
    {
        "id": "short_121",
        "subreddit": "r/maliciouscompliance",
        "author": "u/BadgeTapBureaucrat",
        "time_str": "6 hr. ago",
        "upvotes": "45.1k",
        "comments": "2.7k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Director mandated that all employees must badge in and out for every single bio break. So our department spent twelve hours a day queuing at the reader",
        "body": "I work in claims processing for a major health insurance company with five hundred employees on our floor. Our regional operations director decided to crack down on lost productivity by mandating that anytime an employee left the main production floor for any reason, including getting water or using the restroom, they had to tap their physical ID card at a single wall-mounted RFID scanner next to the fire door. He sent an email warning that failing to log an exit would result in immediate disciplinary docking of pay. On Monday morning, we followed his directive with military precision. With five hundred people needing water and restrooms throughout the day, a massive, sluggish line of sixty employees immediately formed at the single card reader. Because tapping out and tapping in takes eight seconds per person, workers spent an average of forty-five minutes standing in the hallway queue just to get a sip of tap water. By Wednesday afternoon, our department's claims processing volume dropped by seventy-five percent. Corporate executives intervened and removed the scanner by Friday morning.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacerevenge", "#badbosses"]
    },
    {
        "id": "short_122",
        "subreddit": "r/pettyrevenge",
        "author": "u/AirplaneArmrestKing",
        "time_str": "9 hr. ago",
        "upvotes": "39.8k",
        "comments": "2.1k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Passenger in the aisle seat kept slamming my middle armrest up into my ribs so he could stretch his legs. So I sneezed loudly into a tissue every ten minutes",
        "body": "I was stuck in a middle seat on a completely full four-hour flight from Atlanta to Denver. The universal unspoken rule of commercial aviation etiquette is that the passenger trapped in the middle seat gets both shared armrests as modest consolation for having zero window and zero aisle access. However, the arrogant businessman seated in the aisle decided my armrest belonged to him. He repeatedly shoved my elbow off the pad and forcefully flipped the metal armrest upward so he could lean his shoulder into my seating space. When I politely asked him to keep the divider down, he rolled his eyes and told me to buy a first-class ticket next time. Luckily, I had a brand-new box of facial tissues in my personal carry-on bag. Every ten minutes, I took a tissue, held it near his ear, and let out a dramatic, wet, shuddering, theatrical sneeze, followed by a loud sniffle. Within twenty minutes, he was terrified of catching germs, pulled his jacket over his head, and glued himself to the far aisle.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#airplanetravel", "#instantkarma"]
    },
    {
        "id": "short_123",
        "subreddit": "r/AmItheAsshole",
        "author": "u/DinnerBillTaxAuditor",
        "time_str": "12 hr. ago",
        "upvotes": "53.2k",
        "comments": "4.5k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for calculating our group dinner bill down to the cent after a coworker ordered two eighty-dollar steaks and demanded an even split?",
        "body": "Last Friday our office team of six went to an upscale steakhouse to celebrate completing a major project deadline. I am currently saving for a down payment on a home, so I carefully ordered a twelve-dollar Caesar salad and drank free iced tap water. One of our senior account executives took full advantage of the evening, ordering two dry-aged wagyu ribeyes, four specialty smoked bourbon cocktails, and boxed up a lobster tail to take home to his wife. When the server delivered our final bill totaling eight hundred and forty dollars, he grabbed the leather booklet and loudly announced: 'Let's keep it simple guys, that's an easy one hundred and forty dollars each, send it to my Venmo right now.' When I spoke up and said I would only pay fourteen dollars for my salad and tax, he laughed condescendingly and told me I was being cheap and embarrassing in front of coworkers. I handed the server twenty dollars cash, tipped ten dollars directly, and walked out. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#dinnerdrama", "#entitledpeople"]
    },
    {
        "id": "short_124",
        "subreddit": "r/tifu",
        "author": "u/ChiliPowderEyeDisaster",
        "time_str": "4 hr. ago",
        "upvotes": "62.1k",
        "comments": "3.4k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by chopping ghost peppers for homemade salsa and then taking out my soft contact lenses without washing my hands with dish soap",
        "body": "Yesterday afternoon I harvested a bumper crop of fresh ghost peppers and habaneros from my backyard vegetable garden to brew a batch of fiery homemade hot sauce. I spent nearly forty-five minutes dicing thirty extremely pungent peppers on a wooden cutting board without wearing rubber gloves. When I finished, I rinsed my fingers with warm water and basic bathroom hand soap, assuming the capsaicin oil was completely neutralized. Three hours later, while getting ready for bed, I casually pinched my right soft contact lens out of my eyeball. The instant my fingertip made contact with my cornea, a blinding wall of volcanic fire ignited inside my skull. It felt as though someone had poured boiling battery acid directly onto my optic nerve. I screamed at the top of my lungs, dropped to my knees on the tile floor, and began flailing wildly while my spouse sprinted into the bathroom with a gallon of whole milk. I spent forty minutes with my face submerged in a bowl of dairy while weeping uncontrollably.",
        "tags": ["#shorts", "#reddit", "#tifu", "#spicyfood", "#instantregret"]
    },
    {
        "id": "short_125",
        "subreddit": "r/maliciouscompliance",
        "author": "u/CustomerServiceScriptRebel",
        "time_str": "13 hr. ago",
        "upvotes": "44.9k",
        "comments": "2.2k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Call center director warned that skipping our thirty-second legal disclosure script would result in termination. So I read it to every screaming customer",
        "body": "I worked customer service escalation support for a nationwide cable television and internet service provider. Our legal compliance director sent out an urgent corporate decree mandating that all representatives must recite a dense, four-paragraph, thirty-second legal arbitration disclosure at the very beginning of every inbound call before diagnosing the customer's technical issue. He explicitly stated that failing to read the exact verbatim script on any recorded call would result in immediate dismissal with cause. That afternoon, a furious caller came through whose home internet had been down for three days during his remote work shift. He was screaming profanities at the top of his lungs, demanding to speak to a technician immediately. Following our compliance protocol, I completely ignored his questions and began reading our complex legal disclosure in a deadpan, monotone robotic cadence. The customer screamed in absolute fury, demanding I stop talking, but I persisted until the final legal paragraph was complete. When corporate reviewed call retention rates, the mandatory script was canceled within forty-eight hours.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#callcenterlife", "#badbosses"]
    },
    {
        "id": "short_126",
        "subreddit": "r/pettyrevenge",
        "author": "u/DogPoopReturnService",
        "time_str": "7 hr. ago",
        "upvotes": "49.3k",
        "comments": "2.6k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Neighbor repeatedly left his dog's waste on my manicured front lawn, so I gathered two weeks of deposits and delivered them to his doorstep",
        "body": "My suburban subdivision has a designated pet waste station equipped with complimentary green plastic bags every fifty yards along the sidewalk. Despite this convenience, my next-door neighbor repeatedly let his large boxer dog wander onto my front yard to use my freshly mulched flower beds as a personal restroom, walking away without picking it up. I caught him on my high-definition doorbell camera six times, politely printed out screenshots, and left friendly notes in his mailbox, but he simply tossed them on the pavement and scoffed. After fourteen consecutive days of cleaning up after his animal, I decided to provide a personalized delivery service. Wearing rubber gloves, I collected two full weeks of deposits into a cardboard Amazon box, neatly taped the top with bright yellow packing tape, and left it directly on his front welcome mat with a polite label reading: 'Returned property belonging to unit 4B.' When he stepped out the next morning in his work loafers, he immediately tripped over the parcel. He carries three waste bags on every walk now.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#neighborwars", "#instantkarma"]
    },
    {
        "id": "short_127",
        "subreddit": "r/AmItheAsshole",
        "author": "u/BridesmaidDressRage99",
        "time_str": "15 hr. ago",
        "upvotes": "43.1k",
        "comments": "3.9k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for refusing to pay for my sister's six-hundred-dollar custom bridesmaid gown after she replaced me with her college roommate three days before the wedding?",
        "body": "Six months ago, my older sister asked me to be her maid of honor at her black-tie autumn wedding. She insisted that all bridesmaids purchase custom-tailored silk gowns from an exclusive bridal boutique in New York totaling six hundred and fifty dollars, which was completely non-refundable. I tightened my budget and paid the invoice in full. Exactly seventy-two hours before the rehearsal dinner, she called me into her living room and casually announced that she was demoting me to an ordinary guest and giving the maid of honor title to her wealthy sorority roommate because her roommate could afford to co-host an expensive luxury yacht bachelorette party. She told me I was still expected to wear the expensive dress and sit in the fifth row as a supportive family member. I was so heartbroken and insulted that I immediately called the boutique, canceled my final tailoring pickup, and booked a spa weekend with my partner instead. My mother called crying, claiming I ruined the family photographs. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#weddingdrama", "#bridezilla"]
    },
    {
        "id": "short_128",
        "subreddit": "r/tifu",
        "author": "u/SmartDoorbellPackageFail",
        "time_str": "3 hr. ago",
        "upvotes": "65.4k",
        "comments": "3.8k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by accidentally triggering my home security siren at maximum blast while trying to scare a friendly neighborhood squirrel off my porch",
        "body": "Yesterday afternoon I was sitting on my living room couch working on my laptop when my smart video doorbell app notified me of motion detected on my front porch. When I opened the live video feed, I saw a chubby grey squirrel chewing on the corner of my freshly delivered cardboard box containing a new pair of running shoes. Wanting to gently shoo the animal away without getting up, I meant to tap the two-way audio microphone button to make a sharp whistling sound through the doorbell speaker. In my haste, my thumb accidentally tapped the bright red emergency panic button located directly adjacent to the talk icon. A deafening, one-hundred-and-ten-decibel industrial siren and strobe light erupted across my front porch. The poor squirrel did a triple backflip in pure terror and vanished into an oak tree. Meanwhile, four neighbor dogs began howling hysterically, two adjacent neighbors sprinted outside armed with tennis rackets, and a local police patrol cruiser pulled up five minutes later. My shoes are fine, but my neighborhood reputation is destroyed.",
        "tags": ["#shorts", "#reddit", "#tifu", "#smarthomefail", "#epicfail"]
    },
    {
        "id": "short_129",
        "subreddit": "r/maliciouscompliance",
        "author": "u/OvertimePaperworkKing",
        "time_str": "10 hr. ago",
        "upvotes": "48.6k",
        "comments": "2.5k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Factory supervisor mandated that 'no tools can be returned to the tool crib without a signed supervisor inspection form.' So we created a five-hour bottleneck",
        "body": "I work on the assembly line at an aerospace components manufacturing plant with over two hundred machinists. Our newly transferred shift supervisor decided our tool replacement costs were excessive because workers were returning slightly worn drill bits. He instituted a mandatory rule requiring every single technician to physically submit an itemized four-part carbon-copy inspection form signed by his own hand before returning any wrench, caliper, or socket to the secure tool crib at the end of every shift. However, our union labor agreement strictly mandates that all employees must return their assigned tools before clocking out. On Friday afternoon at three-thirty PM, two hundred machinists formed an enormous line stretching around the entire factory floor outside his tiny glass office, each holding a single screwdriver and an inspection form. Because carefully inspecting each tool and signing the paperwork takes two minutes per worker, the supervisor spent six hours in his office signing forms while the company paid two hundred employees double-time union overtime. The rule was scrapped by Monday morning.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#unionstrong", "#workplacejustice"]
    },
    {
        "id": "short_130",
        "subreddit": "r/pettyrevenge",
        "author": "u/CinemaPopcornBlocker",
        "time_str": "6 hr. ago",
        "upvotes": "51.7k",
        "comments": "2.9k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Movie theater patron in front of me kept taking loud phone calls during a dramatic film, so I read the movie's plot twists out loud next to his ear",
        "body": "I went to see an acclaimed psychological mystery thriller on opening weekend. Ten minutes into the film, the man sitting in the row directly in front of me answered a phone call at full speaking volume, casually chatting with his friend about fantasy football trades. Several theater patrons shushed him, but he waved his hand dismissively and whispered loudly: 'Keep your shirts on, I'm taking care of business.' When he hung up, only to answer a second call fifteen minutes later, I reached my boiling point. I pulled out my phone, looked up the Wikipedia summary of the movie we were watching, and memorized the final third-act plot twists. The very next time his phone rang and he pressed it to his ear, I leaned forward and passionately whispered into his left ear: 'The detective is actually the killer, his partner is a hallucination, and the wife was never kidnapped.' He froze in place, turned around in absolute horror, and stared at me speechless. He didn't answer his phone for the rest of the night.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#movietheater", "#instantjustice"]
    },
    {
        "id": "short_131",
        "subreddit": "r/AmItheAsshole",
        "author": "u/GymMachineReserverDrama",
        "time_str": "14 hr. ago",
        "upvotes": "44.2k",
        "comments": "4.1k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for moving a gym bro's water bottle off the only cable crossover machine after he walked away for thirty minutes to text in the lobby?",
        "body": "Our neighborhood gym only has one functional dual-cable crossover cable machine, making it the most coveted piece of equipment in the facility during post-work hours. Yesterday evening, an aggressive gym bro placed his metal hydro flask and a tiny towel onto the machine's bench and then walked completely out of the weight room into the lobby to drink a smoothie and chat on his phone. I patiently waited for fifteen minutes, but he never returned. With four other people waiting in line behind me, I politely picked up his water bottle and towel, set them neatly on a nearby stretching mat, and began my workout. Twenty-five minutes later, he strolled back into the weight room, saw me using the machine, and had an absolute meltdown. He charged over, puffed out his chest, and screamed that moving an athlete's equipment was a violation of gym bro code. The gym manager reviewed security cameras, saw him gone for twenty-eight minutes, and told him to wait his turn. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#gymdrama", "#entitledpeople"]
    },
    {
        "id": "short_132",
        "subreddit": "r/tifu",
        "author": "u/SmartSprinklerSoak99",
        "time_str": "4 hr. ago",
        "upvotes": "67.5k",
        "comments": "3.6k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by testing my newly installed smart automated lawn sprinkler system while my wife was hosting an outdoor garden tea party",
        "body": "Yesterday afternoon I finally finished installing a high-tech smart sprinkler controller in our garage, replacing our archaic manual mechanical timer dials. The mobile phone app had an exciting manual test diagnostic cycle button that promised to fire each zone for sixty seconds to check culinary water pressure. What my oblivious brain completely failed to register was that my spouse was actively hosting her annual springtime neighborhood charity tea party on our front lawn, with twelve guests in linen dresses sitting around folding tables covered in antique china and delicate cucumber sandwiches. I tapped 'run full system diagnostic' on my phone. Two seconds later, eight high-pressure rotary spray heads erupted out of the grass, blasting forty gallons of freezing well water directly across the dining tables at eighty pounds per square inch of pressure. China cups shattered, powdered tea pastries dissolved into soggy mush, and twelve screaming guests sprinted toward the front porch. My wife has made me sleep in the guest bedroom with my sprinkler manual.",
        "tags": ["#shorts", "#reddit", "#tifu", "#gardeningfail", "#instantregret"]
    },
    {
        "id": "short_133",
        "subreddit": "r/maliciouscompliance",
        "author": "u/DressCodeTuxedoRebel",
        "time_str": "9 hr. ago",
        "upvotes": "43.4k",
        "comments": "2.3k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Corporate announced a 'mandatory formal business attire dress code' for our remote software engineers. So I attended our Zoom call in a vintage tuxedo",
        "body": "Our technology firm transitioned to full-time remote work three years ago with outstanding engineering productivity. Last month, our newly appointed Chief Operations Officer sent a furious memo declaring that remote developers were looking disheveled on internal team calls. He instituted a strict corporate policy mandating 'strictly formal business attire' for all scheduled video conferences, explicitly threatening formal disciplinary action for anyone appearing in casual hoodies or t-shirts. My team decided to embrace his executive vision to the highest theatrical standard. For our Wednesday morning quarterly sprint demo, I rented a traditional black-tie dinner tuxedo from a vintage costume shop, complete with shiny satin lapels, a stiff winged collar, a black silk bow tie, and a matching velvet top hat. Three other developers logged on wearing double-breasted pinstripe suits, gold monocles, and white pocket squares. The COO logged onto the Zoom call expecting an apology, only to be greeted by eighty Victorian gentlemen holding teacups. He sheepishly revoked the dress code policy before noon.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workfromhome", "#corporatehumor"]
    },
    {
        "id": "short_134",
        "subreddit": "r/pettyrevenge",
        "author": "u/ParkingSpotBlockerJustice",
        "time_str": "8 hr. ago",
        "upvotes": "50.1k",
        "comments": "2.7k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Driver parked diagonally across two assigned residential parking spaces in our apartment complex, so I parked my compact car two inches from his driver door",
        "body": "Our private apartment complex has assigned parking spaces clearly numbered and marked with bright yellow painted lines. An arrogant resident in our building recently purchased an oversized luxury foreign sedan and decided his pristine paint job was too precious to risk door dings from adjacent neighbors. Every evening, he parked diagonally across both space 42 and space 43, completely stealing my assigned stall. I left three polite warning notes on his windshield, but he simply tossed them on the pavement. I drive an old, heavily scratched nineteen-ninety-eight two-door hatchback that I bought for eight hundred dollars. The next evening, when he took up both spots, I pulled into my space at an angle, parking my passenger door exactly two inches away from his driver-side door handle, while another neighbor parked close on his opposite side. The gap was so narrow you couldn't slide an envelope between the cars. He had to crawl through his trunk in a tailored suit just to get inside.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#parkingwars", "#instantkarma"]
    },
    {
        "id": "short_135",
        "subreddit": "r/AmItheAsshole",
        "author": "u/WeddingPlusOneCoverFee",
        "time_str": "12 hr. ago",
        "upvotes": "46.7k",
        "comments": "4.2k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for declining to attend my brother's wedding after he demanded all guests pay a sixty-dollar admission fee at the reception door?",
        "body": "My younger brother is marrying his fiancé this upcoming November at an upscale historic country estate. When our formal wedding invitations arrived in the mail, there was a printed card tucked inside the envelope detailing reception access instructions. The card explicitly stated that due to unexpected catering inflation and floral expenses, all invited wedding guests were required to pay a sixty-dollar per-person 'operational reception surcharge' at the door via an automated card reader before entering the dining pavilion. When I called my brother to ask if this was a humorous prank, he was completely serious. He told me that modern weddings are extremely costly and that genuine family members should be proud to invest in the couple's matrimonial milestone. I told him that treating invited wedding guests like paying concert attendees was tasteless and that my partner and I would not be attending. My father called me furious, accusing me of sabotaging family solidarity over pocket change. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#weddingdrama", "#bridezilla"]
    },
    {
        "id": "short_136",
        "subreddit": "r/tifu",
        "author": "u/SuperGlueNailEmergency",
        "time_str": "3 hr. ago",
        "upvotes": "69.8k",
        "comments": "4.3k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by mistaking a bottle of industrial cyanoacrylate super glue for my everyday moisturizing eye drops in the dark",
        "body": "Yesterday morning I woke up at five-thirty AM with severely dry, scratchy contact lenses. My bedside nightstand was completely dark, and I reached blindly into the drawer to grab what I thought was my standard plastic squeeze bottle of sterile lubricating saline eye drops. What I completely forgot was that the previous evening, I had used industrial strength instant cyanoacrylate super glue to repair a broken ceramic mug and left the identical tiny white plastic dropper bottle on the same nightstand tray. In my half-asleep morning stupor, I leaned back, held the dropper two inches above my right eye, and squeezed a large droplet directly onto my eyeball. The instant chemical burn was so excruciating I violently clamped my eyelid shut. Within three seconds, my upper and lower eyelashes were permanently fused together in an rock-hard acrylic bond. I spent four hours in an ophthalmology emergency room with medical technicians applying acetone compresses while my spouse took photos.",
        "tags": ["#shorts", "#reddit", "#tifu", "#medicalfail", "#instantregret"]
    },
    {
        "id": "short_137",
        "subreddit": "r/maliciouscompliance",
        "author": "u/CustomerServiceTenCentFee",
        "time_str": "11 hr. ago",
        "upvotes": "45.8k",
        "comments": "2.4k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Coffee shop customer screamed that our five-cent paper cup charge was 'grand theft.' So I poured his boiling espresso directly into his bare hands",
        "body": "I manage an independent specialty espresso roastery in downtown Portland. Our city municipal council passed an environmental sustainability ordinance requiring all businesses to charge a mandatory five-cent fee for disposable paper cups to incentivize reusable drinkware. On a busy Monday morning, an aggressive regular customer ordered a double-shot espresso macchiato. When his total came to four dollars and five cents, he began shouting at my barista, pounding the glass pastry case, and claiming that five cents for a cup was unconstitutional retail extortion. He sneered: 'I am paying for the liquid coffee, not your paper cup! Give me my beverage without the cup right now!' I stepped in, looked him dead in the eye, and asked if he was completely certain. He yelled: 'Pour it!' I grabbed a small ceramic saucer, pulled two scalding hot shots of fresh espresso, walked around the counter, and carefully poured the bubbling hot liquid onto his saucer while he scrambled to hold it. He paid the five cents.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#baristalife", "#instantkarma"]
    },
    {
        "id": "short_138",
        "subreddit": "r/pettyrevenge",
        "author": "u/CommuterTrainBagBlocker",
        "time_str": "7 hr. ago",
        "upvotes": "52.3k",
        "comments": "2.9k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Subway commuter kept blasting loud social media videos without headphones on a crowded train, so I matched his audio with baby shark at full volume",
        "body": "I take a thirty-minute subway train commute every morning to our downtown office. The transit authority has large printed signs everywhere reminding passengers that listening to audio without personal headphones is strictly prohibited. Despite this, an arrogant commuter sat directly opposite me on a packed car, propped his phone up against his knees, and proceeded to blast loud auto-playing viral reaction clips and screeching laugh tracks at maximum speaker volume. When two passengers asked him to put on earbuds, he snapped that public spaces have no expectation of silence. I am a pragmatic person. I pulled out my phone, connected to a small battery-powered portable Bluetooth speaker in my backpack, cranked the volume to one hundred percent, and played a ten-hour continuous loop of Baby Shark. The cheerful children's song completely drowned out his video audio with deafening energy. He tried increasing his phone volume, but the cheerful tune overpowered him. He glared at me in fury, shoved his phone into his pocket, and got off at the next stop.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#subwaydrama", "#instantkarma"]
    },
    {
        "id": "short_139",
        "subreddit": "r/AmItheAsshole",
        "author": "u/VacationRentalChoresWar",
        "time_str": "13 hr. ago",
        "upvotes": "44.9k",
        "comments": "3.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for doing a credit card chargeback after an Airbnb host charged a four-hundred-dollar cleaning fee and fined me because I didn't wash his exterior windows?",
        "body": "My family rented a luxury lakeside cabin for a four-day summer holiday. The total booking fee included an mandatory four-hundred-dollar professional deep cleaning fee. When our morning checkout arrived, we stripped all bed linens, ran the dishwasher, wiped all kitchen granite counters, and took all trash to the bear-proof outdoor bins. Three hours after we departed, the host sent an angry message through the app claiming that we had violated rule fourteen of his twenty-page guest manual, which mandated that all departing tenants must wash the exterior lakeside glass windows with a squeegee and wipe down the outdoor cedar decking. He immediately submitted an automated reimbursement request charging my credit card an additional two-hundred-and-fifty-dollar penalty fee for 'neglected exterior glass maintenance.' I contacted my credit card company, provided photos of our clean checkout state and our initial four-hundred-dollar cleaning receipt, and filed a fraudulent chargeback dispute. The host threatened to blacklist me citywide. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#airbnbhorrorstory", "#vacationdrama"]
    },
    {
        "id": "short_140",
        "subreddit": "r/tifu",
        "author": "u/FireAlarmPopcornFiasco",
        "time_str": "2 hr. ago",
        "upvotes": "71.3k",
        "comments": "4.9k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by putting aluminum foil in the corporate breakroom microwave while trying to reheat leftover barbecue ribs during an executive board meeting",
        "body": "Yesterday afternoon I was starving during a brief ten-minute recess between intense corporate financial audit presentations. My partner had packed me delicious leftover slow-cooked barbecue ribs wrapped tightly in a thick sheet of heavy-duty aluminum foil. In my sleep-deprived mental haze, I placed the foil-wrapped ribs directly onto the rotating glass carousel plate of our commercial twelve-hundred-watt breakroom microwave, punched in three minutes on high power, and walked over to the water dispenser. Within fifteen seconds, an intense electrical plasma ball exploded inside the microwave, emitting blinding blue lightning arcs and thick billowing black clouds of burnt chemical smoke. The sensitive ceiling ionization smoke detectors immediately triggered, activating our building's deafening emergency fire klaxons and overhead water sprinkler deluge system. Three hundred employees, including our entire corporate executive board of directors and international investors, were evacuated onto the rainy sidewalk while three fire trucks arrived. I am currently rewriting my resume.",
        "tags": ["#shorts", "#reddit", "#tifu", "#workplacefail", "#epicfail"]
    }
]

build_batch(7, "2026-11-08", b7_data)

# Batch 8: short_141 to short_160 (Nov 15 - Nov 21, 2026)
b8_data = [
    {
        "id": "short_141",
        "subreddit": "r/maliciouscompliance",
        "author": "u/MileageReimbursementHero",
        "time_str": "5 hr. ago",
        "upvotes": "46.9k",
        "comments": "2.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Manager refused to approve my sixteen-dollar Uber ride across town. So I followed our official corporate travel policy and rented a luxury SUV for three days",
        "body": "I work field equipment support for a national commercial IT vendor. Last month, I was dispatched to troubleshoot an emergency point-of-sale crash at a regional client branch twenty miles away. Instead of filing an expensive multi-day rental reservation, I took an efficient sixteen-dollar rideshare each way and expensed the thirty-two-dollar total on my corporate expense card. My newly hired operations supervisor rejected the expense report with a nasty email, stating: 'Company guidelines strictly mandate that all offsite employee transit must utilize our contracted enterprise rental car agreement, zero exceptions.' I smiled and followed his instructions to the absolute letter. The following week, when dispatched for another routine four-hour service call, I booked an executive premium full-size luxury SUV through our corporate enterprise account, opted for comprehensive zero-deductible insurance, prepaid full fuel tank options, and reserved it for a mandatory minimum three-day corporate booking window. The total bill came to six hundred and eighty dollars. When finance questioned the invoice, I attached my manager's signed policy email. He was instructed to approve all rideshares immediately.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacerevenge", "#corporateculture"]
    },
    {
        "id": "short_142",
        "subreddit": "r/pettyrevenge",
        "author": "u/PoolChairTowelRemover",
        "time_str": "8 hr. ago",
        "upvotes": "40.4k",
        "comments": "2.3k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Resort guest saved five prime shaded loungers at 6 AM and went back to sleep for four hours, so I turned all his towels into lost-and-found items",
        "body": "My partner and I saved for two years to take our honeymoon at an oceanfront resort in Jamaica. Every morning at dawn, an entitled tourist strolled out in his silk bathrobe, laid five promotional hotel towels across the best oceanfront palapa loungers in the shade, and then disappeared back to his luxury suite until lunchtime. By nine AM, dozens of families with small children were walking around in eighty-five-degree heat with nowhere to sit. The resort had massive printed brass signs explicitly warning that unattended towels would be confiscated after thirty minutes. At ten AM, after watching sixty frustrated guests get turned away, I politely approached the recreation towel hut, gathered his five towels and his sunglasses, and handed them to the resort manager as lost property. Another family happily moved into the shade. When the guest finally arrived at one PM holding an iced drink, he threw a temper tantrum at the towel attendant while the entire pool cheered.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#vacationdrama", "#instantjustice"]
    },
    {
        "id": "short_143",
        "subreddit": "r/AmItheAsshole",
        "author": "u/WeddingPlusOneMealAudit",
        "time_str": "11 hr. ago",
        "upvotes": "52.8k",
        "comments": "4.4k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for refusing to pay an unexpected eighty-dollar 'cake cutting fee' at my sister-in-law's baby shower after she asked me to bake the cake for free?",
        "body": "Three weeks ago, my sister-in-law asked me if I could bake a custom three-tiered fondant cake for her luxury baby shower celebration. Baking is my creative passion, so I happily agreed, spending three days meticulously sculpting handmade sugar flowers and investing nearly ninety dollars of my own money into organic vanilla and high-grade Belgian chocolate. I delivered the pristine cake to her venue on Saturday morning without charging a single penny. After everyone sang and enjoyed dessert, she handed me a printed invoice from the venue coordinator totaling eighty-five dollars for an unexpected 'external cake cutting and plating surcharge.' She smiled and told me that because I provided the outside dessert, it was my legal responsibility to cover the restaurant's operational plating fee. I laughed in her face, refused to hand over my credit card, and packed up my custom acrylic display stand. My brother called me petty, claiming I created unnecessary drama on his wife's special day. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#familydrama", "#babyshower"]
    },
    {
        "id": "short_144",
        "subreddit": "r/tifu",
        "author": "u/HairDyeSinkDisaster",
        "time_str": "4 hr. ago",
        "upvotes": "63.9k",
        "comments": "3.5k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by attempting to bleach my hair blonde using an unventilated bathroom and mistaking a bottle of purple toner for permanent indigo black dye",
        "body": "Yesterday evening I decided to give myself a stylish platinum blonde makeover before attending an outdoor music festival this weekend. I spent forty dollars on professional bleaching powder and developer from our local beauty supply store. After forty-five minutes of processing, my hair had successfully lifted to a pale yellow shade, so I reached into my medicine cabinet to apply what I believed was a gentle lavender toner shampoo to neutralize the brassy yellow undertones. In my chemical-fume-induced mental haze, I grabbed a bottle of concentrated permanent midnight indigo raven dye that my goth roommate had left behind six months ago. Without doing a strand test, I generously massaged the thick dark paste into my porous bleached roots. When I rinsed my head under the shower faucet fifteen minutes later, my scalp, forehead, neck, and fingernails were dyed the color of a fresh bruise, and my hair was an inky blue-black helmet. My roommate laughed so hard she choked on her coffee.",
        "tags": ["#shorts", "#reddit", "#tifu", "#hairfail", "#epicfail"]
    },
    {
        "id": "short_145",
        "subreddit": "r/maliciouscompliance",
        "author": "u/SafetyInspectionHero",
        "time_str": "13 hr. ago",
        "upvotes": "45.3k",
        "comments": "2.2k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Safety manager declared 'every single safety checklist item must be physically verified before equipment power-up.' So our warehouse didn't ship a box all morning",
        "body": "I work as a senior forklift logistics operator at a massive regional freight distribution center. Our newly hired safety compliance director came from an aerospace background and decided our fast-paced warehouse was operating with unacceptable risk. During our morning shift kickoff meeting, he announced a zero-tolerance mandate: every operator was required to execute every single step on our forty-seven-point physical mechanical inspection checklist before turning the ignition key on any forklift, pallet jack, or conveyor belt. He explicitly warned that signing off without physically measuring tire tread depth, checking hydraulic fluid viscosity, and testing individual horn decibels would result in immediate termination. We decided to comply with his instructions with absolute surgical precision. All eighty warehouse drivers pulled out our checklists, measuring tapes, and flashlights, meticulously documenting every bolt on our machinery. Because a comprehensive forensic mechanical audit takes seventy-five minutes per vehicle, our entire loading dock ground to a complete halt. By noon, four hundred delivery semi-trucks were backed up two miles onto the interstate highway. The safety manager was reassigned before lunch.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacerevenge", "#warehousehumor"]
    },
    {
        "id": "short_146",
        "subreddit": "r/pettyrevenge",
        "author": "u/LawnMowerCurbRevenge",
        "time_str": "7 hr. ago",
        "upvotes": "49.6k",
        "comments": "2.5k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Neighbor repeatedly blew his grass clippings directly onto my freshly detailed black car, so I bought a commercial cordless leaf blower",
        "body": "I am obsessive about detailing my vehicles. Every Saturday afternoon, I spend four hours washing, clay-barring, and applying ceramic wax to my black sports sedan. My retired neighbor mows his front lawn every Sunday morning like clockwork. Instead of angling his lawnmower discharge chute toward his own property or using a collection bag, he intentionally mowed in concentric circles that blasted thick green wet grass clippings, dandelion heads, and muddy dust directly onto my pristine car. When I politely asked him to use a grass catcher, he sneered that public air space was unregulated and that I should park inside my garage. The following Saturday, right as he finished mowing and sat on his front porch in a folding chair sipping lemonade, I unveiled a sixty-volt commercial cordless hurricane leaf blower. I walked down my driveway and unleashed two hundred miles per hour of concentrated airflow, sending every single wet green grass clipping flying directly across his front porch, covering his rocking chairs and his white siding in a green mulch blizzard. He mows in the opposite direction now.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#neighborwars", "#instantkarma"]
    },
    {
        "id": "short_147",
        "subreddit": "r/AmItheAsshole",
        "author": "u/GraduationDinnerBillWar",
        "time_str": "15 hr. ago",
        "upvotes": "43.9k",
        "comments": "3.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for walking out of my cousin's graduation dinner after her parents ordered two bottles of five-hundred-dollar champagne and asked everyone to split it?",
        "body": "Last weekend our extended family gathered at an upscale downtown seafood restaurant to celebrate my younger cousin graduating from nursing school. There were twelve adults at the banquet table. My spouse and I ordered simple salmon entrees and drank iced tap water, expecting to spend around seventy dollars. Halfway through the meal, my cousin's parents ordered two bottles of vintage French vintage champagne totaling eleven hundred dollars to toast the graduate. When the final guest check arrived, my uncle tapped his glass with a fork, calculated the total including twenty percent tip, and announced that the bill came to eighteen hundred dollars, which meant an even split of one hundred and fifty dollars per person. When I politely asked to pay for our own meals, my aunt gasped in horror and called me stingy, telling the table that family celebrations require collective generosity. I pulled out eighty dollars cash, laid it on the table for our salmon, gathered our jackets, and walked out. My uncle texted calling me a disgrace to the family name. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#familyfeud", "#dinnerdrama"]
    },
    {
        "id": "short_148",
        "subreddit": "r/tifu",
        "author": "u/SmartLightingMidnightChaos",
        "time_str": "3 hr. ago",
        "upvotes": "66.7k",
        "comments": "3.9k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by enabling 'rave party dance mode' on my smart home lighting system right before an unexpected in-law surprise visit at 10 PM",
        "body": "Yesterday evening my spouse and I were celebrating a major career promotion in our living room. We had recently upgraded all fifty light fixtures throughout our home to full-spectrum smart LED bulbs. There was a preset feature in the smartphone app labeled 'festival strobe music sync' that claimed to pulse ambient lighting to the bass frequencies of our soundbar. I tapped the button to show my spouse how energetic it looked. At that exact second, the doorbell rang: my traditional in-laws had driven three hours to surprise us with a homemade casserole. When my spouse opened the front door, sixty bright strobe lights began flashing in rapid neon magenta, cyan, and strobe white like an underground European rave club, while our surround sound system blasted heavy German techno music at top volume. My mother-in-law dropped her hot lasagna casserole directly onto our welcome mat in utter shock, while my father-in-law asked if we were operating an illegal after-hours nightclub. We spent two hours cleaning marinara sauce out of our carpet in total silence.",
        "tags": ["#shorts", "#reddit", "#tifu", "#inlaws", "#smarthomefail"]
    },
    {
        "id": "short_149",
        "subreddit": "r/maliciouscompliance",
        "author": "u/CustomerDiagnosticWrench",
        "time_str": "10 hr. ago",
        "upvotes": "47.2k",
        "comments": "2.4k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Client screamed that our hourly diagnostic fee was a 'scam' and demanded we only perform work on what he specifically instructed. So his engine seized",
        "body": "I manage an independent specialty automotive repair shop in Ohio. A notoriously stubborn client brought his turbocharged sports sedan in for a basic twenty-dollar oil change. While my lead technician was draining the oil, he noticed that the client's serpentine belt was shredding into ribbons and the water pump pulley was vibrating violently, mere minutes away from catastrophic failure. I called the client to advise him that for a thirty-minute diagnostic inspection, we could replace the belt and save his engine. He exploded over the phone, screaming: 'You mechanics are all con artists trying to upsell me! I didn't authorize a single second of inspection! You do my oil change and nothing else!' Following his explicit written instructions, we changed his oil, wiped his dipstick, and parked his vehicle outside. Exactly three miles down the highway, his shredded belt snapped, his water pump ceased spinning, and his engine block overheated and warped beyond repair. He had to pay us six thousand dollars for a complete engine replacement.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#mechaniclife", "#instantkarma"]
    },
    {
        "id": "short_150",
        "subreddit": "r/pettyrevenge",
        "author": "u/LibraryDeskHogKarma",
        "time_str": "6 hr. ago",
        "upvotes": "53.8k",
        "comments": "3.1k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Law student reserved four private study carrels in the university library with empty binders for three hours, so I collected them all as library donations",
        "body": "During final examination week at our university law library, quiet study carrels with electrical power outlets are practically impossible to find. An arrogant second-year law student made a daily habit of walking through the quiet floor at eight AM, opening four adjacent study desks, laying an empty spiral notebook and an empty plastic water bottle on each desk, and then vanishing to attend lectures and socialize at the student center until noon. Desperate students were wandering the aisles with heavy textbooks looking for anywhere to sit. At ten-thirty AM, after confirming on security logs that nobody had touched the desks for two and a half hours, I walked over with a canvas library cart. I gathered all four empty notebooks, pens, and binders, and delivered them to the library front desk circulation supervisor as lost-and-found materials. Four exhausted nursing students immediately sat down to study. When the law student finally strolled back at one PM holding an iced latte, he found four students studying quietly in his row. He had to study on the floor.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#collegelife", "#instantjustice"]
    },
    {
        "id": "short_151",
        "subreddit": "r/AmItheAsshole",
        "author": "u/RestaurantWaterBillWar",
        "time_str": "14 hr. ago",
        "upvotes": "45.1k",
        "comments": "4.1k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for refusing to pay a twelve-dollar fee for a glass of tap water after a trendy restaurant refused to disclose the price on their menu?",
        "body": "Last Friday evening my partner and I tried out a newly opened farm-to-table artisanal restaurant downtown. When our server greeted us, she politely asked: 'Would you prefer sparkling or house filtered artisan water for the table?' I responded: 'Just standard house water is fine, thank you.' Throughout our ninety-minute meal, the server repeatedly refilled our water glasses from a sleek unmarked glass decanter without asking. When our final check arrived, there was a twelve-dollar charge listed as 'House Hydration Wellness Program.' When I asked the manager about the fee, he condescendingly explained that their water was infused with mountain quartz crystals and passed through a reverse-osmosis filtration process, making it a premium beverage product. I pointed out that the word water was never listed on their menu and that charging twelve dollars for city water without disclosing the fee was deceptive consumer fraud. I had him remove the charge before signing the bill. The manager told us we weren't a good fit for their dining concept. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#restaurantdrama", "#tippingculture"]
    },
    {
        "id": "short_152",
        "subreddit": "r/tifu",
        "author": "u/RobotLawnMowerPondFail",
        "time_str": "4 hr. ago",
        "upvotes": "68.9k",
        "comments": "3.8k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by setting up my automated robotic lawnmower's virtual GPS boundary fence two feet into our neighbor's ornamental koi pond",
        "body": "Last week I purchased an expensive automated robotic smart lawnmower that uses satellite GPS navigation to trim front and backyard turf without needing physical perimeter boundary wires. Setting up the mapping was done through a smartphone app where you walk the property line to establish a virtual geofence. In my eager rush, I miscalculated our boundary coordinates, tracing the perimeter line slightly across our neighbor's cedar border and directly into his five-thousand-dollar ornamental koi fish pond. Yesterday afternoon, while I was at work, the smart mower dutifully executed its scheduled two PM cutting cycle. It rolled smoothly down our sloped yard, navigated around an oak tree, and confidently drove straight off the rocky ledge into four feet of murky pond water. The robotic mower's lithium battery began bubbling frantically, sending electrical bubbles across the water while the neighbor's prize-winning Japanese koi fish swam around it in sheer confusion. I had to put on fishing waders and rescue two thousand dollars of soaked electronics while my neighbor watched with folded arms.",
        "tags": ["#shorts", "#reddit", "#tifu", "#gardeningfail", "#instantregret"]
    },
    {
        "id": "short_153",
        "subreddit": "r/maliciouscompliance",
        "author": "u/PrintCountBureaucrat",
        "time_str": "9 hr. ago",
        "upvotes": "42.8k",
        "comments": "2.3k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Operations director announced that all color printing must have executive approval to save toner. So we sent sixty executive requests a day",
        "body": "I work in commercial graphic production at an architectural engineering firm. Our firm recently hired an aggressive corporate operations director whose primary mission was trimming overhead expenses. His first executive memo decreed that under zero circumstances was any employee allowed to print in color without submitting a physical paper requisition form signed in blue ink by a corporate vice president, promising that unauthorized color toner use would result in formal reprimands. Our architectural design department prints hundreds of colored municipal blueprint maps, electrical schematics, and structural elevations every single day for city building permit submissions. Complying with his directive, our team of twenty engineers drafted individual paper approval slips for every single draft schematic, color-coded diagram, and elevation sketch. Every thirty minutes, an engineer marched into the vice president's corner office demanding a blue-ink signature. By Thursday afternoon, the executive had spent twelve hours signing paper print requests while missing three board meetings. The vice president called the director into his office and revoked the printing rule permanently.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacerevenge", "#corporateculture"]
    },
    {
        "id": "short_154",
        "subreddit": "r/pettyrevenge",
        "author": "u/FlightReclinerBlocker",
        "time_str": "8 hr. ago",
        "upvotes": "51.2k",
        "comments": "2.8k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Passenger in front of me aggressively slammed his seat back into my knees the second the wheels left the runway, so I turned on his overhead air vent at maximum blast",
        "body": "I am six-foot-six and have exceptionally long legs, so commercial airplane seating is a delicate exercise in endurance. On a recent regional flight, the passenger seated in row 14 slammed his seat backward with such violent force during initial takeoff ascent that the plastic tray table slammed directly into my patella kneecap, nearly spilling my hot coffee. When I politely tapped his shoulder and asked if he could recline gently or leave an inch of space so my joints weren't crushed, he sneered loudly: 'I paid for a reclining seat and I am going to use every single millimeter of it, buy first class if you're tall.' Luckily, I had direct physical reach over the top of his headrest. I reached up and twisted his personal overhead circular air nozzle directly toward his bald scalp, cranking the cold climate control jet to maximum hurricane velocity. For the next three hours, freezing sub-zero cabin air blasted his forehead. He wrapped his winter scarf around his ears and shivered for the entire flight.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#airplanetravel", "#instantkarma"]
    },
    {
        "id": "short_155",
        "subreddit": "r/AmItheAsshole",
        "author": "u/DogParkLeashWar",
        "time_str": "12 hr. ago",
        "upvotes": "46.3k",
        "comments": "3.9k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for telling a woman she couldn't host her child's fourth birthday party inside our neighborhood fenced off-leash dog park?",
        "body": "Our municipal community park features a large double-gated, fenced-in turf dog park built exclusively for neighborhood canines to run and exercise off-leash. Last Saturday afternoon, while nearly twenty large dogs were happily chasing balls, a woman entered through the safety gates carrying balloons, folding lawn chairs, and a decorated chocolate birthday cake, setting up a folding table in the center of the lawn for her toddler's fourth birthday party. Within two minutes, three curious golden retrievers ran over to investigate, happily licking the frosting off the cake and knocking over a stack of juice boxes. The mother began screaming hysterically, threatening to sue the dog owners and demanding that everyone immediately put their pets on leashes so the toddlers could play tag safely. I stepped in and informed her that the park was designated exclusively for dogs, not human children's birthday banquets, and asked her to move to the public picnic pavilion fifty feet away. She called me a monster who hates children. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#dogparkdrama", "#entitledparents"]
    },
    {
        "id": "short_156",
        "subreddit": "r/tifu",
        "author": "u/FakeTanBedDisaster",
        "time_str": "3 hr. ago",
        "upvotes": "70.4k",
        "comments": "4.2k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by applying two full coats of dark sunless tanning foam right before sweating through a ninety-minute hot yoga class in a white gym shirt",
        "body": "Yesterday morning I decided to give myself a golden bronzed complexion using a newly purchased bottle of extra-dark sunless self-tanning foam. The product packaging clearly recommended waiting eight hours before showering or engaging in strenuous physical activity. Being hopelessly impatient, I waited exactly forty-five minutes before putting on a crisp white athletic shirt and attending a ninety-minute heated power vinyasa yoga class where the studio was heated to one hundred and five degrees. Within ten minutes of downward dogs, rivers of dark brown synthetic pigment began pouring down my neck, face, and chest. My white shirt turned into a splotchy, muddy disaster resembling a swamp creature, while puddles of orange sweat pooled on my borrowed white studio yoga mat. The person next to me quietly pulled their towel away in horror, thinking I was experiencing a severe medical breakdown. I had to leave class early, sprinting to my car while dripping streaks of liquid bronze across the studio lobby floor.",
        "tags": ["#shorts", "#reddit", "#tifu", "#gymfail", "#instantregret"]
    },
    {
        "id": "short_157",
        "subreddit": "r/maliciouscompliance",
        "author": "u/CustomerServiceReturnReceipt",
        "time_str": "11 hr. ago",
        "upvotes": "45.9k",
        "comments": "2.3k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Customer yelled that our return policy 'strictly requires testing every electronic item before refund.' So I tested his three hundred items one by one",
        "body": "I work customer service at a major regional electronics and wholesale home goods department store. A notoriously abrasive customer brought in four massive shopping carts packed with over three hundred items he had purchased during our post-holiday clearance sale, demanding an immediate cash refund. When I began scanning the receipts to process his return in bulk, he slammed his fist on the counter and yelled: 'Your store policy manual says technicians must test and verify all electronic merchandise before issuing cash! I want you to follow your company rules to the letter!' I looked at his printed handbook quote, smiled politely, and retrieved our diagnostic electrical testing multimeter from the back. I slowly opened every single box, plugged each electronic gadget into our testing outlet, verified battery continuity, and filled out a manual verification slip for every single item. He realized his mistake after twenty minutes, but per his demand, I took four full hours to inspect all three hundred gadgets. He missed his afternoon flight.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#retailhell", "#instantkarma"]
    },
    {
        "id": "short_158",
        "subreddit": "r/pettyrevenge",
        "author": "u/ApartmentBassSilencer",
        "time_str": "7 hr. ago",
        "upvotes": "52.7k",
        "comments": "2.8k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Upstairs neighbor blasted heavy subwoofer bass at 2 AM every single weeknight, so I taped an electric massage gun to my ceiling right under his bed",
        "body": "I live on the third floor of a vintage apartment building with notoriously thin floorboards. My upstairs neighbor installed a massive commercial subwoofer directly on his bedroom floorboards and made a routine of playing bass-heavy club music until three AM on weeknights. I spoke to him four times, left polite notes, and reported him to building management, but he just laughed and told me to buy earplugs. After losing three consecutive nights of sleep before a major corporate certification exam, I engineered an acoustic solution. I took an industrial high-torque percussive electric massage gun, duct-taped it securely to the top of an extendable painting pole, and wedged the pulsating rubber massage head flush against the ceiling drywall directly beneath his master bed frame. At seven AM sharp, right as he finally collapsed into bed after his late-night party, I turned the massage gun on high speed. The relentless low-frequency vibration rattled his entire bed frame like a diesel engine. He unplugged his subwoofer that afternoon.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#apartmentliving", "#instantjustice"]
    },
    {
        "id": "short_159",
        "subreddit": "r/AmItheAsshole",
        "author": "u/BridalHairUndertonesWar",
        "time_str": "13 hr. ago",
        "upvotes": "44.8k",
        "comments": "3.7k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for kicking my sister out of my bridal party after she demanded I dye my natural platinum hair brown so she would stand out as the maid of honor?",
        "body": "I am getting married this winter at a historic mountain lodge. I have naturally pale Scandinavian platinum blonde hair that I have worn long my entire life. My older sister, whom I asked to be my maid of honor, sat me down last week with a stack of bridal magazine tear-sheets to discuss our wedding aesthetic. She casually announced that because she has dark brown hair, having a blonde bride standing next to her would create an unbalanced aesthetic contrast in our professional photographs. She demanded that I visit a salon and dye my natural hair dark chocolate brown for the wedding, claiming that as my older sister and maid of honor, she deserved to be the visual centerpiece of the altar. When I burst out laughing thinking it was a joke, she became hysterical, calling me selfish and refusing to try on her bridesmaid dress. I immediately removed her from the bridal party and gave the role to my best friend. My mother called crying, demanding I apologize. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#weddingdrama", "#bridezilla"]
    },
    {
        "id": "short_160",
        "subreddit": "r/tifu",
        "author": "u/SmartDoorLockLockoutFail",
        "time_str": "2 hr. ago",
        "upvotes": "73.2k",
        "comments": "5.1k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by installing an automated biometric smart door lock that immediately locked me outside in my boxer shorts while taking out the midnight trash",
        "body": "Yesterday afternoon I proudly installed a high-tech smart biometric deadbolt on our front door that unlocks via fingerprint recognition and mobile phone Bluetooth. The device had a security feature labeled 'instant auto-lock' that engaged the titanium bolt five seconds after the door closed. At eleven-forty-five PM, right before heading to bed, I decided to quickly slip outside to dump a bag of kitchen trash into our curbside bin, wearing nothing but a pair of plaid cotton boxer shorts. What I failed to account for was that my fingertips were completely coated in slippery chicken cooking grease from dinner, and my smartphone was charging on my nightstand. The heavy front door clicked shut behind me. When I pressed my greasy thumb against the biometric scanner, the sensor beeped three times in failure and entered a thirty-minute security lockout. I had to spend forty-five minutes shivering in forty-degree autumn wind hiding behind an ornamental potted fern while waiting for an emergency locksmith. My neighbors will never look at me the same way.",
        "tags": ["#shorts", "#reddit", "#tifu", "#smarthomefail", "#epicfail"]
    }
]

build_batch(8, "2026-11-15", b8_data)
