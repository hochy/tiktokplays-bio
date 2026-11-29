#!/usr/bin/env python3
"""
Generates Batch 9 (short_161 to short_180) for @TiktokPlaysGames.
Target week: Sunday Nov 22 to Saturday Nov 28, 2026.
Associated Longform Anchor Compilations: Vol. 17 & Vol. 18.
"""

import json
import datetime
from pathlib import Path

def generate_slots(start_date_str: str, batch_num: int):
    start_dt = datetime.date.fromisoformat(start_date_str)
    daily_times = [
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 1: Sun Nov 22
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 2: Mon Nov 23
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 3: Tue Nov 24
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 4: Wed Nov 25
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 5: Thu Nov 26 (Thanksgiving)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")], # Day 6: Fri Nov 27 (Black Friday)
        [("10:00 AM", "10", "00"), ("4:00 PM", "16", "00")],                          # Day 7: Sat Nov 28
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

b9_raw = [
    {
        "id": "short_161",
        "subreddit": "r/maliciouscompliance",
        "author": "u/TurnstileEnforcer",
        "time_str": "6 hr. ago",
        "upvotes": "48.2k",
        "comments": "2.9k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Corporate director told me 'If anyone arrives one second after 8:30 AM, lock the glass doors.' So I locked him out in the freezing rain",
        "body": "I manage front-desk security at a corporate financial advisory firm. Our regional vice director sent an all-staff email declaring zero tolerance for tardiness. He instructed me in writing that at precisely eight-thirty AM, I was to engage the electromagnetic deadbolts on our double glass entrance and admit no one without an official written reprimand signed by department heads. The following freezing Monday morning, sleet was pouring horizontally across our plaza. At eight-thirty-one AM, the director arrived carrying a cardboard tray of four caramel macchiatos. He reached for the polished door handle, found it rigidly locked, and banged violently on the glass gesturing for me to buzz him in. I pointed at our calibrated wall clock, held up his laminated directive, and slid the reprimand paperwork through the mail drop slot. He had to stand shivering on the wet concrete for twenty-five minutes while his vice president arrived to sign his tardiness slip. The policy was rescinded by lunchtime.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#instantkarma", "#workplacedrama"]
    },
    {
        "id": "short_162",
        "subreddit": "r/pettyrevenge",
        "author": "u/SubwooferNemesis",
        "time_str": "9 hr. ago",
        "upvotes": "53.1k",
        "comments": "3.4k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Upstairs neighbor shook my ceiling with heavy bass at 2 AM, so I taped my phone to a broom handle and scheduled emergency siren alarms",
        "body": "My upstairs neighbor produces amateur EDM beats and routinely blasted low-frequency bass through our shared ceiling until three AM on worknights. Whenever I knocked politely, he would yell through the peephole that music was his constitutional right to creative expression. After three consecutive nights of zero sleep, I taped an old smartphone to the bristles of a wooden broom handle and wedged it tightly against my bedroom ceiling directly underneath his headboard. I programmed twenty repeating piercing emergency alarm tones to blast at full volume starting at six-thirty AM sharp, exactly twenty minutes after his late-night sessions concluded. When he stomped down looking like a zombie demanding to know what that intolerable high-pitched screeching was, I told him high-frequency sound design was my personal morning creative expression. He bought studio monitoring headphones that afternoon.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#neighborwars", "#instantjustice"]
    },
    {
        "id": "short_163",
        "subreddit": "r/AmItheAsshole",
        "author": "u/DestinationWeddingWalkout",
        "time_str": "11 hr. ago",
        "upvotes": "61.4k",
        "comments": "4.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for booking my own private beach villa after the bride assigned me to sleep on a living room air mattress?",
        "body": "My college roommate invited me to be a groomsman for his luxury destination wedding in Costa Rica. All seven groomsmen paid fifteen hundred dollars each toward a massive cliffside rental villa under the clear agreement that everyone had private ensuite ocean-view rooms. When I arrived after twelve hours of international travel, the groom informed me that his bride's three sorority sisters wanted the remaining suites, so he had set up a twin inflatable air mattress in the open living room near the kitchen pantry for me. When I asked for my fifteen-hundred-dollar share back, he said the villa was non-refundable and that a real brother supports the bride's aesthetic. I immediately walked out, booked an oceanfront bungalow at the resort next door on my own card, and declined to attend their rehearsal dinner. His bride called me an entitled party pooper. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#weddingdrama", "#bridezilla"]
    },
    {
        "id": "short_164",
        "subreddit": "r/tifu",
        "author": "u/SuperGlueToothDisaster",
        "time_str": "5 hr. ago",
        "upvotes": "72.3k",
        "comments": "5.1k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by trying to fix my loose dental crown with industrial cyanoacrylate glue right before a televised job interview",
        "body": "Three hours before a live televised panel interview for an executive marketing role, my front porcelain molar crown popped loose while chewing on an almond. In pure panic, I googled DIY emergency dental fixes and saw a forum post claiming cyanoacrylate super glue was chemically identical to medical adhesive. I grabbed a tube of industrial maximum-bond gel from my workshop toolbox and squeezed what I thought was a microscopic droplet onto the peg. The moment I pressed the crown against my gumline, excess glue squirted across my top palate, instantly cementing my upper lip, tongue tip, and front gum together in a permanent rock-hard bond. I had to conduct a forty-minute high-stakes executive presentation through clenched teeth like a terrified ventriloquist puppet while drool slowly leaked out the corner of my mouth. The interviewers asked if I was experiencing an acute allergic stroke.",
        "tags": ["#shorts", "#reddit", "#tifu", "#epicfail", "#cringe"]
    },
    {
        "id": "short_165",
        "subreddit": "r/maliciouscompliance",
        "author": "u/StrictSafetyInspector",
        "time_str": "8 hr. ago",
        "upvotes": "39.8k",
        "comments": "2.2k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Plant manager yelled 'Follow the OSHA safety checklist word-for-word or get written up!' So I halted the sixty-million-dollar assembly line",
        "body": "I work quality control inspection at an automated automotive parts stamping facility. To speed up daily throughput numbers, the plant supervisor routinely pressured technicians to bypass the sixty-point pre-shift safety verification protocol. When I flagged an uncalibrated robotic press arm during our safety meeting, he slammed his clipboard on the table and yelled: 'If you want to play by the textbook, follow every single sub-clause word for word and see how your shift bonus looks!' That afternoon, clause forty-three mandated shutting down the main conveyer if the ambient exhaust temperature rose above ninety-two degrees. It hit ninety-three. I pulled the red emergency stop cord, shutting down eighty automated robotic welding cells and freezing sixty million dollars of vehicle production for six hours. Corporate safety auditors reviewed my logs and awarded me an exemplary compliance bonus while the manager was reassigned.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacesafety", "#instantkarma"]
    },
    {
        "id": "short_166",
        "subreddit": "r/pettyrevenge",
        "author": "u/ShoppingCartDefender",
        "time_str": "10 hr. ago",
        "upvotes": "44.6k",
        "comments": "2.6k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Entitled driver pushed his metal shopping cart against my driver's door, so I zip-tied three carts to his door handles",
        "body": "I was sitting quietly in my parked car eating lunch in a crowded grocery store lot. A guy in an oversized luxury SUV parked next to me, unloaded two bags into his trunk, and casually shoved his empty metal shopping cart directly against my driver side front fender rather than walking ten yards to the cart corral. When I rolled down my window and asked him why he shoved a cart against my car, he smirked and said: 'That's what store baggers are paid for, mind your own business.' I keep heavy-duty industrial UV-resistant zip ties in my glove compartment for cable management. While he walked back into the store to buy a cup of coffee, I looped three heavy wire shopping carts around his driver, passenger, and tailgate handles with industrial zip ties, trimming the tails flush so they couldn't be pulled by hand. He had to spend forty-five minutes begging a butcher for wire cutters.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#shoppingcartkarma", "#instantjustice"]
    },
    {
        "id": "short_167",
        "subreddit": "r/AmItheAsshole",
        "author": "u/FamilyRecipeGuard",
        "time_str": "12 hr. ago",
        "upvotes": "52.3k",
        "comments": "3.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for refusing to give my sister-in-law my late grandmother's secret holiday pie recipe after she monetized it on TikTok?",
        "body": "My late grandmother left me her handwritten leather-bound recipe ledger containing our family's seventy-year-old Dutch spiced apple pie formula. Last Thanksgiving, my sister-in-law begged for the ingredients list, promising it was just for her personal holiday dinner. Three months later, I discovered she had filmed a four-part sponsored TikTok video series claiming the recipe as her own original creation, racking up two million views and promoting a commercial cookware brand with affiliate links. When she texted me last week asking for our family's proprietary pumpkin cheesecake recipe for her upcoming sponsored Christmas vlog, I told her she was an exploitative content thief and blocked her number. My brother says I'm being selfish and holding back family entrepreneurship. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#familydrama", "#influencerfail"]
    },
    {
        "id": "short_168",
        "subreddit": "r/tifu",
        "author": "u/MotionSensorDisaster",
        "time_str": "4 hr. ago",
        "upvotes": "68.9k",
        "comments": "4.4k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by installing automated 2000-lumen stadium floodlights in my backyard to deter stray raccoons",
        "body": "Raccoons were raiding my vegetable garden, so I bought two commercial-grade LED motion-sensor floodlights designed for airport runways and mounted them above my patio deck. What I failed to read in the instruction manual was that the sensitivity threshold was set to maximum seismic vibration. At two-thirty AM, our neighbor's golden retriever scratched himself against the wooden property fence. Both floodlights fired up with forty thousand combined lumens of cold blue blinding daylight, projecting a razor-sharp shadow of my bedroom window directly into our town mayor's master bedroom across the street. The automated spotlights strobed like a rave party for forty uninterrupted minutes while the neighborhood crows began singing morning chirps in pitch-black night thinking sunrise had occurred. Five squad cars arrived with officers wearing sunglasses.",
        "tags": ["#shorts", "#reddit", "#tifu", "#suburbia", "#epicfail"]
    },
    {
        "id": "short_169",
        "subreddit": "r/maliciouscompliance",
        "author": "u/HourlyBilledLawyer",
        "time_str": "7 hr. ago",
        "upvotes": "45.7k",
        "comments": "2.7k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Demanding client told our law firm 'Bill me for every single second of communication, I don't care.' So we billed him sixty thousand dollars",
        "body": "I am a junior litigation associate at a commercial contract boutique. An abrasive hedge fund manager retained our partner for an acquisition dispute and began calling our office cell phones at all hours of the weekend. When our managing partner politely suggested batching his inquiries into a weekly scheduled status memo to save fees, the client sneered: 'My time is worth fifty grand an hour! Call, text, or email me whenever you blink and bill every microsecond, I don't care about money!' We took him at his exact word. Per our retainer agreement, every voicemail, one-line text message, and five-second confirmation acknowledgment was logged in minimum six-minute billing increments at eight hundred dollars an hour. Over six weeks, our firm generated four hundred and twenty separate communication entries totaling sixty-two thousand dollars in billables. He paid the invoice silently and never texted after five PM again.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#lawyerlife", "#instantkarma"]
    },
    {
        "id": "short_170",
        "subreddit": "r/pettyrevenge",
        "author": "u/SeatSwapDenier",
        "time_str": "13 hr. ago",
        "upvotes": "58.4k",
        "comments": "4.1k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Passenger demanded my window seat on a 14-hour transpacific flight, so I kept the window shade cracked open during morning sunrise",
        "body": "I paid a hundred and eighty extra dollars for seat 12A, an extra-legroom window seat on an overnight flight from San Francisco to Tokyo. As soon as boarding completed, a man in 34E in the very back middle row walked up and aggressively demanded I swap seats so he could sit next to his business partner. When I politely declined, he scoffed loudly, told the flight attendant I was selfish, and spent three hours loudly groaning every time I adjusted my posture. At hour nine, over the northern Pacific, our flight entered bright morning sunrise at thirty-five thousand feet. He had finally fallen sound asleep with no eye mask on. I gently lifted my window shade three inches, casting a laser-focused beam of blinding high-altitude equatorial sunlight directly across his face. He spent the remaining five hours tossing and turning under a thin synthetic blanket.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#airlinestories", "#instantkarma"]
    },
    {
        "id": "short_171",
        "subreddit": "r/AmItheAsshole",
        "author": "u/PotluckFairnessGuard",
        "time_str": "8 hr. ago",
        "upvotes": "47.9k",
        "comments": "3.3k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for taking all three briskets home from the office potluck after a coworker tried to pack them into Tupperware before lunch started?",
        "body": "I spent fourteen hours overnight smoking three USDA prime beef briskets on my offset wood smoker for our department annual Thanksgiving potluck. I brought them into the office breakroom wrapped in butcher paper at eleven AM. Twenty minutes before our scheduled lunch start, I walked into the kitchenette and found our department receptionist loading twelve whole pounds of hot sliced brisket into six oversized plastic storage containers she brought from home. When I asked what she was doing, she cheerfully explained she was packing family dinners for her adult sons because 'there would be plenty of potato salad left for everyone else.' I immediately picked up all three brisket trays, walked back to my desk, and texted the team to come to my private cubicle to eat directly. The receptionist complained to HR that I created a hostile, exclusive dining environment. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#workplacedrama", "#foodthief"]
    },
    {
        "id": "short_172",
        "subreddit": "r/tifu",
        "author": "u/EspressoGrindDisaster",
        "time_str": "6 hr. ago",
        "upvotes": "63.2k",
        "comments": "3.9k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by filling my smart commercial espresso machine with dark chocolate malted milk balls instead of roasted coffee beans",
        "body": "Early yesterday morning before my morning caffeine kicked in, I refilled our kitchen's commercial conical burr espresso grinder. We keep two identical clear glass canisters on our counter: one containing dark Italian roast coffee beans, and the other containing dark chocolate covered malted milk balls. I dumped an entire pound of chocolate candies into the hopper, locked the portafilter into the group head, and pressed the nine-bar high-pressure double shot extraction button. The hardened steel burrs pulverized the chocolate and malt into a molten, sticky, tar-like sludge that instantly choked the sixteen-hundred-watt pump. Boiling chocolate erupted out of the steam wand, spraying thirty square feet of white quartz kitchen cabinets, ceiling, and appliances with hot sugary chocolate paste. The repair technician laughed for five minutes and handed me an eight-hundred-dollar replacement bill.",
        "tags": ["#shorts", "#reddit", "#tifu", "#coffeeaddict", "#epicfail"]
    },
    {
        "id": "short_173",
        "subreddit": "r/maliciouscompliance",
        "author": "u/StrictPencilAuditor",
        "time_str": "10 hr. ago",
        "upvotes": "42.1k",
        "comments": "2.4k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "School superintendent mandated 'Every single administrative supply requisition under $5 requires physical committee approval.' So we submitted 800 forms",
        "body": "Our new school district superintendent wanted to micromanage budget leaks, so she decreed that even minor classroom supply purchases under five dollars required a three-page physical requisition form signed by our four-member curriculum board. When teachers complained that buying dry-erase markers and paperclips was now gridlocked, she replied in our staff meeting: 'Fiscal discipline begins with individual pencils.' Over the following two weeks, seventy teachers submitted eight hundred separate three-page carbon copy requisition slips: one slip for a single twelve-cent box of staples, one for a fifteen-cent eraser, and one for a three-cent sheet of poster board. By Thursday afternoon, her administrative office was inundated with twenty-four hundred physical documents stacked four feet high across her boardroom mahogany table. The policy was replaced with a monthly petty cash fund.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#schoolhumor", "#instantkarma"]
    },
    {
        "id": "short_174",
        "subreddit": "r/pettyrevenge",
        "author": "u/CarWashSprayerKarma",
        "time_str": "11 hr. ago",
        "upvotes": "54.8k",
        "comments": "3.6k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Tailgater rode four inches from my bumper with his high beams on, so I held down my windshield washer fluid for two straight miles",
        "body": "I was driving fifty-five miles an hour on a two-lane rural highway in the right lane. A lifted diesel pickup truck pulled up behind me, riding four inches off my rear bumper with high-intensity illegal LED light bars blinding all three of my mirrors. There was a completely open passing lane on the left, but he refused to overtake, laying on his horn to force me into the gravel shoulder. My station wagon features four high-pressure aerodynamic windshield washer nozzles aimed slightly high. I held down the washer toggle continuously for three minutes, releasing an uninterrupted pressurized aerosol mist of bright blue soapy solvent over the roof of my car directly onto his immaculate polished chrome windshield. Every time he turned on his wipers, the high-speed air currents smeared sticky soap bubbles across his view. He backed off two hundred yards.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#roadrage", "#instantjustice"]
    },
    {
        "id": "short_175",
        "subreddit": "r/AmItheAsshole",
        "author": "u/ThanksgivingSeatRebel",
        "time_str": "9 hr. ago",
        "upvotes": "49.6k",
        "comments": "3.7k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for leaving my in-laws' Thanksgiving dinner after being seated at a plastic folding table in the unheated garage?",
        "body": "My husband and I drove five hours to spend Thanksgiving with his extended family at his parents' five-thousand-square-foot home. When dinner was announced, his mother seated all thirty blood relatives at two enormous mahogany dining tables decorated with fine china. She then escorted me, her daughter's new boyfriend, and two ten-year-old distant cousins out to a plastic picnic table set up in their unheated concrete garage between two parked lawnmowers, serving us on paper plates. When I asked why we were eating in forty-degree cold, she said the main dining room was reserved for biological family and married couples of ten years or longer. I took my coat, kissed my husband goodbye, and drove to a nearby Cracker Barrel to eat holiday ham in warm comfort. My mother-in-law says I humiliated the family. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#inlawsfromhell", "#thanksgivingdrama"]
    },
    {
        "id": "short_176",
        "subreddit": "r/tifu",
        "author": "u/AirDropCatDisaster",
        "time_str": "5 hr. ago",
        "upvotes": "71.2k",
        "comments": "4.9k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by accidentally AirDropping a photo of my hairless sphynx cat taking a bath to an entire packed commuter subway car",
        "body": "Yesterday during evening rush hour on the Boston subway, I took a funny photo of my newly adopted hairless sphynx cat sitting soaking wet in a pink plastic washbasin. I attempted to AirDrop the picture to my wife who was sitting across the subway car. What I failed to realize was that my AirDrop settings were set to 'Everyone' and that our crowded commuter car had thirty passengers with unlocked iPhones. The moment I tapped send, sixty smartphones simultaneously pinged with an incoming image preview. Because a wet hairless cat with wrinkled pink skin and no fur bears a startling, undeniable resemblance to an unmentionable human anatomical organ, half the carriage gasped in pure horror. An elderly woman dropped her knitting basket, and a transit police officer stepped between cars to investigate who was transmitting obscene biological contraband. I had to show the officer live pictures of my cat.",
        "tags": ["#shorts", "#reddit", "#tifu", "#subwaychronicles", "#epicfail"]
    },
    {
        "id": "short_177",
        "subreddit": "r/maliciouscompliance",
        "author": "u/WarehouseClockHero",
        "time_str": "8 hr. ago",
        "upvotes": "43.5k",
        "comments": "2.8k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "Operations manager told forklift drivers 'Do not touch a single pallet without written dispatch sign-off.' So sixty trucks sat idle",
        "body": "I drive a high-reach forklift at an international retail logistics hub. To curb shipping routing errors, our new operations supervisor announced that under zero circumstances was any forklift operator permitted to stage or load a shipping pallet without a physical hard-copy manifest signed in ink by the shift dispatcher. When we warned him that dispatchers were frequently away reviewing customs paperwork, he barked: 'No signature, no movement, end of discussion.' The very next morning during our peak Black Friday fulfillment surge, our sole dispatcher took an unscheduled ninety-minute medical emergency leave. Eighty forklift operators parked their vehicles in a neat line in the staging bay, turned off their engines, and folded their arms. Sixty commercial semi-trucks backed up three miles onto the interstate highway. The operations manager was demoted to inventory tracking.",
        "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#logistics", "#instantkarma"]
    },
    {
        "id": "short_178",
        "subreddit": "r/pettyrevenge",
        "author": "u/ConferenceRoomSquatter",
        "time_str": "12 hr. ago",
        "upvotes": "51.7k",
        "comments": "3.2k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "Arrogant executive stole our reserved conference room for an 'urgent call', so I scheduled recurring automated air conditioning resets",
        "body": "My engineering team booked our floor's primary boardroom three weeks in advance to pitch a critical product redesign to investors. Five minutes before our presentation, a visiting senior vice president barged in, set his laptop on the center table, and told us to find an open hallway bench because he had an urgent fifteen-minute check-in call with his stockbroker. When our scheduled start passed and he refused to leave, I remembered that our company's smart building HVAC interface was accessible via internal IP on our engineering laptops. I set the boardroom thermostat to sixty-two degrees and triggered maximum air exchange blower velocity directly above his leather chair. Within twenty minutes, the room was a freezing wind tunnel. He had to wrap his suit jacket around his ears and finish his phone call shivering in the corridor.",
        "tags": ["#shorts", "#reddit", "#pettyrevenge", "#corporatelife", "#instantjustice"]
    },
    {
        "id": "short_179",
        "subreddit": "r/AmItheAsshole",
        "author": "u/BlackFridayLineDefender",
        "time_str": "7 hr. ago",
        "upvotes": "59.1k",
        "comments": "4.5k",
        "voice": "en-US-BrianNeural",
        "voice_id": "pNInz6obpgDQGcFmaJgB",
        "title": "AITA for reporting a woman who paid three homeless men twenty dollars each to cut to the front of a Black Friday electronics line?",
        "body": "I stood in line outside an electronics retailer for nine hours in freezing temperatures to purchase a discounted gaming laptop for my younger brother's college graduation. At four-thirty AM, thirty minutes before doors opened, a woman arrived in a luxury SUV, handed three unhoused men twenty dollars each, and instructed them to push their way into the very front of the line claiming they were holding her spot since midnight. She then walked up with three shopping carts, pushed past thirty exhausted people who had camped out all night, and told the crowd that paid proxy line services were legal in capitalism. I immediately flagged the store general manager and two municipal police officers, showing them timestamped security camera footage of the cash transaction in the parking lot. Police removed her and banned her from the retail property. Am I the jerk?",
        "tags": ["#shorts", "#reddit", "#aita", "#blackfriday", "#instantkarma"]
    },
    {
        "id": "short_180",
        "subreddit": "r/tifu",
        "author": "u/RoboticLawnmowerEscapade",
        "time_str": "3 hr. ago",
        "upvotes": "76.4k",
        "comments": "5.3k",
        "voice": "en-US-ChristopherNeural",
        "voice_id": "VR6AewLTigWG4xSOukaG",
        "title": "TIFU by forgetting to set boundary perimeter wires on my automated AI robotic lawnmower",
        "body": "Last weekend I bought an automated GPS-guided robotic lawnmower and decided to let it run its initial mapping cycle while I went inside to watch football. What I neglected to install was the radio-frequency perimeter boundary wire along my unfenced front property line. The autonomous lawnmower completed my front yard in forty minutes, decided my neighbor's pristine championship putting green lawn was an unmapped sector, and smoothly crossed the asphalt street. It proceeded to mow a four-foot wide diagonal strip through the city mayor's championship hybrid Bermuda grass, shaved fifty prize-winning hybrid tea roses in his wife's botanical garden bed, and ended its journey wedged beneath our local police chief's parked patrol cruiser in his private driveway. I have been sentenced to forty hours of municipal community gardening service.",
        "tags": ["#shorts", "#reddit", "#tifu", "#lawncare", "#epicfail"]
    }
]

def main():
    slots = generate_slots("2026-11-22", 9)
    for i, story in enumerate(b9_raw):
        slot = slots[i]
        story["scheduled_slot"] = f"Day {slot['day_index']} - {slot['yt_time']}"
        story["schedule"] = slot
        story["related_vol"] = slot["related_vol"]
        
    out_file = Path("/home/jeremy/Documents/antigravity/keen-rutherford/toolkit/batch_stories_batch9_20.json")
    out_file.write_text(json.dumps(b9_raw, indent=2), encoding="utf-8")
    print(f"🎉 Generated Batch 9 with {len(b9_raw)} curated stories at {out_file}")

if __name__ == "__main__":
    main()
