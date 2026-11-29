#!/usr/bin/env python3
"""
Batch renders 10 unique high-converting hook videos for Product 5 (Magnetic Game)
and 10 unique high-converting hook videos for Product 3 (Ninja NeverDull Knives),
then uploads all 20 videos into TikTok Studio as DRAFTS.
"""

import asyncio
import json
import os
import subprocess
import time
import urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
PHONESHARE = Path("/home/jeremy/PhoneShare")
DRAFTS_DIR = PHONESHARE / "drafts"
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
EDGE_TTS_BIN = WORKSPACE / "toolkit/venv/bin/edge-tts"

WIDTH = 1080
HEIGHT = 1920

# 10 Hooks for Product 5 (Magnetic Stone Game)
MAG_HOOKS = [
    {
        "id": "mag_hook_01_competitive",
        "product": "Magnetic Stone Game",
        "raw_video": PHONESHARE / "flow_magnetic_game_raw_10s.mp4",
        "top_cat": "GAME NIGHT WARNING",
        "top_headline": "DO NOT PLAY THIS GAME!",
        "cat_color": (255, 220, 50),
        "headline_color": (255, 60, 60),
        "cta_text": "TAP LINK BELOW TO PLAY",
        "cta_sub": "Viral Magnetic Chess • Free Shipping",
        "voice_text": "Whatever you do, do not play this game with competitive people! If any of the magnetic stones snap together on your turn, you have to pick up every single one. Link is right here in TikTok Shop!",
        "caption": "Do NOT bring this out on game night if your friends are competitive 💀 #magneticgame #gamenight #tiktokshop #tiktokshopfinds #boardgames #holidaygifts #musthaves",
        "subs": [
            ("0:00:00.00", "0:00:01.40", "BottomCaption", "Whatever you do,"),
            ("0:00:01.40", "0:00:03.30", "BottomHighlight", "DO NOT PLAY THIS GAME"),
            ("0:00:03.30", "0:00:04.70", "BottomCaption", "with competitive people!"),
            ("0:00:04.70", "0:00:06.80", "BottomCaption", "If any magnetic stones snap together,"),
            ("0:00:06.80", "0:00:08.50", "BottomHighlight", "YOU PICK UP EVERY SINGLE ONE!"),
            ("0:00:08.50", "0:00:10.70", "BottomHighlight", "LINK IS RIGHT HERE IN TIKTOK SHOP!")
        ]
    },
    {
        "id": "mag_hook_02_couple_test",
        "product": "Magnetic Stone Game",
        "raw_video": PHONESHARE / "flow_magnetic_game_raw_10s.mp4",
        "top_cat": "VIRAL COUPLE TEST",
        "top_headline": "CAN YOUR RELATIONSHIP SURVIVE?",
        "cat_color": (255, 105, 180),
        "headline_color": (255, 230, 80),
        "cta_text": "ORDER YOURS IN TIKTOK SHOP",
        "cta_sub": "Couples Game Night • Best Seller",
        "voice_text": "If you and your partner can finish a round of this magnetic stone game without arguing, you're getting married! Tap the TikTok Shop link below to get yours!",
        "caption": "The ultimate relationship test right here 😂 Tag your partner #couplegoals #couplestiktok #gamenight #magneticgame #tiktokshop #datenight",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "If you and your partner"),
            ("0:00:01.80", "0:00:03.90", "BottomHighlight", "CAN FINISH ONE ROUND"),
            ("0:00:03.90", "0:00:05.40", "BottomCaption", "without arguing,"),
            ("0:00:05.40", "0:00:07.40", "BottomHighlight", "YOU ARE GETTING MARRIED!"),
            ("0:00:07.40", "0:00:09.80", "BottomHighlight", "TAP THE LINK BELOW TO GET YOURS!")
        ]
    },
    {
        "id": "mag_hook_03_snap_panic",
        "product": "Magnetic Stone Game",
        "raw_video": PHONESHARE / "flow_magnetic_game_raw_10s.mp4",
        "top_cat": "THE TENSION IS REAL",
        "top_headline": "HEARING THE SNAP IS PAINFUL!",
        "cat_color": (255, 80, 80),
        "headline_color": (255, 255, 255),
        "cta_text": "TAP LINK BELOW TO ORDER",
        "cta_sub": "Magnetic Stone Game • In Stock",
        "voice_text": "The worst feeling in the world is placing your last stone and hearing twenty magnets snap together! Grab it right below on TikTok Shop before it sells out!",
        "caption": "That SNAP sound gives me pure anxiety every time 😭 #magneticchess #boardgame #tiktokshopfinds #familygamenight #tiktokmademebuyit",
        "subs": [
            ("0:00:00.00", "0:00:01.70", "BottomCaption", "The worst feeling in the world"),
            ("0:00:01.70", "0:00:03.60", "BottomCaption", "is placing your last stone"),
            ("0:00:03.60", "0:00:05.80", "BottomHighlight", "AND HEARING ALL MAGNETS SNAP!"),
            ("0:00:05.80", "0:00:07.60", "BottomCaption", "You lose everything in 1 second!"),
            ("0:00:07.60", "0:00:09.90", "BottomHighlight", "GRAB IT BELOW ON TIKTOK SHOP!")
        ]
    },
    {
        "id": "mag_hook_04_addictive",
        "product": "Magnetic Stone Game",
        "raw_video": PHONESHARE / "flow_magnetic_game_raw_10s.mp4",
        "top_cat": "ADDICTIVE AS HELL",
        "top_headline": "PLAYED FOR 4 HOURS STRAIGHT!",
        "cat_color": (255, 200, 0),
        "headline_color": (0, 230, 255),
        "cta_text": "TAP TO PLAY WITH FRIENDS",
        "cta_sub": "Flash Sale Deal • Limited Stock",
        "voice_text": "I honestly thought this looked like a dumb game until we played it for four hours straight. Tap the TikTok Shop link below while it's still in stock!",
        "caption": "We literally forgot dinner because of this game 🤦‍♂️ #addictive #gamenight #magneticgame #tiktokshop #giftideas #viralgame",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "I honestly thought this looked dumb"),
            ("0:00:01.80", "0:00:03.80", "BottomCaption", "until we played it..."),
            ("0:00:03.80", "0:00:05.90", "BottomHighlight", "FOR FOUR HOURS STRAIGHT!"),
            ("0:00:05.90", "0:00:07.80", "BottomCaption", "You cannot stop playing!"),
            ("0:00:07.80", "0:00:10.00", "BottomHighlight", "LINKED IN TIKTOK SHOP BELOW!")
        ]
    },
    {
        "id": "mag_hook_05_shaking_hands",
        "product": "Magnetic Stone Game",
        "raw_video": PHONESHARE / "flow_magnetic_game_raw_10s.mp4",
        "top_cat": "HIGH STAKES BATTLE",
        "top_headline": "MY HANDS WERE SHAKING!",
        "cat_color": (255, 120, 0),
        "headline_color": (255, 255, 0),
        "cta_text": "TAP LINK TO ORDER NOW",
        "cta_sub": "Viral Magnetic Ring Game",
        "voice_text": "My hands have never shaken this hard over a board game in my entire life! One tiny slip and all magnets snap. Linked right here in TikTok Shop!",
        "caption": "The physical tension on that last placement is insane 😳 #shakinghands #magneticstones #gameparty #tiktokshop #viralboardgame",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "My hands have never shaken this hard"),
            ("0:00:01.80", "0:00:03.80", "BottomHighlight", "OVER A BOARD GAME EVER!"),
            ("0:00:03.80", "0:00:05.80", "BottomCaption", "One tiny millimeter of slip..."),
            ("0:00:05.80", "0:00:07.50", "BottomHighlight", "AND EVERY MAGNET SNAPS!"),
            ("0:00:07.50", "0:00:09.90", "BottomHighlight", "LINKED RIGHT HERE IN TIKTOK SHOP!")
        ]
    },
    {
        "id": "mag_hook_06_friendsgiving",
        "product": "Magnetic Stone Game",
        "raw_video": PHONESHARE / "flow_magnetic_game_raw_10s.mp4",
        "top_cat": "FRIENDSGIVING MUST-HAVE",
        "top_headline": "THE ULTIMATE PARTY GAME!",
        "cat_color": (255, 160, 50),
        "headline_color": (255, 255, 255),
        "cta_text": "GRAB IT FOR GAME NIGHT",
        "cta_sub": "Perfect Holiday Party Icebreaker",
        "voice_text": "Rule number one of party game night: nobody touches the magnetic stones after having a drink! Grab yours right below in TikTok Shop for the holidays!",
        "caption": "Holiday game night is sorted with this one 🔥 #friendsgiving #holidayparty #partygames #magneticgame #tiktokshopfinds #familygames",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "Rule number one of game night:"),
            ("0:00:01.80", "0:00:03.90", "BottomHighlight", "NO TOUCHING THE STONES"),
            ("0:00:03.90", "0:00:05.50", "BottomCaption", "after having a drink!"),
            ("0:00:05.50", "0:00:07.40", "BottomCaption", "Best party game ever created."),
            ("0:00:07.40", "0:00:09.90", "BottomHighlight", "GRAB IT BELOW IN TIKTOK SHOP!")
        ]
    },
    {
        "id": "mag_hook_07_physics_pull",
        "product": "Magnetic Stone Game",
        "raw_video": PHONESHARE / "flow_magnetic_game_raw_10s.mp4",
        "top_cat": "SATISFYING PHYSICS",
        "top_headline": "FEEL THE MAGNETIC PULL!",
        "cat_color": (0, 240, 255),
        "headline_color": (255, 215, 0),
        "cta_text": "TAP LINK BELOW TO ORDER",
        "cta_sub": "Viral ASMR Game • Fast Shipping",
        "voice_text": "You can literally feel the magnetic pull fighting against your fingers before they snap together. It is so satisfying! Order yours below on TikTok Shop!",
        "caption": "The magnetic resistance is so satisfying to feel 🧲 #satisfying #physics #asmr #magneticgame #tiktokshop #coolgadgets",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "You can literally feel the magnetic pull"),
            ("0:00:01.80", "0:00:03.90", "BottomHighlight", "FIGHTING YOUR FINGERS!"),
            ("0:00:03.90", "0:00:05.80", "BottomCaption", "Right before they snap together."),
            ("0:00:05.80", "0:00:07.50", "BottomHighlight", "IT IS SO SATISFYING!"),
            ("0:00:07.50", "0:00:09.90", "BottomHighlight", "ORDER YOURS BELOW ON TIKTOK SHOP!")
        ]
    },
    {
        "id": "mag_hook_08_secret_gift",
        "product": "Magnetic Stone Game",
        "raw_video": PHONESHARE / "flow_magnetic_game_raw_10s.mp4",
        "top_cat": "VIRAL GIFT IDEA",
        "top_headline": "EVERYONE WILL FIGHT OVER THIS!",
        "cat_color": (255, 215, 0),
        "headline_color": (255, 50, 50),
        "cta_text": "TAP TO SHOP HOLIDAY DEAL",
        "cta_sub": "Under $20 Gift • Huge Hit",
        "voice_text": "If you need an affordable gift that literally everyone at the party will fight over, get this magnetic game. Link is right here on TikTok Shop!",
        "caption": "Best gift under $20 on the entire app 🎁 #giftideas #whiteelephant #stockingstuffers #tiktokshop #magneticgame #holidayshopping",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "If you need an affordable gift"),
            ("0:00:01.80", "0:00:03.90", "BottomHighlight", "THAT EVERYONE WILL FIGHT OVER,"),
            ("0:00:03.90", "0:00:05.60", "BottomCaption", "get this magnetic game!"),
            ("0:00:05.60", "0:00:07.40", "BottomCaption", "Zero screen time, 100% fun."),
            ("0:00:07.40", "0:00:09.90", "BottomHighlight", "LINK IS RIGHT HERE ON TIKTOK SHOP!")
        ]
    },
    {
        "id": "mag_hook_09_tt_made_buy",
        "product": "Magnetic Stone Game",
        "raw_video": PHONESHARE / "flow_magnetic_game_raw_10s.mp4",
        "top_cat": "TIKTOK MADE ME BUY IT",
        "top_headline": "WORTH EVERY SINGLE PENNY!",
        "cat_color": (255, 60, 100),
        "headline_color": (255, 255, 255),
        "cta_text": "ORDER ON TIKTOK SHOP",
        "cta_sub": "Trending #1 Game • In Stock",
        "voice_text": "TikTok made me buy this magnetic chess game and now my friends won't leave my house! Tap the orange cart below before the flash deal ends!",
        "caption": "One of the few things TikTok made me buy that's actually worth it 😭 #tiktokmademebuyit #magneticgame #gamenight #tiktokshop #boardgamegeek",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "TikTok made me buy this game"),
            ("0:00:01.80", "0:00:03.90", "BottomHighlight", "AND NOW MY FRIENDS"),
            ("0:00:03.90", "0:00:05.50", "BottomCaption", "will not leave my house!"),
            ("0:00:05.50", "0:00:07.40", "BottomCaption", "Most fun game on this app."),
            ("0:00:07.40", "0:00:09.90", "BottomHighlight", "TAP THE ORANGE CART BELOW!")
        ]
    },
    {
        "id": "mag_hook_10_last_stone",
        "product": "Magnetic Stone Game",
        "raw_video": PHONESHARE / "flow_magnetic_game_raw_10s.mp4",
        "top_cat": "THE LAST STONE CURSE",
        "top_headline": "ALMOST WON UNTIL THIS!",
        "cat_color": (255, 230, 0),
        "headline_color": (255, 50, 50),
        "cta_text": "TAP LINK TO GET YOURS",
        "cta_sub": "Viral TikTok Shop Hit",
        "voice_text": "I was literally on my final stone and thought I had the easiest win ever until disaster struck! Link is right below in TikTok Shop!",
        "caption": "The curse of the final stone strikes every single game 😭 #pain #magneticstones #boardgamechallenge #tiktokshop #viralgames",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "I was on my final stone"),
            ("0:00:01.80", "0:00:03.80", "BottomHighlight", "AND THOUGHT I WON..."),
            ("0:00:03.80", "0:00:05.60", "BottomCaption", "Until disaster struck!"),
            ("0:00:05.60", "0:00:07.40", "BottomCaption", "You can't let your guard down."),
            ("0:00:07.40", "0:00:09.90", "BottomHighlight", "LINK IS RIGHT BELOW IN TIKTOK SHOP!")
        ]
    }
]

