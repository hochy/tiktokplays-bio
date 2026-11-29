#!/usr/bin/env python3
"""
Dynamic Story Generator & Slot Assigner for @TiktokPlaysGames
Generates curated, viral, retention-optimized Reddit stories for any Batch number,
calculating the exact 7-day schedule slots starting from a target Sunday.
"""

import json
import datetime
from pathlib import Path

BATCH_STORIES = {
    3: [
        {
            "id": "short_41",
            "subreddit": "r/AmItheAsshole",
            "author": "u/BridalBudgetDrama",
            "time_str": "8 hr. ago",
            "upvotes": "42.8k",
            "comments": "3.5k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "AITA for refusing to pay for my sister-in-law's destination bachelorette party after she uninvited me?",
            "body": "My future sister-in-law asked me to put her five-thousand-dollar luxury villa rental in Cabo on my credit card because I had travel points, promising the bridesmaids would reimburse me. Two weeks later, she sent out a revised itinerary and told me I was 'no longer a good fit' for the trip because she wanted an intimate friends-only vibe. When I immediately cancelled the villa reservation to get my deposit back, she had a complete meltdown. Her bridesmaids were furious that the villa was gone, and my brother called screaming that I ruined her dream trip. I told him if she wanted me to fund the vacation, she shouldn't have kicked me out of it. Am I the jerk?",
            "tags": ["#shorts", "#reddit", "#aita", "#weddingdrama", "#familyfeud"]
        },
        {
            "id": "short_42",
            "subreddit": "r/maliciouscompliance",
            "author": "u/ClockOutHero99",
            "time_str": "11 hr. ago",
            "upvotes": "51.2k",
            "comments": "2.9k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "Boss told me 'If you don't like our unpaid overtime policy, don't work a single second after 5 PM.' So I didn't",
            "body": "I manage client database migrations at a regional tech consultancy. My new director sent out a company-wide memo announcing salaried staff were expected to stay until 7 PM daily without overtime pay. When I politely pushed back during a team meeting, he sneered in front of everyone: 'If you're not a team player, pack up at five sharp and see how far that gets you.' The very next Friday at 4:59 PM, a critical production database server crashed mid-migration for our biggest client. At exactly 5:00 PM, I shut my laptop and left for a camping trip with zero cell service. On Monday morning, the client had canceled their contract, and the director was demoted.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplace", "#instantkarma"]
        },
        {
            "id": "short_43",
            "subreddit": "r/pettyrevenge",
            "author": "u/DrivewayBlockerNoMore",
            "time_str": "14 hr. ago",
            "upvotes": "38.7k",
            "comments": "1.8k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "Neighbor constantly parked his massive truck across my private driveway, so I ordered ten yards of bulk gravel",
            "body": "My neighbor has a giant lifted dually truck that he repeatedly parked angled across the mouth of my driveway. I asked him politely four times, left polite notes, and even offered to help him clear his garage. He just laughed and told me to buy a smaller car so I could squeeze through the grass. Last week, I ordered ten cubic yards of crushed gravel for my backyard landscaping project. I told the dump truck driver to drop the pile directly at the property line on my driveway apron, perfectly boxing his illegally parked rear bumper in with a six-foot mountain of rocks. He had to spend seven hours shoveling gravel in ninety-degree heat just to get his truck out.",
            "tags": ["#shorts", "#reddit", "#pettyrevenge", "#neighborwars", "#instantkarma"]
        },
        {
            "id": "short_44",
            "subreddit": "r/tifu",
            "author": "u/VoiceToTextDisaster",
            "time_str": "5 hr. ago",
            "upvotes": "57.4k",
            "comments": "4.2k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "TIFU by using voice-to-text to rant about my micro-managing boss while driving, and accidentally sending it to Slack",
            "body": "I was driving home after a brutal ten-hour shift where my micromanager asked for sixteen status updates on the same spreadsheet. Exhausted, I tapped voice-to-text on my phone intending to text my roommate, saying: 'Dave is an absolute clown who couldn't manage a lemonade stand, I swear he breathes over my neck just to feel alive.' My phone’s Bluetooth assistant misunderstood the prompt, opened the Slack mobile app, and posted the transcription directly into the company-wide General channel with over four hundred employees. Before I could pull over on the highway to delete it, Dave had already reacted with a thumbs-down emoji.",
            "tags": ["#shorts", "#reddit", "#tifu", "#cringe", "#workhumor"]
        },
        {
            "id": "short_45",
            "subreddit": "r/AmItheAsshole",
            "author": "u/FrozenMealExposer",
            "time_str": "9 hr. ago",
            "upvotes": "36.1k",
            "comments": "2.4k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "AITA for serving my vegan mother-in-law the exact store-bought frozen meal she claimed she loved, after she caught me in the kitchen?",
            "body": "Every holiday dinner, my mother-in-law makes a massive scene claiming my home-cooked meals are bland and insists on bringing her own 'secret artisanal vegan casserole.' She constantly insults my cooking in front of the entire extended family. Last Thanksgiving, I saw her secretly dumping a four-dollar frozen supermarket vegan lasagna into a ceramic dish in my kitchen. So this year, I bought five boxes of that exact same supermarket brand, baked them in matching disposable foil pans, and served them to everyone. When she tasted it, she smiled smugly and declared: 'See, finally someone learned how to season food!' I then brought out the empty cardboard packaging to show the table. Am I the jerk?",
            "tags": ["#shorts", "#reddit", "#aita", "#motherinlaw", "#instantkarma"]
        },
        {
            "id": "short_46",
            "subreddit": "r/maliciouscompliance",
            "author": "u/InspectorCall77",
            "time_str": "17 hr. ago",
            "upvotes": "44.9k",
            "comments": "2.6k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "Landlord told me to 'take my complaint to the city' when our water heater broke. So I called the city code inspector",
            "body": "Our apartment water heater broke in mid-January, leaving us with freezing ice water. When I requested emergency repairs, our cheap landlord told me heaters take weeks to source and texted: 'If you think you can get it fixed faster, take your complaint to the city.' So I did. I called the municipal housing inspector that afternoon. The inspector arrived within twenty-four hours, discovered the landlord had installed an unpermitted gas line with a carbon monoxide leak, and slapped the building with thirty thousand dollars in emergency code violations. The landlord was forced to put my entire floor up in a four-star hotel for three weeks while licensed crews replaced everything.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#landlordtrouble", "#justice"]
        },
        {
            "id": "short_47",
            "subreddit": "r/pettyrevenge",
            "author": "u/SeatKickerRevenge",
            "time_str": "12 hr. ago",
            "upvotes": "49.3k",
            "comments": "3.1k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "Flight passenger behind me kept violently kicking my seat to get me to move, so I ordered hot soup and reclined two inches",
            "body": "On a six-hour transcontinental flight, the guy sitting behind me decided to aggressively knee my backrest every thirty seconds because he wanted extra legroom for his laptop. I turned around and asked him twice to please stop kicking. He rolled his eyes, put on headphones, and kicked it harder. When the flight attendant came around with the beverage cart, I ordered a steaming bowl of hot tomato soup and a tall cup of hot tea. I adjusted my seat back exactly two inches—the legal recline allowed—and positioned my tray table. He was forced to close his laptop and sit frozen in complete silence for five hours because any sudden kick would splash hot tomato soup straight toward him.",
            "tags": ["#shorts", "#reddit", "#pettyrevenge", "#travelstories", "#karma"]
        },
        {
            "id": "short_48",
            "subreddit": "r/AskReddit",
            "author": "u/CorporateRealist21",
            "time_str": "7 hr. ago",
            "upvotes": "33.5k",
            "comments": "4.8k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "What is a workplace red flag that seems totally normal until you've worked there for six months?",
            "body": "When a company boasts that 'We're like a family here,' run as fast as you can. What that actually means is they expect unconditional loyalty, zero boundaries, and for you to tolerate emotional dysfunction without complaining. A healthy workplace is like a sports team: everyone has clear roles, gets paid fair market value for performance, and goes home to their actual families when the game is over. If your job asks you to attend unpaid mandatory team dinners on Friday nights, they aren't treating you like family—they're treating you like free labor.",
            "tags": ["#shorts", "#reddit", "#askreddit", "#workplace", "#truth"]
        },
        {
            "id": "short_49",
            "subreddit": "r/AmItheAsshole",
            "author": "u/SaveFileGuardian",
            "time_str": "16 hr. ago",
            "upvotes": "41.6k",
            "comments": "3.7k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "AITA for locking my gaming setup with a biometric padlock after my nephew deleted my 400-hour Elden Ring save?",
            "body": "I have a high-end custom PC and PS5 in my home office. During family Thanksgiving, my sister let her eight-year-old son play in my office unattended despite my explicit rule not to touch my consoles. He managed to overwrite my four-hundred-hour hundred-percent completion save file on Elden Ring and spilled soda on my mechanical keyboard. When I confronted my sister, she told me: 'It's just a game, don't be childish.' The next day, I installed a biometric fingerprint lock on my office door and a steel padlock on my power supply. Now she's calling me petty because her kids can't play games when they visit. Am I the jerk?",
            "tags": ["#shorts", "#reddit", "#aita", "#gaming", "#entitledparents"]
        },
        {
            "id": "short_50",
            "subreddit": "r/tifu",
            "author": "u/ReviewMemeChaos",
            "time_str": "19 hr. ago",
            "upvotes": "55.1k",
            "comments": "4.1k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "TIFU by wearing wireless earbuds during a performance review and accidentally unpausing a chaotic meme stream",
            "body": "I have discreet flesh-colored wireless earbuds that I often leave in to listen to ambient focus music. I walked into my annual performance review with our senior VP of operations, completely forgetting they were still paired to my phone in my pocket. Halfway through him explaining my new compensation package, my thigh bumped the screen and unpaused a chaotic high-volume TikTok sound of Gordon Ramsay screaming about raw chicken at maximum volume directly through my ear and echoing across the quiet glass conference room. The VP stopped talking mid-sentence and asked if I was hearing voices. I confessed on the spot.",
            "tags": ["#shorts", "#reddit", "#tifu", "#workplace", "#funny"]
        },
        {
            "id": "short_51",
            "subreddit": "r/maliciouscompliance",
            "author": "u/MinuteInvoicePro",
            "time_str": "10 hr. ago",
            "upvotes": "47.8k",
            "comments": "2.7k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "Client demanded I invoice them for every single email and question 'strictly by the minute.' So I did",
            "body": "I do freelance web infrastructure architecture. A demanding client accused me of padding my monthly retainer and insisted in writing: 'From now on, log every single email, phone ping, and text down to the exact minute at your three-hundred-dollar hourly rate.' I happily agreed. The client proceeded to send me thirty-two micro-emails a day asking trivial questions like 'did you see this link?' and 'call me quick.' Each email required opening the ticketing system, reading, drafting a response, and logging the five-minute minimum billing increment. At the end of the month, their itemized invoice was three times higher than the original flat retainer. They immediately asked to switch back.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#freelancelife", "#instantkarma"]
        },
        {
            "id": "short_52",
            "subreddit": "r/pettyrevenge",
            "author": "u/ApiTokenRevoker",
            "time_str": "13 hr. ago",
            "upvotes": "52.9k",
            "comments": "3.3k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "Coworker took credit for my 3-month automation script in front of the VP, so I revoked her admin API key right before the live demo",
            "body": "I spent three months building an automated Python ETL pipeline that reduced our weekly reporting process from twelve hours to four minutes. My coworker, who barely contributed a single line of documentation, scheduled an executive demo with the VP of Engineering and presented the entire project as her solo brainchild without mentioning my name once. What she didn't know was that the production script was authenticated using a personal scoped admin API token under my credentials. Two minutes before her live executive demo on Zoom, I revoked the token. When she clicked execute, the screen flashed fatal authentication errors. When the VP asked why it failed, I chimed in and explained the architecture.",
            "tags": ["#shorts", "#reddit", "#pettyrevenge", "#workplace", "#instantkarma"]
        },
        {
            "id": "short_53",
            "subreddit": "r/AmItheAsshole",
            "author": "u/SaladWaterOnly",
            "time_str": "8 hr. ago",
            "upvotes": "39.4k",
            "comments": "3.8k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "AITA for refusing to split a $1,200 dinner bill evenly when I only ordered water and a side salad?",
            "body": "A group of six college acquaintances invited me out for a casual Friday birthday dinner at a high-end steakhouse. I'm currently on a tight budget saving for grad school, so I ordered tap water and a twenty-dollar garden salad. Meanwhile, the other five people ordered ribeye steaks, three rounds of specialty cocktails, and expensive imported wine. When the twelve-hundred-dollar check arrived, the birthday guy smiled and said: 'Let's just make it easy and split it two hundred each.' I politely placed a twenty-dollar bill and a five-dollar tip on the table and refused to pay a dime more. Three people accused me of ruining the birthday vibe. Am I the jerk?",
            "tags": ["#shorts", "#reddit", "#aita", "#dinnerdrama", "#boundaries"]
        },
        {
            "id": "short_54",
            "subreddit": "r/confession",
            "author": "u/DomainRescueHero",
            "time_str": "20 hr. ago",
            "upvotes": "61.3k",
            "comments": "4.9k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "I bought the domain name of our scummy competitor when their registration lapsed and redirected all traffic to an adoptable dog shelter",
            "body": "A predatory local towing company used to illegally boot cars in our apartment complex and charge three hundred dollars cash to release them. Their predatory business practices were infamous across our entire city. One night, I noticed their main business domain registration was expiring in forty-eight hours with no auto-renew. The second it dropped, I purchased the domain for twelve dollars. Instead of trying to ransom it back to them, I set up a permanent three-oh-one redirect to our city's no-kill animal shelter adoption page. For six months, thousands of furious people looking for the tow company ended up viewing rescue puppies. The shelter saw a twenty percent spike in adoptions.",
            "tags": ["#shorts", "#reddit", "#confession", "#wholesomekarma", "#justice"]
        },
        {
            "id": "short_55",
            "subreddit": "r/maliciouscompliance",
            "author": "u/SkeletonHolidayKing",
            "time_str": "15 hr. ago",
            "upvotes": "48.2k",
            "comments": "2.5k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "HOA said all lawn ornaments must be 'standard holiday decorations.' Enter my 12-foot Halloween skeleton",
            "body": "Our HOA board sent me a fine notice for leaving my twelve-foot Home Depot skeleton on my front lawn after Halloween. Their official architectural rulebook stated: 'Seasonal decorations are permitted during recognized national holidays.' It said nothing about which holidays or what specific characters. So in November, I dressed the skeleton in a pilgrim hat and turkey feathers. In December, I wrapped him in tinsel and a giant Santa beard. In February, he held a giant Valentine heart, and in July, he sported Uncle Sam sunglasses and an American flag. The HOA board president held an emergency meeting to rewrite the bylaws, but admitted defeat.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#hoawaits", "#funny"]
        },
        {
            "id": "short_56",
            "subreddit": "r/pettyrevenge",
            "author": "u/GhostPepperFridge",
            "time_str": "6 hr. ago",
            "upvotes": "43.7k",
            "comments": "2.2k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "Roommate kept eating my labeled meal-prep containers, so I switched to ghost pepper marinara",
            "body": "My college roommate never bought groceries and constantly stole my labeled glass meal-prep containers from the fridge. I warned him five times, and every time he claimed: 'Bro, I thought it was communal food.' For my next Sunday prep, I made five containers of penne pasta with homemade tomato marinara infused with pure Carolina Reaper hot sauce. On Tuesday at 2 AM, I was jolted awake by the sound of someone choking and frantic running in the kitchen. My roommate was downing entire gallons of whole milk directly over the sink, tears streaming down his face. He never touched another container in that fridge again.",
            "tags": ["#shorts", "#reddit", "#pettyrevenge", "#roommatedrama", "#instantkarma"]
        },
        {
            "id": "short_57",
            "subreddit": "r/tifu",
            "author": "u/AirDropGymPanic",
            "time_str": "18 hr. ago",
            "upvotes": "37.5k",
            "comments": "2.8k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "TIFU by accidentally air-dropping my embarrassing gym playlist to the entire crowded subway car",
            "body": "I was riding a crowded commuter train heading to the gym. To get hyped up, I listen to a ridiculously cheesy playlist filled with Disney show tunes, early-2000s boy band anthems, and Alvin and the Chipmunks remixes. I meant to share the track name with my workout partner via text, but accidentally clicked AirDrop to 'Everyone Nearby.' Around twenty people on the train received the file transfer labeled 'ULTIMATE PUMP UP: HIGH SCHOOL MUSICAL MEGA MIX.' Three college athletes sitting across from me looked at their phones, looked up, and made direct eye contact with me. I got off three stops early.",
            "tags": ["#shorts", "#reddit", "#tifu", "#embarrassing", "#relatable"]
        },
        {
            "id": "short_58",
            "subreddit": "r/AmItheAsshole",
            "author": "u/BespokeSuitDryClean",
            "time_str": "14 hr. ago",
            "upvotes": "34.8k",
            "comments": "3.1k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "AITA for demanding my friend pay for dry-cleaning my bespoke suit after his untrained dog jumped on me at his wedding?",
            "body": "A close college friend had a rustic outdoor wedding at an active farm venue. He insisted his one-hundred-pound Bernese mountain dog act as the ring bearer off-leash. During the cocktail hour, the dog ran through a fresh mud puddle and jumped squarely onto the chest of my custom tailored wool suit, leaving deep mud and grease stains across the front. The dry cleaner informed me it would require specialized restoration costing two hundred dollars. When I sent the invoice to my friend, he got defensive and accused me of being materialistic on his special day. Am I the jerk for asking him to cover the damage his pet caused?",
            "tags": ["#shorts", "#reddit", "#aita", "#weddingdrama", "#dogtrouble"]
        },
        {
            "id": "short_59",
            "subreddit": "r/maliciouscompliance",
            "author": "u/BurntEquipmentIT",
            "time_str": "12 hr. ago",
            "upvotes": "45.6k",
            "comments": "2.4k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "Company cut IT budget and told us 'No new equipment unless something literally bursts into flames.' So be it",
            "body": "Our corporate accounting VP slashed our IT hardware refresh budget and announced at an all-hands meeting: 'We will not replace any server or workstation unless equipment literally catches fire.' We documented his policy in writing. Three weeks later, a nine-year-old power supply in a dusty legacy server room began smoking and sparked a small localized electrical flame inside its metal cage. Instead of resetting it or using a secondary backup, we triggered the automated Halon fire suppression system, pulled the fire alarm according to corporate safety protocols, and evacuated the building for four hours. The subsequent downtime and safety audit forced them to authorize a brand new two-hundred-thousand-dollar server cluster.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#itlife", "#instantkarma"]
        },
        {
            "id": "short_60",
            "subreddit": "r/pettyrevenge",
            "author": "u/CruiseControlKing",
            "time_str": "10 hr. ago",
            "upvotes": "50.4k",
            "comments": "2.9k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "Tailgater rode my bumper flashing high beams on a single-lane mountain road, so I set my cruise control to the exact legal speed limit",
            "body": "I was driving down a steep, winding mountain highway late at night where deer frequently cross. An aggressive luxury SUV pulled right behind my rear bumper, flashing his blinding LED high beams and honking because he wanted me to speed through a forty-five-mile-per-hour zone. There was a double solid yellow line for ten miles with zero safe passing zones. So I turned on my cruise control and locked it at exactly forty-four miles per hour. Whenever we reached a designated passing lane, I stayed in the right lane, but he was so enraged he floored it past me at eighty miles per hour—straight past a state trooper parked behind a rock outcrop. The trooper pulled him over instantly.",
            "tags": ["#shorts", "#reddit", "#pettyrevenge", "#roadstories", "#instantkarma"]
        }
    ],
    4: [
        {
            "id": "short_61",
            "subreddit": "r/maliciouscompliance",
            "author": "u/CodeReviewStandoff",
            "time_str": "9 hr. ago",
            "upvotes": "46.2k",
            "comments": "2.8k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "Boss ordered me to 'verbally explain every single line of code' before pushing changes. So I scheduled 8-hour daily meetings",
            "body": "Our new non-technical engineering director distrusted our remote development team and constantly accused us of using AI to generate code. During a heated sprint retrospective, he slammed his fist on the desk and yelled: 'Nobody pushes a single commit to production until you sit in a conference room with me and verbally explain every single line of code you wrote.' I politely asked if he wanted this applied to all files, including third-party dependencies. He sneered and said: 'Every single line, word for word, no exceptions.' The next morning, I sent him a recurring calendar invite from 9 AM to 5 PM labeled 'Comprehensive Line-by-Line Code Walkthrough.' On day one, I pulled up our open-source JavaScript node modules and began slowly reading thirty-four thousand lines of compiled regex syntax out loud, pausing after each variable to ask if he had questions. By 2 PM, with his brain fried and three major client deployment deadlines blown past, he sent an all-caps email canceling the requirement permanently.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplace", "#instantkarma"]
        },
        {
            "id": "short_62",
            "subreddit": "r/pettyrevenge",
            "author": "u/MatchingNeonGymRat",
            "time_str": "14 hr. ago",
            "upvotes": "53.1k",
            "comments": "3.4k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "Entitled gym influencer kept kicking people off machines to record TikToks, so I bought her exact same neon workout outfit",
            "body": "An aspiring fitness influencer at my local commercial gym treated the free weight section like her private Hollywood movie studio. She would routinely demand that paying members move away from the squat racks and dumbbells so they wouldn't ruin her lighting or background aesthetic. When the front desk staff refused to step in because her boyfriend was a personal trainer there, I noticed she posted daily live workout streams wearing the exact same bright neon turquoise spandex two-piece set. So I went online and bought the exact identical matching outfit. For two straight weeks, whenever she propped her phone on a tripod, I positioned myself directly in her camera frame five feet behind her, doing aggressively awkward jumping jacks, exaggerated yoga poses, and casually eating bananas while making direct eye contact with her lens. Her live chat quickly ignored her workout and started cheering for the unhinged neon background guy. Embittered by the humiliation, she canceled her membership and moved to a boutique gym across town.",
            "tags": ["#shorts", "#reddit", "#pettyrevenge", "#influencer", "#instantkarma"]
        },
        {
            "id": "short_63",
            "subreddit": "r/AmItheAsshole",
            "author": "u/HeirloomDiamondKeeper",
            "time_str": "7 hr. ago",
            "upvotes": "39.4k",
            "comments": "4.1k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "AITA for telling my brother's spoiled girlfriend she couldn't borrow my late mother's diamond necklace for her birthday photoshoot?",
            "body": "When my mother passed away three years ago after a long battle with illness, she left me her vintage platinum diamond necklace that has been passed down through our family for four generations. It is the single most valuable and sentimental item I own, and I keep it locked in a secure bank safe deposit box. My brother recently started dating a twenty-two-year-old aspiring lifestyle influencer who loves flaunting luxury brands on social media. Last week, she sent me a casual text demanding to 'borrow' the heirloom necklace for her birthday VIP photoshoot at an upscale rooftop lounge. When I politely declined and explained that the necklace is irreplaceable and never leaves the bank, she threw a massive tantrum, calling me selfish, bitter, and jealous of her youthful appearance. My brother then called me screaming that I was embarrassing him and ruining their relationship over a piece of jewelry. I told him that if his girlfriend wanted to look rich for strangers online, he could buy her diamonds himself. Am I the jerk?",
            "tags": ["#shorts", "#reddit", "#aita", "#familydrama", "#entitledpeople"]
        },
        {
            "id": "short_64",
            "subreddit": "r/tifu",
            "author": "u/GreenMorphDisaster",
            "time_str": "11 hr. ago",
            "upvotes": "61.8k",
            "comments": "4.9k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "TIFU by wearing a realistic green morph suit during a Zoom meeting with the CEO without realizing my virtual background was off",
            "body": "I work completely remotely as a senior graphic designer for an international marketing firm. In preparation for an upcoming Halloween party, I ordered a full-body green chroma-key morph suit online. To test whether Zoom's virtual background engine could remove the suit and leave me looking like a floating, disembodied talking head, I put on the skin-tight neon green suit and clicked what I thought was an empty recurring personal test room. In reality, I accidentally clicked the high-priority calendar link for our mandatory quarterly company-wide town hall, which featured our global CEO, the board of directors, and over eight hundred employees. To make matters worse, Zoom's virtual background was toggled completely off. When my webcam automatically activated, eight hundred corporate professionals watched a horrifying, faceless, bright green humanoid alien aggressively dancing the Macarena in a dimly lit apartment bedroom for forty straight seconds before I finally noticed the participant counter in the corner. HR called me fifteen minutes later.",
            "tags": ["#shorts", "#reddit", "#tifu", "#cringe", "#workfromhome"]
        },
        {
            "id": "short_65",
            "subreddit": "r/maliciouscompliance",
            "author": "u/VinylVanRevenge",
            "time_str": "16 hr. ago",
            "upvotes": "48.7k",
            "comments": "2.9k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "HOA fined me two hundred dollars for parking my commercial work van in my own driveway, so I legally wrapped it in photos of the HOA president's house",
            "body": "I run an independent residential plumbing company. Our tyrannical HOA board president, who lives directly across the street, began fining me two hundred dollars every single week because my clean work van had our company phone number and logo painted on the doors. He quoted the community bylaws, which stated: 'No commercial signage or advertising lettering may be visible on vehicles parked in driveways, though passenger vehicles featuring custom decorative artistic wraps are fully permitted.' I tried reasoning with him, but he told me rules are rules. So I hired a commercial vinyl wrap shop. I paid twelve hundred dollars to wrap my entire van from bumper to bumper in ultra-high-resolution, life-sized photographs of the HOA president's messy backyard, featuring his unraked weeds, broken lawnmower, and tacky pink plastic flamingos. Because the wrap contained zero business text, phone numbers, or logos, it was legally classified as fine art under local ordinance. The HOA legal counsel forced him to void every single fine and issue a formal written apology.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#hoawa", "#instantkarma"]
        },
        {
            "id": "short_66",
            "subreddit": "r/pettyrevenge",
            "author": "u/BreakroomBaitBox",
            "time_str": "5 hr. ago",
            "upvotes": "42.5k",
            "comments": "2.3k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "Coworker stole my labeled lunch from the breakroom fridge every Thursday, so I replaced the grilled chicken with ghost pepper dog biscuits",
            "body": "Someone on the third floor of our corporate office was routinely stealing my glass meal prep containers out of the shared kitchen refrigerator. It happened six consecutive Thursdays in a row, and the thief always had the audacity to leave my empty glass dish unwashed in the sink with grease smears. When I complained to human resources, they dismissed it and told me they don't have the resources to review security cameras over a simple chicken salad. So last Wednesday evening, I bought organic beef-and-liver flavored hard dog biscuits, soaked them in savory chicken broth with pure Carolina Reaper hot pepper extract, pan-seared them to resemble grilled chicken nuggets, and labeled the container clearly in permanent marker: 'Marcus - Extremely Spicy Chicken.' At exactly 12:15 PM the next day, a senior account executive burst out of the breakroom screaming, chugging entire cartons of half-and-half creamer, and gagging over the communal water fountain. He tried to file an HR complaint claiming I poisoned him, but HR reminded him that stealing labeled personal property from coworkers was an immediate terminable violation.",
            "tags": ["#shorts", "#reddit", "#pettyrevenge", "#workplacejustice", "#instantkarma"]
        },
        {
            "id": "short_67",
            "subreddit": "r/AmItheAsshole",
            "author": "u/NaturalRedHairDrama",
            "time_str": "13 hr. ago",
            "upvotes": "55.0k",
            "comments": "3.8k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "AITA for canceling my sister's all-expenses-paid wedding invitation after she demanded my wife dye her natural red hair black?",
            "body": "My younger sister is getting married this November at an upscale resort. Because our parents are retired and living on a strict pension, I generously offered to contribute twenty-five thousand dollars of my own savings to pay for her venue deposit and catering balance. Two weeks ago, she sent my wife an essay over text saying that because my wife has vibrant natural auburn red hair, she would 'draw attention away from the bride and ruin the cohesive neutral aesthetic of the wedding photos.' She demanded that my wife dye her hair dark brown or jet black before the ceremony. My wife was in tears when she showed me the message. I immediately called my sister and told her that asking someone to chemically alter their natural body for wedding photos was completely unacceptable. When she doubled down and called my wife selfish, I called the resort coordinator, canceled the payment authorization, and redirected the money into our family mortgage. Now my extended family is calling me heartless for ruining her big day. Am I the jerk?",
            "tags": ["#shorts", "#reddit", "#aita", "#weddingdrama", "#entitledsister"]
        },
        {
            "id": "short_68",
            "subreddit": "r/tifu",
            "author": "u/CustomsSpicePanic",
            "time_str": "8 hr. ago",
            "upvotes": "47.3k",
            "comments": "3.1k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "TIFU by using text-to-speech during an airport customs interrogation while trying to explain my grandmother's homemade spice blend",
            "body": "I was returning home from an international family reunion carrying three vacuum-sealed mason jars of my grandmother's secret homemade barbecue dry rub. At airport customs, a drug-detection beagle sat firmly next to my duffel bag, and two armed federal officers escorted me into a private secondary interrogation room for questioning. Because I had severe laryngitis from a viral throat infection and could barely whisper, I opened a text-to-speech accessibility app on my smartphone to type out my explanation. I carefully meant to type: 'It is a homemade organic barbecue rub made with smoky paprika, garlic, and brown sugar.' However, my phone's aggressive predictive autocorrect glitched and altered the sentence to read: 'It is a potent synthetic explosive rub made with high explosive paprika.' Before I could review the screen, the robotic accessibility voice announced the message out loud through my phone speaker at maximum volume. Three federal agents immediately tackled me face-first onto the linoleum floor and called bomb disposal units.",
            "tags": ["#shorts", "#reddit", "#tifu", "#airportstories", "#embarrassing"]
        },
        {
            "id": "short_69",
            "subreddit": "r/maliciouscompliance",
            "author": "u/DiagnosticItemizer",
            "time_str": "15 hr. ago",
            "upvotes": "41.9k",
            "comments": "2.2k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "Customer demanded a complete breakdown of our twenty-dollar diagnostic fee down to the exact second. I gave him a 42-page technical itemization",
            "body": "I own an independent computer and electronics repair shop. A notoriously difficult customer brought in an expensive gaming laptop that was constantly overheating and shutting down. Our standard intake fee is twenty dollars to bench-test the machine and diagnose the hardware fault. When my technician discovered the issue was merely dried-out thermal paste and dusty fans, the customer threw a tantrum, refusing to pay the twenty dollars and screaming at the counter: 'I want an itemized breakdown of every single second of work you performed, or I am reporting you to the state consumer board!' So I complied. I pulled our digital oscilloscope data, motherboard multimeter readings, thermal camera captures, and security camera timestamps. I spent four hours drafting a forty-two-page engineering document detailing every twelve seconds of diagnostic triage, billing out our master technician diagnostic rate of one hundred and fifty dollars an hour as authorized under his signed intake contract. His twenty-dollar bill was legally converted into six hundred and twenty dollars.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#karen", "#instantjustice"]
        },
        {
            "id": "short_70",
            "subreddit": "r/pettyrevenge",
            "author": "u/CryptoFurnaceTenant",
            "time_str": "19 hr. ago",
            "upvotes": "58.4k",
            "comments": "3.6k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "Landlord refused to fix my broken air conditioning during a heatwave, so I legally ran twenty crypto miners with electricity included in rent",
            "body": "My lease agreement explicitly states that all household utilities, including electricity and water, are bundled into the flat monthly rent with zero usage cap. In mid-July, our central air conditioner completely died during an intense ninety-eight-degree heatwave. My slumlord ignored five urgent maintenance tickets and sneered over text: 'It's the middle of summer, buy a box fan and deal with it.' Since my apartment was already an uninhabitable ninety-five degrees inside, I borrowed twenty commercial cryptocurrency mining rigs from a friend's tech warehouse and stacked them inside my living room. They ran continuously at full capacity for thirty days, drawing over fourteen thousand kilowatt-hours of power from the building's electrical grid. When the landlord opened his monthly commercial utility bill and saw a charge for five thousand two hundred dollars, he personally showed up at my front door with a licensed HVAC crew within twenty minutes to install a brand-new five-ton central cooling system.",
            "tags": ["#shorts", "#reddit", "#pettyrevenge", "#landlordwars", "#instantkarma"]
        },
        {
            "id": "short_71",
            "subreddit": "r/AmItheAsshole",
            "author": "u/FirstClassSeatHolder",
            "time_str": "6 hr. ago",
            "upvotes": "51.6k",
            "comments": "4.5k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "AITA for refusing to give up my first-class window seat to an influencer who claimed she needed the lighting for content?",
            "body": "I saved up airline frequent flyer miles for over two years to book a luxury first-class window suite on a fourteen-hour flight from Los Angeles to Tokyo. As soon as I settled into my seat with my book, a woman seated across the aisle carrying a ring light and an expensive camera rig tapped my shoulder. She told me: 'Hey, I'm a full-time beauty and travel influencer with two million followers, and I really need that window seat so the morning natural sunlight hits my skincare routine video, so you can just take my middle seat.' I politely smiled and said: 'No thank you, I planned this trip for two years and selected this specific window seat.' She immediately rolled her eyes, complained loudly to the cabin crew, and began recording me with her smartphone while whispering that people today have zero chivalry. The flight attendant stepped in, ordered her to turn off the recording device, and told her to stay in her assigned seat for the duration of the flight. Am I the jerk?",
            "tags": ["#shorts", "#reddit", "#aita", "#travelstories", "#entitledpeople"]
        },
        {
            "id": "short_72",
            "subreddit": "r/maliciouscompliance",
            "author": "u/BathroomLogTeacher",
            "time_str": "12 hr. ago",
            "upvotes": "44.8k",
            "comments": "2.7k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "School district mandated teachers log every single minute of student bathroom breaks. So I logged 120 pages of gastrointestinal paperwork",
            "body": "Our newly appointed assistant principal decided the most effective way to raise standardized test scores was to crack down on hallway traffic. He instituted a strict administrative policy requiring all faculty to produce physical, triplicate paper logs detailing the exact second every student left and returned from the restroom, along with the student's stated biological rationale for leaving class. I teach advanced high school biology to over one hundred and eighty students each day. Every time a student requested a hall pass, I immediately halted my classroom instruction, walked over to the podium, and conducted a deadpan three-minute clinical interview regarding their gastrointestinal status while filling out all three color-coded forms in excruciating medical detail. By Friday afternoon, I marched into the administrative office and dumped eight hundred pages of graphic biological paperwork onto the assistant principal's desk. Overwhelmed by the documentation, the district superintendent revoked the policy by Monday morning.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#teachersoftiktok", "#schoolstories"]
        },
        {
            "id": "short_73",
            "subreddit": "r/pettyrevenge",
            "author": "u/OverheadAirJetPro",
            "time_str": "10 hr. ago",
            "upvotes": "49.1k",
            "comments": "3.3k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "Rude passenger kept slamming his knee into my seatback to stop me from reclining, so I turned on the overhead air vent at maximum freezing blast",
            "body": "On a crowded six-hour cross-country overnight flight, I gently pressed the recline button to angle my seat back two inches. The man seated behind me immediately began slamming his knees into the back of my seat and violently rattling his tray table, angrily snarling: 'Nobody reclines their seat on my flight!' When the flight attendant came down the aisle, she verified that my seat was within the legal recline angle and firmly instructed him to keep his hands and knees to himself. The second the cabin lights dimmed for sleep, he resumed repeatedly jabbing his knees directly into my lower spine. Rather than engaging in a shouting match, I quietly unbuckled my belt, stood up, and reached up to the overhead console. I rotated his personal high-velocity air nozzle directly toward his forehead and dialed it to maximum freezing blast. He was wearing lightweight gym shorts and a tank top with no blanket. Within twenty minutes, he was shivering uncontrollably and remained silent for the rest of the flight.",
            "tags": ["#shorts", "#reddit", "#pettyrevenge", "#airlinestories", "#instantkarma"]
        },
        {
            "id": "short_74",
            "subreddit": "r/tifu",
            "author": "u/TherapyJournalUpload",
            "time_str": "17 hr. ago",
            "upvotes": "38.6k",
            "comments": "2.9k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "TIFU by accidentally uploading my unfiltered therapy journal instead of my quarterly self-evaluation to the HR portal",
            "body": "Our corporate office requires all salaried employees to submit quarterly self-evaluations rating our leadership goals and teamwork initiatives. As part of my weekly therapy sessions, my counselor recommended that I keep a completely unfiltered Word document called 'Frustrations_2026' on my personal computer to vent toxic workplace stress without filtering my thoughts. The document was saved on my desktop right next to my official 'Quarterly_Self_Review_2026' file. In a frantic rush ten minutes before the mandatory 5 PM deadline, I grabbed the wrong file and dragged it directly into the corporate human resources portal. The uploaded document contained four single-spaced pages detailing how our regional vice president resembles a startled bowling pin, how our daily agile standup meetings feel like psychological torture, and how our corporate slogan is a soulless marketing lie. The head of human resources sent me a meeting invitation for 8 AM the following morning.",
            "tags": ["#shorts", "#reddit", "#tifu", "#workfail", "#cringe"]
        },
        {
            "id": "short_75",
            "subreddit": "r/AmItheAsshole",
            "author": "u/GraduationGownStain",
            "time_str": "8 hr. ago",
            "upvotes": "43.2k",
            "comments": "3.5k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "AITA for refusing to invite my stepbrother to my graduation dinner after he intentionally spilled red wine on my cap and gown?",
            "body": "I am the first person in my entire family history to graduate from university with a master's degree in aerospace engineering. My stepbrother, who was expelled from two private colleges, has always harbored deep resentment and constantly makes sarcastic remarks whenever my academic achievements are discussed. At our pre-ceremony celebratory family brunch, while I was wearing my custom graduation gown and gold honor cords, he walked past my chair, pretended to trip over flat hardwood flooring, and poured an entire full goblet of red Cabernet wine directly down the front of my white gown. He smirked as he gave a half-hearted apology. I was devastated, but I immediately informed my parents that he was permanently uninvited from my private graduation dinner that evening. My stepmother threw a massive fit, boycotting the graduation ceremony and claiming that I was fracturing the family over laundry. Am I the jerk for standing my ground?",
            "tags": ["#shorts", "#reddit", "#aita", "#familydrama", "#collegegraduation"]
        },
        {
            "id": "short_76",
            "subreddit": "r/maliciouscompliance",
            "author": "u/WeekendCoverageOverkill",
            "time_str": "15 hr. ago",
            "upvotes": "52.8k",
            "comments": "2.8k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "Manager told me 'If you want weekend shifts covered, you must find a replacement yourself.' So I hired a licensed staffing agency on the company card",
            "body": "I work as a senior clinical laboratory technician managing automated blood testing equipment. My brother was getting married on a Saturday out of state, and I formally requested the weekend off four months in advance. The day before my departure, my toxic supervisor arbitrarily canceled my approved time off and texted me: 'Corporate policy states that if you want a shift covered, you are personally responsible for securing qualified replacement personnel, no exceptions.' I reviewed the corporate policy handbook. Section twelve explicitly stated that full-time technicians may contract with certified third-party staffing agencies if critical lab coverage is endangered, with all emergency agency fees billed directly to the department operational budget. So I called an emergency medical staffing service. They dispatched two certified laboratory contractors at emergency weekend overtime rates of two hundred and forty dollars an hour. My supervisor was forced to explain a five-thousand-dollar weekend staffing bill to the executive board.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#workplacejustice", "#instantkarma"]
        },
        {
            "id": "short_77",
            "subreddit": "r/pettyrevenge",
            "author": "u/MotionSprinklerDefense",
            "time_str": "6 hr. ago",
            "upvotes": "46.7k",
            "comments": "2.4k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "Neighbor kept letting his aggressive unleashed dog poop on my manicured flower bed, so I installed high-pressure motion-activated animal sprinklers",
            "body": "My wealthy next-door neighbor refused to leash his massive one-hundred-pound dog, routinely allowing the animal to wander across my property, trample my imported prize rose bushes, and leave large messes directly in my front flower beds. When I showed him clear security camera footage and politely requested that he clean up after his pet, he laughed in my face and told me: 'It's natural organic fertilizer, stop being so sensitive.' I decided to handle the situation mechanically. I purchased three commercial-grade motion-activated agricultural sprinklers designed to deter bears and coyotes from farmland, hooked them up to our high-pressure municipal water line, and calibrated the infrared motion sensors to trigger at knee height. The very next morning at 6 AM, the neighbor walked onto my lawn to let his dog do its business. The sprinkler system locked on and blasted him squarely in the chest with fifty gallons of ice-cold pressurized water. He now crosses the street whenever he walks his dog.",
            "tags": ["#shorts", "#reddit", "#pettyrevenge", "#neighborwars", "#instantkarma"]
        },
        {
            "id": "short_78",
            "subreddit": "r/tifu",
            "author": "u/SmartSpeakerMidnightRaid",
            "time_str": "21 hr. ago",
            "upvotes": "39.8k",
            "comments": "2.6k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "TIFU by connecting my phone to the smart speaker in my parents' living room while browsing military air horn sound effects at 2 AM",
            "body": "I was visiting my parents' house for the weekend and was struggling with severe insomnia. While lying in bed in the upstairs guest room at 2 AM, I was reading an interesting Reddit thread analyzing the sound design of naval emergency evacuation alarms and decided to look up an audio demonstration on YouTube. What I completely forgot was that my smartphone's Bluetooth had automatically connected to my father's newly installed, high-end audiophile soundbar in the main living room downstairs. When I tapped play with my media volume at one hundred percent, a deafening one-hundred-and-thirty-decibel nuclear submarine general quarters battle station horn detonated through the entire house. My father charged down the hallway in his underwear brandishing an aluminum baseball bat, my mother triggered our home security panic alarm, and two police cruisers arrived at the house within eight minutes. Explaining the naval alarm to the officers was the most humiliating experience of my life.",
            "tags": ["#shorts", "#reddit", "#tifu", "#relatable", "#embarrassing"]
        },
        {
            "id": "short_79",
            "subreddit": "r/AmItheAsshole",
            "author": "u/CousinRehearsalBill",
            "time_str": "11 hr. ago",
            "upvotes": "48.3k",
            "comments": "3.7k",
            "voice": "en-US-BrianNeural",
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": "AITA for walking out of my cousin's destination wedding after she handed all the guests a mandatory bill for the rehearsal dinner?",
            "body": "My cousin invited forty extended family members to a luxury destination wedding in Costa Rica. Every single guest paid upwards of eighteen hundred dollars each for international flights, resort villas, and formal wardrobe. On Friday evening, she invited everyone to an upscale beachfront steakhouse for what the printed formal invitations explicitly labeled as the 'Family Welcome & Rehearsal Dinner.' At the conclusion of the four-course meal, the waitstaff distributed leather bill folders to every single chair, and my cousin took the microphone to announce: 'Because weddings are extremely costly, we have arranged for everyone's personal credit card to be charged one hundred and ninety dollars for tonight's dinner.' Stunned, I placed fifty dollars in cash on the table to cover my own two drinks, stood up, and walked out of the restaurant. My cousin spent the next morning sending furious messages claiming that I humiliated her in front of her new in-laws. Am I the jerk?",
            "tags": ["#shorts", "#reddit", "#aita", "#weddingdrama", "#cheapskate"]
        },
        {
            "id": "short_80",
            "subreddit": "r/maliciouscompliance",
            "author": "u/ReturnToOfficeGhost",
            "time_str": "9 hr. ago",
            "upvotes": "56.4k",
            "comments": "3.2k",
            "voice": "en-US-ChristopherNeural",
            "voice_id": "VR6AewLTigWG4xSOukaG",
            "title": "Corporate told our remote division to return to office for 'enhanced face-to-face collaboration'. None of our team members work in the same state",
            "body": "Our executive corporate leadership rolled out a rigid four-day return to office policy, insisting that genuine innovation and company culture only flourish when employees collaborate face-to-face. Our specialized cloud infrastructure team of fourteen engineers is distributed across nine different states, and not a single one of us resides in the same city. Despite our protests, HR mandated that we badge into regional sales satellite offices to meet attendance quotas. For four months, I commuted an hour each way to sit entirely alone in a windowless concrete basement meeting room in Denver, wearing noise-canceling headphones, talking on Microsoft Teams to my coworkers who were sitting completely alone in empty sales branches in Phoenix, Dallas, and Chicago. We meticulously expensed twelve thousand dollars in monthly commuter parking, mileage reimbursement, and catered lunches until corporate finance conducted an audit and quietly granted our entire division a permanent remote work exemption.",
            "tags": ["#shorts", "#reddit", "#maliciouscompliance", "#returntooffice", "#corporatehumor"]
        }
    ]
}

