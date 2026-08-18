#!/usr/bin/env python3
"""
Generate PNG icons for Civilization 6 mod
Creates simple, symbolic icons that work at small sizes (down to 22px)
"""

from PIL import Image, ImageDraw
import os
import math

# Output directory
OUTPUT_DIR = "/Users/unnas/src/civ-6-mods/icons"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Standard sizes for Civ 6 icons
SIZES = [256, 128, 64, 45, 32, 22]

def save_icon(img, name, sizes=SIZES):
    """Save icon at multiple sizes"""
    for size in sizes:
        resized = img.resize((size, size), Image.Resampling.LANCZOS)
        resized.save(os.path.join(OUTPUT_DIR, f"{name}_{size}.png"))
    # Also save the base size
    img.save(os.path.join(OUTPUT_DIR, f"{name}_256.png"))
    print(f"Created: {name}")

def create_vancouver_icon():
    """Orca whale symbol - Pacific Northwest theme"""
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background circle (ocean blue)
    padding = 10
    draw.ellipse([padding, padding, size-padding, size-padding],
                 fill=(0, 51, 102, 255))  # Dark ocean blue

    # Simplified orca shape - stylized Pacific Northwest art style
    # Body (black)
    center_x, center_y = size//2, size//2

    # Main body oval
    body_points = [
        (50, 140), (70, 100), (120, 80), (180, 85),
        (220, 110), (230, 140), (220, 170), (180, 190),
        (120, 195), (70, 180), (50, 160)
    ]
    draw.polygon(body_points, fill=(20, 20, 20, 255))

    # White belly patch
    belly_points = [
        (80, 145), (100, 130), (150, 125), (170, 135),
        (170, 155), (150, 165), (100, 165), (80, 155)
    ]
    draw.polygon(belly_points, fill=(255, 255, 255, 255))

    # White eye patch (distinctive orca marking)
    draw.ellipse([85, 105, 115, 125], fill=(255, 255, 255, 255))

    # Dorsal fin (tall, triangular)
    fin_points = [(140, 85), (155, 35), (170, 85)]
    draw.polygon(fin_points, fill=(20, 20, 20, 255))

    # Tail flukes
    tail_points = [(210, 130), (245, 100), (250, 130), (250, 150), (245, 180), (210, 150)]
    draw.polygon(tail_points, fill=(20, 20, 20, 255))

    save_icon(img, "vancouver_civ")

def create_luongo_icon():
    """Hockey goalie theme - Roberto Luongo leader portrait"""
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background (Canucks blue)
    padding = 10
    draw.ellipse([padding, padding, size-padding, size-padding],
                 fill=(0, 32, 91, 255))  # Canucks blue

    # Goalie mask silhouette (front view, stylized)
    mask_color = (255, 255, 255, 255)

    # Main mask shape
    mask_points = [
        (65, 80), (80, 55), (128, 45), (176, 55), (191, 80),
        (200, 120), (195, 170), (175, 210), (128, 225),
        (81, 210), (61, 170), (56, 120)
    ]
    draw.polygon(mask_points, fill=mask_color)

    # Cage bars (horizontal)
    bar_color = (100, 100, 100, 255)
    for y in [120, 145, 170, 195]:
        draw.line([(70, y), (186, y)], fill=bar_color, width=4)

    # Vertical cage bars
    for x in [90, 128, 166]:
        draw.line([(x, 110), (x, 210)], fill=bar_color, width=4)

    # Eye holes (dark)
    draw.ellipse([85, 75, 115, 105], fill=(20, 20, 40, 255))
    draw.ellipse([141, 75, 171, 105], fill=(20, 20, 40, 255))

    # Number 1 on forehead (Luongo's number)
    draw.rectangle([122, 55, 134, 72], fill=(0, 128, 0, 255))  # Green accent

    save_icon(img, "luongo_leader")