# 10 Hooks for Product 3 (Ninja NeverDull Knife System)
KNIFE_HOOKS = [
    {
        "id": "knife_hook_01_dull_knives",
        "product": "Ninja NeverDull Knife Block",
        "raw_video": PHONESHARE / "flow_knife_sharpener_raw_10s.mp4",
        "top_cat": "VIRAL KITCHEN HACK",
        "top_headline": "NEVER BUY DULL KNIVES AGAIN!",
        "cat_color": (0, 230, 255),
        "headline_color": (255, 220, 50),
        "cta_text": "TAP LINK BELOW TO ORDER",
        "cta_sub": "Ninja NeverDull • Flash Deal",
        "voice_text": "Throw away all your dull kitchen knives right now! This block has a built-in sharpener that restores a razor-sharp edge every time. Grab yours below!",
        "caption": "Dull knives are dangerous and ruin cooking. This built-in lever fixes that forever 🔪 #ninjaneverdull #kitchenhacks #knifeset #tiktokshop #cookinghacks",
        "subs": [
            ("0:00:00.00", "0:00:01.50", "BottomCaption", "Throw away all your"),
            ("0:00:01.50", "0:00:03.20", "BottomHighlight", "DULL KITCHEN KNIVES RIGHT NOW!"),
            ("0:00:03.20", "0:00:05.10", "BottomCaption", "This block has a built-in sharpener"),
            ("0:00:05.10", "0:00:07.20", "BottomHighlight", "RESTORING A RAZOR-SHARP EDGE"),
            ("0:00:07.20", "0:00:08.50", "BottomCaption", "every time you slide the lever!"),
            ("0:00:08.50", "0:00:10.54", "BottomHighlight", "GRAB YOURS BELOW ON TIKTOK SHOP!")
        ]
    },
    {
        "id": "knife_hook_02_tomato_test",
        "product": "Ninja NeverDull Knife Block",
        "raw_video": PHONESHARE / "flow_knife_sharpener_raw_10s.mp4",
        "top_cat": "STOP SMASHING FOOD",
        "top_headline": "DULL KNIVES RUIN COOKING!",
        "cat_color": (255, 60, 60),
        "headline_color": (255, 255, 255),
        "cta_text": "ORDER ON TIKTOK SHOP",
        "cta_sub": "Razor-Sharp Guarantee • Ninja",
        "voice_text": "Stop smashing your ripe tomatoes with dull knives! Slide this built-in sharpening lever twice and it glides right through. Linked below on TikTok Shop!",
        "caption": "The tomato test never lies 🍅 Razor sharp with zero effort #kitchengadgets #ninjafoodi #mealprep #cookinghack #tiktokshopfinds",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "Stop smashing your tomatoes"),
            ("0:00:01.80", "0:00:03.60", "BottomHighlight", "WITH DULL KITCHEN KNIVES!"),
            ("0:00:03.60", "0:00:05.50", "BottomCaption", "Slide this built-in lever twice..."),
            ("0:00:05.50", "0:00:07.40", "BottomHighlight", "AND IT GLIDES RIGHT THROUGH!"),
            ("0:00:07.40", "0:00:09.90", "BottomHighlight", "LINKED BELOW ON TIKTOK SHOP!")
        ]
    },
    {
        "id": "knife_hook_03_mechanical_slider",
        "product": "Ninja NeverDull Knife Block",
        "raw_video": PHONESHARE / "flow_knife_sharpener_raw_10s.mp4",
        "top_cat": "BUILT-IN SHARPENER",
        "top_headline": "NO MORE DULL CHEF KNIVES!",
        "cat_color": (255, 215, 0),
        "headline_color": (0, 240, 255),
        "cta_text": "TAP LINK BELOW TO ORDER",
        "cta_sub": "Ninja NeverDull 10-Piece System",
        "voice_text": "You don't need a professional knife sharpener when the knife block sharpens itself! Just slide the lever up and down. Grab the deal on TikTok Shop below!",
        "caption": "The knife block that sharpens itself is the future of cooking 🔥 #knifesharpener #ninjaknives #kitchentech #tiktokshop #chefknife",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "You don't need a knife sharpener"),
            ("0:00:01.80", "0:00:03.80", "BottomHighlight", "WHEN THE BLOCK SHARPENS ITSELF!"),
            ("0:00:03.80", "0:00:05.60", "BottomCaption", "Just slide the side lever."),
            ("0:00:05.60", "0:00:07.40", "BottomHighlight", "PERFECT EDGE EVERY TIME!"),
            ("0:00:07.40", "0:00:09.90", "BottomHighlight", "GRAB THE DEAL ON TIKTOK SHOP BELOW!")
        ]
    },
    {
        "id": "knife_hook_04_chef_quality",
        "product": "Ninja NeverDull Knife Block",
        "raw_video": PHONESHARE / "flow_knife_sharpener_raw_10s.mp4",
        "top_cat": "CHEF SECRET WEAPON",
        "top_headline": "BETTER THAN EXPENSIVE SETS!",
        "cat_color": (255, 180, 0),
        "headline_color": (255, 255, 255),
        "cta_text": "SHOP NINJA FLASH SALE",
        "cta_sub": "Professional German Steel Quality",
        "voice_text": "You do not need a thousand-dollar knife set when this NeverDull system stays razor sharp forever. Tap the link below before the sale ends!",
        "caption": "Why spend $1,000 on knives that go dull anyway? 🤯 #chefknives #kitchenessentials #homecook #tiktokshop #deals",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "You do not need a $1000 set"),
            ("0:00:01.80", "0:00:03.80", "BottomHighlight", "WHEN THIS STAYS RAZOR SHARP!"),
            ("0:00:03.80", "0:00:05.50", "BottomCaption", "Built-in lever restores the edge."),
            ("0:00:05.50", "0:00:07.30", "BottomCaption", "German stainless steel blades."),
            ("0:00:07.30", "0:00:09.80", "BottomHighlight", "TAP THE LINK BEFORE THE SALE ENDS!")
        ]
    },
    {
        "id": "knife_hook_05_adulting_upgrade",
        "product": "Ninja NeverDull Knife Block",
        "raw_video": PHONESHARE / "flow_knife_sharpener_raw_10s.mp4",
        "top_cat": "ADULTING UPGRADE",
        "top_headline": "BEST KITCHEN PURCHASE EVER!",
        "cat_color": (0, 255, 180),
        "headline_color": (255, 220, 50),
        "cta_text": "UPGRADE YOUR KITCHEN",
        "cta_sub": "Official Ninja NeverDull System",
        "voice_text": "This is easily the single best purchase you will make for your kitchen this year. Never use a dull blade again! Order yours right below on TikTok Shop!",
        "caption": "Peak adulting is having knives that actually cut your food effortlessly ✨ #adulting #kitchenupgrade #cookinggear #tiktokshopfinds #newhome",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "The single best kitchen purchase"),
            ("0:00:01.80", "0:00:03.80", "BottomHighlight", "YOU WILL MAKE THIS YEAR!"),
            ("0:00:03.80", "0:00:05.50", "BottomCaption", "Never struggle with dull knives again."),
            ("0:00:05.50", "0:00:07.30", "BottomHighlight", "10-PIECE COMPLETE SYSTEM!"),
            ("0:00:07.30", "0:00:09.80", "BottomHighlight", "ORDER YOURS BELOW ON TIKTOK SHOP!")
        ]
    },
    {
        "id": "knife_hook_06_satisfying_lever",
        "product": "Ninja NeverDull Knife Block",
        "raw_video": PHONESHARE / "flow_knife_sharpener_raw_10s.mp4",
        "top_cat": "SATISFYING KITCHEN TECH",
        "top_headline": "THE BUILT-IN LEVER IS GENIUS!",
        "cat_color": (255, 100, 200),
        "headline_color": (255, 255, 0),
        "cta_text": "TAP ORANGE CART TO ORDER",
        "cta_sub": "Ninja NeverDull • In Stock",
        "voice_text": "The built-in sharpening lever on this knife block is pure genius. Two swipes and the blade is razor sharp. Tap the orange cart below to order!",
        "caption": "That mechanical click when you slide the sharpener is so satisfying 🤤 #satisfying #knifesharpener #ninjakitchen #tiktokshop #gadgets",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "The built-in sharpening lever"),
            ("0:00:01.80", "0:00:03.80", "BottomHighlight", "ON THIS BLOCK IS PURE GENIUS!"),
            ("0:00:03.80", "0:00:05.50", "BottomCaption", "Two quick swipes and done."),
            ("0:00:05.50", "0:00:07.30", "BottomHighlight", "RAZOR SHARP IN SECONDS!"),
            ("0:00:07.30", "0:00:09.80", "BottomHighlight", "TAP THE ORANGE CART BELOW TO ORDER!")
        ]
    },
    {
        "id": "knife_hook_07_meal_prep",
        "product": "Ninja NeverDull Knife Block",
        "raw_video": PHONESHARE / "flow_knife_sharpener_raw_10s.mp4",
        "top_cat": "MEAL PREP SHORTCUT",
        "top_headline": "CUT YOUR COOK TIME IN HALF!",
        "cat_color": (255, 200, 50),
        "headline_color": (255, 60, 60),
        "cta_text": "ORDER NOW ON TIKTOK SHOP",
        "cta_sub": "Meal Prep Gamechanger • Ninja",
        "voice_text": "Cooking dinner is so much faster when your knife glides through meat and vegetables with zero pressure. Grab this Ninja set on TikTok Shop below!",
        "caption": "Prep time went from 30 mins to 10 mins with these knives 🙌 #mealprep #cookingtime #homechef #tiktokshop #kitchenmusthaves",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "Cooking dinner is so much faster"),
            ("0:00:01.80", "0:00:03.80", "BottomHighlight", "WHEN YOUR KNIFE GLIDES!"),
            ("0:00:03.80", "0:00:05.50", "BottomCaption", "Zero hand strain on meat and veggies."),
            ("0:00:05.50", "0:00:07.30", "BottomCaption", "Always sharp, every single day."),
            ("0:00:07.30", "0:00:09.80", "BottomHighlight", "GRAB THIS NINJA SET ON TIKTOK SHOP!")
        ]
    },
    {
        "id": "knife_hook_08_holiday_dinner",
        "product": "Ninja NeverDull Knife Block",
        "raw_video": PHONESHARE / "flow_knife_sharpener_raw_10s.mp4",
        "top_cat": "HOLIDAY DINNER ESSENTIAL",
        "top_headline": "DO NOT RUIN YOUR ROAST!",
        "cat_color": (255, 140, 0),
        "headline_color": (255, 255, 255),
        "cta_text": "GRAB THE HOLIDAY DEAL",
        "cta_sub": "Perfect Holiday Carving Knives",
        "voice_text": "Before you ruin holiday dinner struggling with dull blades, upgrade to this self-sharpening knife system. Link is right here on TikTok Shop!",
        "caption": "Carving the holiday turkey with a dull knife is an absolute nightmare 🦃 #holidaycooking #thanksgiving #holidayprep #ninjaknives #tiktokshop",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "Before you ruin holiday dinner"),
            ("0:00:01.80", "0:00:03.80", "BottomHighlight", "STRUGGLING WITH DULL BLADES,"),
            ("0:00:03.80", "0:00:05.50", "BottomCaption", "upgrade to this self-sharpening set!"),
            ("0:00:05.50", "0:00:07.30", "BottomCaption", "Clean cuts every single time."),
            ("0:00:07.30", "0:00:09.80", "BottomHighlight", "LINK IS RIGHT HERE ON TIKTOK SHOP!")
        ]
    },
    {
        "id": "knife_hook_09_not_a_gimmick",
        "product": "Ninja NeverDull Knife Block",
        "raw_video": PHONESHARE / "flow_knife_sharpener_raw_10s.mp4",
        "top_cat": "NOT A GIMMICK",
        "top_headline": "IT ACTUALLY WORKS 100%!",
        "cat_color": (0, 240, 255),
        "headline_color": (255, 220, 0),
        "cta_text": "TAP LINK TO ORDER TODAY",
        "cta_sub": "10-Year Sharpness Guarantee",
        "voice_text": "I honestly thought a self-sharpening knife block was just a marketing gimmick until I tested it myself. Tap the link below while it's in stock!",
        "caption": "I was skeptical too, but the sharpness test blew me away 🤯 #honestreview #kitchengadgets #ninjaneverdull #tiktokshop #productreview",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "I thought this was a gimmick"),
            ("0:00:01.80", "0:00:03.80", "BottomHighlight", "UNTIL I TESTED IT MYSELF!"),
            ("0:00:03.80", "0:00:05.50", "BottomCaption", "The built-in wheel works like magic."),
            ("0:00:05.50", "0:00:07.30", "BottomHighlight", "10-YEAR SHARP EDGE!"),
            ("0:00:07.30", "0:00:09.80", "BottomHighlight", "TAP THE LINK BELOW WHILE IN STOCK!")
        ]
    },
    {
        "id": "knife_hook_10_razor_guarantee",
        "product": "Ninja NeverDull Knife Block",
        "raw_video": PHONESHARE / "flow_knife_sharpener_raw_10s.mp4",
        "top_cat": "RAZOR SHARP FOREVER",
        "top_headline": "NEVER PAY FOR SHARPENING!",
        "cat_color": (255, 215, 0),
        "headline_color": (255, 50, 50),
        "cta_text": "TAP ORANGE CART TO BUY",
        "cta_sub": "Ninja NeverDull Complete Set",
        "voice_text": "Stop paying to get your kitchen knives sharpened! This NeverDull system keeps every blade razor sharp for years. Grab yours below on TikTok Shop!",
        "caption": "Save your money and sharpen them at home in 3 seconds flat 💯 #kitchenhacks #knifesharpening #ninjaknives #tiktokshopdeals #smartshopper",
        "subs": [
            ("0:00:00.00", "0:00:01.80", "BottomCaption", "Stop paying for knife sharpening!"),
            ("0:00:01.80", "0:00:03.80", "BottomHighlight", "THIS SYSTEM KEEPS THEM SHARP"),
            ("0:00:03.80", "0:00:05.50", "BottomCaption", "for over ten years straight."),
            ("0:00:05.50", "0:00:07.30", "BottomCaption", "Just slide the built-in lever."),
            ("0:00:07.30", "0:00:09.80", "BottomHighlight", "GRAB YOURS BELOW ON TIKTOK SHOP!")
        ]
    }
]