def generate_slots(start_date_str: str, batch_num: int):
    start_dt = datetime.datetime.strptime(start_date_str, "%Y-%m-%d").date()
    daily_times = [
        # Day 0: Sun (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Day 1: Mon (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Day 2: Tue (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Day 3: Wed (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Day 4: Thu (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Day 5: Fri (3 posts)
        [("9:00 AM", "09", "00"), ("2:00 PM", "14", "00"), ("7:30 PM", "19", "30")],
        # Day 6: Sat (2 posts)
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

def build_batch_file(batch_num: int = 3, start_date_str: str = "2026-10-11"):
    if batch_num not in BATCH_STORIES:
        if batch_num == 9:
            from generate_batch9_stories import b9_raw as b_raw
            BATCH_STORIES[9] = b_raw
        elif batch_num == 10:
            from generate_batch10_stories import b10_raw as b_raw
            BATCH_STORIES[10] = b_raw
        else:
            raise ValueError(f"Batch {batch_num} stories not defined.")
    
    stories = BATCH_STORIES[batch_num]
    slots = generate_slots(start_date_str, batch_num)
    
    for i, story in enumerate(stories):
        slot = slots[i]
        story["scheduled_slot"] = f"Day {slot['day_index']} - {slot['yt_time']}"
        story["schedule"] = slot
        story["related_vol"] = slot["related_vol"]
        
    out_file = Path(__file__).parent / f"batch_stories_batch{batch_num}_20.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(stories, f, indent=2)
        
    print(f"✅ Generated {len(stories)} stories with full dynamic schedule in: {out_file}")
    return out_file

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch", type=int, default=3)
    parser.add_argument("--start-date", default="2026-10-11")
    args = parser.parse_args()
    build_batch_file(args.batch, args.start_date)
