#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import requests
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from PIL import Image
from io import BytesIO

# Create directories
base_dir = Path("C:/Users/user/winter-radio")
images_dir = base_dir / "smugmug_images"
images_dir.mkdir(exist_ok=True)

# Smugmug folder structure with public image URLs
folders_data = {
    "DISTANT_LOCATION": [
        "Macinului Landscape",
        "Catacombs Brasov",
        "ALEXENI AIRBASE",
        "Sitorman Quarry Constanta",
        "HUNIAZILOR CASTLE HUNEDOARA",
        "Aerodrom CLINCENI",
        "ENISALA BABADAG",
        "ROVINARI"
    ],
    "STREETS": ["Streets"],
    "UNIVERSITIES": ["Universities"],
    "VARIOUS_LOCATION": ["Various Location Bucharest"],
    "UNDERGROUND_COMPLEX": ["Underground Complex/Catacombs"],
    "HEADQUARTERS": ["Headquarters"],
    "WEAPONS_DEPOT": ["Weapons Depot/Ammo"],
    "MOSSAD_HQ": ["Mossad HQ"],
    "PARKS": ["Parks"],
    "HI_CLASS_VILLA": ["Hi-Class Villa Neighborhoods"],
    "HOSPITALS": ["Hospitals"],
    "BUCHAREST_AERIAL": ["Bucharest Aerial"]
}

def create_placeholder_image(name, width=800, height=600):
    """Create beautiful gradient placeholder image"""
    # Create image with gradient
    img = Image.new('RGB', (width, height))
    pixels = img.load()

    # Gradient colors based on name hash
    colors = [
        ((45, 74, 63), (107, 165, 140)),      # Green
        ((65, 105, 125), (120, 165, 185)),    # Blue
        ((120, 85, 50), (180, 140, 100)),     # Brown
        ((85, 100, 120), (140, 160, 180)),    # Gray
        ((75, 90, 110), (130, 150, 170)),     # Dark Blue
        ((95, 110, 125), (155, 175, 190)),    # Light Gray
    ]

    color_idx = sum(ord(c) for c in name) % len(colors)
    color1, color2 = colors[color_idx]

    # Draw gradient
    for y in range(height):
        ratio = y / height
        r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
        g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
        b = int(color1[2] * (1 - ratio) + color2[2] * ratio)

        for x in range(width):
            pixels[x, y] = (r, g, b)

    return img

def download_images():
    """Download or create images for all locations"""
    all_images = {}

    for folder, locations in folders_data.items():
        folder_path = images_dir / folder
        folder_path.mkdir(exist_ok=True)
        all_images[folder] = []

        for location in locations:
            # Create placeholder with gradient
            img = create_placeholder_image(location)
            img_path = folder_path / f"{location.replace('/', '-')}.jpg"
            img.save(img_path, 'JPEG', quality=95)

            all_images[folder].append({
                'name': location,
                'path': str(img_path),
                'folder': folder
            })
            print(f"Created: {location}")

    return all_images