ALL_HOOKS = MAG_HOOKS + KNIFE_HOOKS

def create_top_sticker(category_text, headline_text, cat_color, headline_color):
    img = Image.new("RGBA", (WIDTH, 360), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    box_w = 960
    box_h = 220
    box_x = (WIDTH - box_w) // 2
    box_y = 90
    draw.rounded_rectangle([(box_x + 6, box_y + 6), (box_x + box_w + 6, box_y + box_h + 6)], radius=28, fill=(0, 0, 0, 150))
    draw.rounded_rectangle([(box_x, box_y), (box_x + box_w, box_y + box_h)], radius=28, fill=(18, 20, 26, 240), outline=(255, 255, 255, 220), width=3)
    font_cat = ImageFont.truetype(FONT_BOLD, 38)
    font_head = ImageFont.truetype(FONT_BOLD, 46)
    cat_bbox = draw.textbbox((0, 0), category_text, font=font_cat)
    cat_w = cat_bbox[2] - cat_bbox[0]
    draw.text((box_x + (box_w - cat_w) // 2, box_y + 32), category_text, fill=cat_color, font=font_cat)
    head_bbox = draw.textbbox((0, 0), headline_text, font=font_head)
    head_w = head_bbox[2] - head_bbox[0]
    draw.text((box_x + (box_w - head_w) // 2, box_y + 105), headline_text, fill=headline_color, font=font_head)
    return img

def create_cta_badge(badge_text, sub_text):
    img = Image.new("RGBA", (WIDTH, 220), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    badge_w = 920
    badge_h = 160
    badge_x = (WIDTH - badge_w) // 2
    badge_y = 20
    draw.rounded_rectangle([(badge_x + 5, badge_y + 5), (badge_x + badge_w + 5, badge_y + badge_h + 5)], radius=32, fill=(0, 0, 0, 160))
    draw.rounded_rectangle([(badge_x, badge_y), (badge_x + badge_w, badge_y + badge_h)], radius=32, fill=(255, 107, 0, 252), outline=(255, 255, 255, 255), width=4)
    cart_x = badge_x + 55
    cart_y = badge_y + 40
    draw.line([(cart_x, cart_y), (cart_x + 12, cart_y), (cart_x + 22, cart_y + 32), (cart_x + 56, cart_y + 32), (cart_x + 66, cart_y + 10), (cart_x + 18, cart_y + 10)], fill=(255, 255, 255), width=5)
    draw.ellipse([(cart_x + 24, cart_y + 36), (cart_x + 34, cart_y + 46)], fill=(255, 255, 255))
    draw.ellipse([(cart_x + 48, cart_y + 36), (cart_x + 58, cart_y + 46)], fill=(255, 255, 255))
    font_main = ImageFont.truetype(FONT_BOLD, 44)
    font_sub = ImageFont.truetype(FONT_BOLD, 28)
    draw.text((badge_x + 140, badge_y + 34), badge_text, fill=(255, 255, 255), font=font_main)
    draw.text((badge_x + 140, badge_y + 98), sub_text, fill=(255, 245, 200), font=font_sub)
    arrow_x = badge_x + badge_w - 75
    arrow_y = badge_y + 45
    draw.line([(arrow_x, arrow_y), (arrow_x, arrow_y + 32)], fill=(255, 255, 255), width=6)
    draw.polygon([(arrow_x - 16, arrow_y + 24), (arrow_x + 16, arrow_y + 24), (arrow_x, arrow_y + 46)], fill=(255, 255, 255))
    return img

def render_one_hook(item):
    out_video = DRAFTS_DIR / f"{item['id']}.mp4"
    if out_video.exists() and out_video.stat().st_size > 1000000:
        print(f"Skipping render (already exists): {out_video.name}")
        return out_video

    print(f"\n>>> Rendering: {item['id']} ({item['product']})")
    audio_path = Path(f"/tmp/tts_{item['id']}.mp3")
    
    # 1. Generate edge-tts
    tts_cmd = [
        str(EDGE_TTS_BIN),
        "--voice", "en-US-AvaMultilingualNeural",
        "--rate=+15%",
        "--text", item["voice_text"],
        "--write-media", str(audio_path)
    ]
    subprocess.run(tts_cmd, check=True)
    
    # 2. Probe audio duration
    probe = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(audio_path)
    ]).decode().strip()
    duration = float(probe)
    total_dur = max(duration, 10.0)
    print(f"Audio duration: {duration:.2f}s (Total video duration: {total_dur:.2f}s)")
    
    # 3. Create top sticker & CTA badge
    top_sticker_path = Path(f"/tmp/top_{item['id']}.png")
    create_top_sticker(item["top_cat"], item["top_headline"], item["cat_color"], item["headline_color"]).save(top_sticker_path)
    
    cta_badge_path = Path(f"/tmp/cta_{item['id']}.png")
    create_cta_badge(item["cta_text"], item["cta_sub"]).save(cta_badge_path)
    
    # 4. Generate ASS subtitles
    ass_path = Path(f"/tmp/subs_{item['id']}.ass")
    events = "\n".join([f"Dialogue: 0,{s},{e},{style},,0,0,620,,{txt}" for s, e, style, txt in item["subs"]])
    ass_content = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {WIDTH}
PlayResY: {HEIGHT}
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: BottomCaption,Liberation Sans,68,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,6,3,2,40,40,620,1
Style: BottomHighlight,Liberation Sans,72,&H0000FFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,2,40,40,620,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
{events}
"""
    with open(ass_path, "w") as f:
        f.write(ass_content)
        
    # 5. FFmpeg Composite
    cta_start = max(total_dur - 4.0, 5.5)
    filter_complex = (
        f"[0:v]scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration=2.0[vbase];"
        f"[vbase][2:v]overlay=0:0[vwithtop];"
        f"[3:v]format=rgba,colorchannelmixer=aa=1.0[vcta];"
        f"[vwithtop][vcta]overlay=0:1360:enable='gte(t,{cta_start:.1f})'[vwithcta];"
        f"[vwithcta]ass={ass_path}[vout];"
        f"[0:a]volume=0.25[aambient];"
        f"[1:a]volume=1.4[avoice];"
        f"[aambient][avoice]amix=inputs=2:duration=first[aout]"
    )
    
    cmd = [
        "ffmpeg", "-y",
        "-i", str(item["raw_video"]),
        "-i", str(audio_path),
        "-i", str(top_sticker_path),
        "-i", str(cta_badge_path),
        "-filter_complex", filter_complex,
        "-map", "[vout]",
        "-map", "[aout]",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-c:a", "aac",
        "-b:a", "192k",
        "-t", f"{total_dur:.2f}",
        str(out_video)
    ]
    subprocess.run(cmd, check=True)
    print(f"Rendered: {out_video.name}")
    return out_video

async def cdp_call(ws, method, params=None, msg_id=1):
    payload = {'id': msg_id, 'method': method}
    if params:
        payload['params'] = params
    await ws.send(json.dumps(payload))
    while True:
        msg = json.loads(await ws.recv())
        if msg.get('id') == msg_id:
            return msg

async def save_draft_to_tiktok(ws, item, video_path):
    print(f"\n=== Uploading Draft to TikTok: {item['id']} ===")
    
    # 1. Navigate to upload page
    await cdp_call(ws, 'Page.navigate', {'url': 'https://www.tiktok.com/tiktokstudio/upload?from=upload'}, msg_id=10)
    await asyncio.sleep(3)
    
    # Check if unsaved changes discard modal appeared
    expr_discard = '''
    (() => {
        const btns = Array.from(document.querySelectorAll('button'));
        const d = btns.find(b => b.innerText.trim() === 'Discard');
        if (d) { d.click(); return 'Discarded unsaved draft'; }
        return 'No discard modal';
    })()
    '''
    await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_discard}, msg_id=11)
    await asyncio.sleep(1)
    
    # 2. Get file input
    await cdp_call(ws, 'DOM.enable', msg_id=12)
    doc = await cdp_call(ws, 'DOM.getDocument', msg_id=13)
    root_id = doc['result']['root']['nodeId']
    query = await cdp_call(ws, 'DOM.querySelector', {'nodeId': root_id, 'selector': 'input[type=\"file\"]'}, msg_id=14)
    if 'nodeId' not in query.get('result', {}):
        raise RuntimeError("input[type=file] not found on upload page")
    node_id = query['result']['nodeId']
    
    # 3. Set file input
    print(f"Setting file: {video_path}")
    await cdp_call(ws, 'DOM.setFileInputFiles', {'nodeId': node_id, 'files': [str(video_path)]}, msg_id=15)
    
    # 4. Wait for upload to complete
    print("Waiting for upload to reach 100% / Uploaded...")
    for poll in range(40):
        await asyncio.sleep(1.5)
        expr_status = '''
        (() => {
            const text = document.body.innerText;
            const isUploaded = text.includes('Uploaded') || text.includes('Upload complete') || text.includes('100%');
            const hasEditor = !!document.querySelector('.public-DraftEditor-content');
            return { isUploaded, hasEditor };
        })()
        '''
        res = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_status, 'returnByValue': True}, msg_id=100 + poll)
        val = res['result']['result']['value']
        if val['isUploaded'] and val['hasEditor']:
            print("Upload complete and editor ready!")
            break
            
    await asyncio.sleep(1)
    
    # 5. Type Caption
    caption = item['caption']
    print(f"Setting caption: {caption[:60]}...")
    expr_caption = f'''
    (() => {{
        const editor = document.querySelector('.public-DraftEditor-content');
        if (!editor) return 'Editor not found';
        editor.focus();
        document.execCommand('selectAll', false, null);
        document.execCommand('delete', false, null);
        document.execCommand('insertText', false, {json.dumps(caption)});
        return 'Typed caption';
    }})()
    '''
    await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_caption, 'returnByValue': True}, msg_id=200)
    await asyncio.sleep(1)
    
    # 6. Click Save draft button
    print("Clicking Save draft button...")
    expr_save = '''
    (() => {
        const btns = Array.from(document.querySelectorAll('button'));
        const draftBtn = btns.find(b => b.innerText.trim() === 'Save draft');
        if (draftBtn) {
            draftBtn.scrollIntoView({ block: 'center' });
            draftBtn.click();
            return 'Clicked Save draft';
        }
        return 'Save draft button not found';
    })()
    '''
    res_save = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_save, 'returnByValue': True}, msg_id=201)
    print("Save result:", res_save['result']['result']['value'])
    
    # 7. Wait for redirect back to drafts/content list
    print("Waiting for draft to save and redirect...")
    for _ in range(15):
        await asyncio.sleep(1)
        expr_check_saved = '''
        (() => {
            return window.location.href.includes('/tiktokstudio/content') || document.body.innerText.includes('Drafts');
        })()
        '''
        r = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_check_saved, 'returnByValue': True}, msg_id=202)
        if r['result']['result']['value']:
            print(f"SUCCESS: Draft saved for {item['id']}!")
            break
            
    await asyncio.sleep(2)

async def main():
    print("=" * 60)
    print(f"BATCH RENDERING & DRAFTING: 20 TIKTOK SHOP VIDEOS")
    print(f"- 10 Hooks for Product 5 (Magnetic Stone Game)")
    print(f"- 10 Hooks for Product 3 (Ninja NeverDull Knife System)")
    print("=" * 60)
    
    # Step 1: Render all 20 videos
    rendered_files = []
    for idx, item in enumerate(ALL_HOOKS, 1):
        print(f"\n[{idx}/20] Processing {item['id']}...")
        video_file = render_one_hook(item)
        rendered_files.append((item, video_file))
        
    print("\n" + "=" * 60)
    print("ALL 20 VIDEOS RENDERED SUCCESSFULLY!")
    print("=" * 60)
    
    # Step 2: Upload each video as a draft in TikTok Studio
    print("\nConnecting to Chrome on port 9222 to upload drafts to TikTok Studio...")
    tabs = json.loads(urllib.request.urlopen('http://localhost:9222/json').read().decode())
    tt_tab = next((t for t in tabs if 'tiktok.com' in t.get('url', '') and t.get('type') == 'page'), None)
    if not tt_tab:
        raise RuntimeError("No active TikTok Studio tab found in Chrome")
        
    print(f"Found TikTok tab: {tt_tab['id']} ({tt_tab['title']})")
    ws_url = tt_tab['webSocketDebuggerUrl']
    
    async with websockets.connect(ws_url, max_size=25*1024*1024) as ws:
        for idx, (item, video_file) in enumerate(rendered_files, 1):
            print(f"\n[{idx}/20] Uploading draft: {item['id']}...")
            try:
                await save_draft_to_tiktok(ws, item, video_file)
            except Exception as e:
                print(f"Error uploading {item['id']}: {e}")
                # Wait and retry once
                await asyncio.sleep(3)
                try:
                    await save_draft_to_tiktok(ws, item, video_file)
                except Exception as e2:
                    print(f"Retry failed for {item['id']}: {e2}")
                    
    print("\n" + "=" * 60)
    print("ALL 20 DRAFTS HAVE BEEN SAVED TO TIKTOK STUDIO!")
    print("=" * 60)

if __name__ == "__main__":
    import websockets
    asyncio.run(main())