def create_canucks_fan_icon():
    """Hockey fan/riot theme unit icon"""
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background (energetic orange/red for riot theme)
    padding = 10
    draw.ellipse([padding, padding, size-padding, size-padding],
                 fill=(180, 60, 30, 255))

    # Raised fist holding hockey stick
    # Fist
    fist_color = (220, 180, 140, 255)
    draw.ellipse([90, 80, 166, 170], fill=fist_color)

    # Fingers (simplified raised fist)
    finger_width = 18
    for i, x in enumerate([95, 113, 131, 149]):
        height = 60 if i in [1, 2] else 50
        draw.rectangle([x, 80-height, x+finger_width, 95], fill=fist_color)
        # Knuckle lines
        draw.line([(x+finger_width//2, 85), (x+finger_width//2, 95)],
                  fill=(180, 140, 100, 255), width=2)

    # Thumb
    draw.ellipse([70, 100, 100, 140], fill=fist_color)

    # Hockey stick (diagonal across)
    stick_color = (139, 90, 43, 255)  # Wood brown
    # Shaft
    draw.line([(45, 220), (210, 60)], fill=stick_color, width=12)
    # Blade
    blade_points = [(200, 65), (230, 50), (240, 70), (215, 85)]
    draw.polygon(blade_points, fill=stick_color)

    # Jersey sleeve (Canucks colors)
    draw.arc([70, 150, 186, 230], 0, 180, fill=(0, 32, 91, 255), width=20)

    save_icon(img, "canucks_fan_unit")

def create_totem_pole_icon():
    """Pacific Northwest totem pole improvement"""
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background (forest green)
    padding = 10
    draw.ellipse([padding, padding, size-padding, size-padding],
                 fill=(34, 85, 51, 255))

    # Totem pole colors
    red = (180, 50, 30, 255)
    black = (30, 30, 30, 255)
    cedar = (160, 100, 60, 255)
    white = (240, 235, 220, 255)

    # Main pole shaft
    pole_left, pole_right = 88, 168
    draw.rectangle([pole_left, 35, pole_right, 240], fill=cedar)

    # Top figure - Eagle/Thunderbird
    # Wings spread
    draw.polygon([(45, 60), (88, 45), (88, 80)], fill=black)
    draw.polygon([(211, 60), (168, 45), (168, 80)], fill=black)
    # Head
    draw.ellipse([100, 35, 156, 75], fill=black)
    # Beak
    draw.polygon([(128, 55), (128, 90), (145, 72)], fill=(200, 180, 50, 255))
    # Eyes
    draw.ellipse([108, 45, 125, 60], fill=white)
    draw.ellipse([131, 45, 148, 60], fill=white)
    draw.ellipse([113, 48, 120, 57], fill=black)
    draw.ellipse([136, 48, 143, 57], fill=black)

    # Middle figure - Bear face
    draw.ellipse([92, 85, 164, 145], fill=red)
    # Bear ears
    draw.ellipse([85, 82, 105, 102], fill=red)
    draw.ellipse([151, 82, 171, 102], fill=red)
    # Bear eyes
    draw.ellipse([102, 100, 122, 120], fill=white)
    draw.ellipse([134, 100, 154, 120], fill=white)
    draw.ellipse([108, 105, 116, 115], fill=black)
    draw.ellipse([140, 105, 148, 115], fill=black)
    # Bear nose/mouth
    draw.ellipse([115, 120, 141, 145], fill=black)
    draw.ellipse([120, 125, 136, 138], fill=white)

    # Bottom figure - Whale/Orca
    draw.rectangle([pole_left, 150, pole_right, 220], fill=black)
    # Whale eyes
    draw.ellipse([95, 160, 120, 180], fill=white)
    draw.ellipse([136, 160, 161, 180], fill=white)
    # Whale mouth
    draw.arc([100, 180, 156, 215], 0, 180, fill=white, width=4)
    # Decorative bands
    draw.rectangle([pole_left, 145, pole_right, 152], fill=red)
    draw.rectangle([pole_left, 218, pole_right, 225], fill=red)

    # Base
    draw.rectangle([78, 225, 178, 245], fill=cedar)

    save_icon(img, "totem_pole_improvement")

def create_new_york_icon():
    """Statue of Liberty torch / Empire State Building"""
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background (liberty green/copper patina)
    padding = 10
    draw.ellipse([padding, padding, size-padding, size-padding],
                 fill=(42, 100, 100, 255))

    # Statue of Liberty torch
    copper = (180, 220, 200, 255)
    gold = (255, 215, 0, 255)
    flame_orange = (255, 150, 50, 255)
    flame_yellow = (255, 230, 100, 255)

    # Torch handle/arm
    draw.polygon([(108, 250), (148, 250), (145, 140), (111, 140)], fill=copper)

    # Hand holding torch (simplified)
    draw.ellipse([95, 125, 161, 165], fill=copper)

    # Torch cup/brazier
    draw.polygon([(90, 130), (166, 130), (155, 90), (101, 90)], fill=gold)
    draw.rectangle([95, 85, 161, 95], fill=gold)

    # Flame
    flame_points = [
        (128, 20), (145, 50), (155, 45), (148, 70),
        (160, 65), (140, 88), (128, 85), (116, 88),
        (96, 65), (108, 70), (101, 45), (111, 50)
    ]
    draw.polygon(flame_points, fill=flame_orange)

    # Inner flame
    inner_flame = [
        (128, 35), (138, 55), (145, 52), (135, 75),
        (128, 72), (121, 75), (111, 52), (118, 55)
    ]
    draw.polygon(inner_flame, fill=flame_yellow)

    # Crown spikes hint at top
    for angle in range(-60, 61, 30):
        rad = math.radians(angle - 90)
        x1 = 128 + 20 * math.cos(rad)
        y1 = 20 + 20 * math.sin(rad)
        x2 = 128 + 35 * math.cos(rad)
        y2 = 20 + 35 * math.sin(rad)
        # Just the glow effect

    save_icon(img, "new_york_civ")

def create_hamilton_icon():
    """Alexander Hamilton - founding father style portrait"""
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background (currency green/parchment)
    padding = 10
    draw.ellipse([padding, padding, size-padding, size-padding],
                 fill=(50, 80, 60, 255))

    # Silhouette style portrait (like on currency)
    skin = (60, 90, 70, 255)  # Greenish tint like money
    highlight = (80, 110, 85, 255)
    dark = (35, 55, 40, 255)

    # Head oval
    draw.ellipse([80, 50, 176, 170], fill=skin)

    # Period-appropriate powdered hair/wig (pulled back)
    draw.ellipse([75, 45, 181, 120], fill=highlight)
    # Hair tied back
    draw.ellipse([165, 90, 200, 130], fill=highlight)
    draw.rectangle([175, 95, 195, 125], fill=highlight)
    # Ribbon
    draw.rectangle([185, 105, 210, 115], fill=dark)

    # Face features (simplified, profile-ish)
    # Forehead to nose line
    draw.polygon([(120, 75), (115, 95), (105, 115), (110, 130)], fill=dark)

    # Eye area
    draw.ellipse([125, 95, 145, 110], fill=dark)

    # Nose
    draw.polygon([(105, 115), (95, 135), (110, 140), (115, 125)], fill=skin)

    # Mouth
    draw.line([(108, 150), (135, 148)], fill=dark, width=3)

    # Chin
    draw.arc([95, 145, 145, 175], 220, 320, fill=dark, width=2)

    # Colonial collar/cravat
    draw.polygon([(85, 170), (171, 170), (185, 200), (128, 230), (71, 200)],
                 fill=(220, 215, 200, 255))
    # Coat
    draw.polygon([(50, 195), (85, 175), (128, 235), (45, 250)], fill=dark)
    draw.polygon([(206, 195), (171, 175), (128, 235), (211, 250)], fill=dark)

    # Ruffled cravat detail
    for x in range(100, 160, 12):
        draw.ellipse([x, 180, x+15, 200], outline=dark, width=1)

    save_icon(img, "hamilton_leader")

def create_sal_mule_icon():
    """Sal the Mule - mule with trade goods"""
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background (warm brown/trade route)
    padding = 10
    draw.ellipse([padding, padding, size-padding, size-padding],
                 fill=(139, 90, 60, 255))

    # Mule colors
    brown = (120, 80, 50, 255)
    dark_brown = (80, 50, 30, 255)
    cream = (230, 215, 180, 255)

    # Body
    draw.ellipse([55, 100, 185, 190], fill=brown)

    # Legs (4 legs simplified)
    leg_positions = [(70, 175), (100, 175), (140, 175), (170, 175)]
    for x, y in leg_positions:
        draw.rectangle([x-8, y, x+8, y+50], fill=dark_brown)
        draw.ellipse([x-10, y+45, x+10, y+60], fill=dark_brown)  # Hooves

    # Neck and head
    draw.polygon([(160, 110), (200, 60), (220, 70), (190, 130)], fill=brown)
    # Head
    draw.ellipse([195, 45, 245, 100], fill=brown)
    # Muzzle (lighter)
    draw.ellipse([225, 65, 250, 95], fill=cream)

    # Long mule ears (distinctive!)
    draw.polygon([(200, 50), (195, 15), (210, 10), (215, 45)], fill=brown)
    draw.polygon([(220, 45), (230, 5), (245, 10), (235, 50)], fill=brown)
    # Inner ear
    draw.polygon([(203, 45), (200, 20), (210, 18), (212, 42)], fill=(180, 130, 100, 255))

    # Eye
    draw.ellipse([205, 60, 218, 75], fill=(40, 30, 20, 255))

    # Tail
    draw.polygon([(55, 130), (30, 160), (40, 170), (60, 145)], fill=dark_brown)
    draw.ellipse([25, 155, 45, 185], fill=dark_brown)  # Tail tuft

    # Pack/trade goods on back
    pack_red = (180, 50, 40, 255)
    pack_gold = (200, 170, 80, 255)
    # Saddle blanket
    draw.polygon([(70, 95), (160, 95), (165, 115), (65, 115)], fill=(60, 60, 120, 255))
    # Pack bundles
    draw.ellipse([75, 70, 115, 105], fill=pack_red)
    draw.ellipse([120, 70, 160, 105], fill=pack_gold)
    # Rope ties
    draw.line([(95, 70), (95, 95)], fill=cream, width=3)
    draw.line([(140, 70), (140, 95)], fill=cream, width=3)

    save_icon(img, "sal_mule_unit")

def create_egg_building_icon():
    """The Egg - egg-shaped performing arts building"""
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background (twilight purple - performing arts)
    padding = 10
    draw.ellipse([padding, padding, size-padding, size-padding],
                 fill=(60, 50, 90, 255))

    # Egg building colors (modernist white/grey)
    white = (240, 240, 245, 255)
    shadow = (180, 180, 190, 255)
    highlight = (255, 255, 255, 255)

    # Main egg shape (slightly tilted, architectural)
    # Draw as overlapping ellipses for 3D effect

    # Shadow/base
    draw.ellipse([65, 65, 195, 220], fill=shadow)

    # Main egg body
    draw.ellipse([55, 50, 185, 210], fill=white)

    # Highlight curve
    draw.arc([70, 60, 150, 160], 200, 340, fill=highlight, width=8)

    # Platform/pedestal base (The Egg sits on a platform)
    platform_color = (100, 100, 110, 255)
    draw.polygon([(40, 200), (216, 200), (230, 235), (26, 235)], fill=platform_color)

    # Reflection pool hint
    draw.ellipse([70, 210, 186, 230], fill=(70, 70, 100, 200))

    # Window/entrance detail (modernist slit)
    draw.rectangle([105, 120, 150, 135], fill=(40, 40, 60, 255))

    # Spotlights (performing arts center)
    for offset in [-35, 0, 35]:
        x = 128 + offset
        # Light beam
        draw.polygon([(x, 30), (x-15, 50), (x+15, 50)], fill=(255, 250, 200, 100))

    # Stars (night performance venue)
    star_positions = [(45, 40), (210, 55), (35, 75), (220, 90), (50, 25)]
    for sx, sy in star_positions:
        draw.ellipse([sx-2, sy-2, sx+2, sy+2], fill=(255, 255, 220, 255))

    save_icon(img, "egg_building")

def main():
    print("Generating Civilization 6 mod icons...")
    print(f"Output directory: {OUTPUT_DIR}")
    print("-" * 40)

    create_vancouver_icon()
    create_luongo_icon()
    create_canucks_fan_icon()
    create_totem_pole_icon()
    create_new_york_icon()
    create_hamilton_icon()
    create_sal_mule_icon()
    create_egg_building_icon()

    print("-" * 40)
    print("All icons generated successfully!")
    print(f"\nGenerated sizes: {SIZES}")
    print(f"Total files: {len(SIZES) * 8} PNG files")

if __name__ == "__main__":
    main()