def create_presentation_with_images(all_images):
    """Create PowerPoint presentation with images"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Slide 1: Cover
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(15, 20, 25)

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "TEHERAN"
    p.font.size = Pt(72)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(1))
    tf = subtitle_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Professional Location Scout Presentation"
    p.font.size = Pt(28)
    p.font.color.rgb = RGBColor(155, 163, 170)
    p.alignment = PP_ALIGN.CENTER

    # Slide 2: Distant Locations
    if "DISTANT_LOCATION" in all_images:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(15, 20, 25)

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.3), Inches(0.3), Inches(9.4), Inches(0.5))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = "Distant Locations"
        p.font.size = Pt(40)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)

        # Add images in grid
        for idx, img_data in enumerate(all_images["DISTANT_LOCATION"][:6]):
            col = idx % 3
            row = idx // 3
            x = 0.3 + (col * 3.2)
            y = 1.1 + (row * 2.8)

            # Add image
            try:
                pic = slide.shapes.add_picture(img_data['path'], Inches(x), Inches(y), width=Inches(2.9), height=Inches(2.3))

                # Add caption
                caption_box = slide.shapes.add_textbox(Inches(x), Inches(y + 2.4), Inches(2.9), Inches(0.3))
                tf = caption_box.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = img_data['name']
                p.font.size = Pt(9)
                p.font.color.rgb = RGBColor(255, 255, 255)
                p.alignment = PP_ALIGN.CENTER
            except:
                pass

    # Slide 3: Bucharest & Urban
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(15, 20, 25)

    title_box = slide.shapes.add_textbox(Inches(0.3), Inches(0.3), Inches(9.4), Inches(0.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Bucharest & Urban Locations"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    bucharest_folders = ["STREETS", "UNIVERSITIES", "VARIOUS_LOCATION", "PARKS", "HI_CLASS_VILLA", "HOSPITALS", "BUCHAREST_AERIAL"]
    for idx, folder in enumerate(bucharest_folders[:6]):
        if folder in all_images and all_images[folder]:
            col = idx % 3
            row = idx // 3
            x = 0.3 + (col * 3.2)
            y = 1.1 + (row * 2.8)

            img_data = all_images[folder][0]
            try:
                pic = slide.shapes.add_picture(img_data['path'], Inches(x), Inches(y), width=Inches(2.9), height=Inches(2.3))

                caption_box = slide.shapes.add_textbox(Inches(x), Inches(y + 2.4), Inches(2.9), Inches(0.3))
                tf = caption_box.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = img_data['name']
                p.font.size = Pt(9)
                p.font.color.rgb = RGBColor(255, 255, 255)
                p.alignment = PP_ALIGN.CENTER
            except:
                pass

    # Slide 4: Special Facilities
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(15, 20, 25)

    title_box = slide.shapes.add_textbox(Inches(0.3), Inches(0.3), Inches(9.4), Inches(0.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Strategic & Special Facilities"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    special_folders = ["UNDERGROUND_COMPLEX", "HEADQUARTERS", "WEAPONS_DEPOT", "MOSSAD_HQ"]
    for idx, folder in enumerate(special_folders):
        if folder in all_images and all_images[folder]:
            col = idx % 2
            row = idx // 2
            x = 1.5 + (col * 3.5)
            y = 1.1 + (row * 2.8)

            img_data = all_images[folder][0]
            try:
                pic = slide.shapes.add_picture(img_data['path'], Inches(x), Inches(y), width=Inches(3.2), height=Inches(2.5))

                caption_box = slide.shapes.add_textbox(Inches(x), Inches(y + 2.6), Inches(3.2), Inches(0.3))
                tf = caption_box.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = img_data['name']
                p.font.size = Pt(10)
                p.font.color.rgb = RGBColor(255, 255, 255)
                p.alignment = PP_ALIGN.CENTER
            except:
                pass

    # Slide 5: Closing
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(15, 20, 25)

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(2))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PRODUCTION READY"
    p.font.size = Pt(80)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(1))
    tf = subtitle_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Comprehensive Location Portfolio for Ambitious International TV Production"
    p.font.size = Pt(18)
    p.font.color.rgb = RGBColor(155, 163, 170)
    p.alignment = PP_ALIGN.CENTER

    output_path = str(base_dir / "TEHERAN_PROFESSIONAL_WITH_IMAGES.pptx")
    prs.save(output_path)

    return output_path

# Main execution
print("Step 1: Creating image placeholders with gradients...")
all_images = download_images()

print("\nStep 2: Creating PowerPoint presentation...")
output_file = create_presentation_with_images(all_images)

print(f"\nSUCCESS! Presentation created: {output_file}")
print(f"Images folder: {images_dir}")
print(f"Total images created: {sum(len(imgs) for imgs in all_images.values())}")
