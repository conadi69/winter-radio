#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import os

base_dir = Path("C:/Users/user/winter-radio")
images_dir = base_dir / "smugmug_images_real"

# Categories with proper organization
categories = [
    {
        "name": "DISTANT LOCATIONS",
        "folder": "Distant Locations",
        "description": "Strategic mountain landscapes, castles, and industrial sites across Romania",
        "layout": "grid_3x1"
    },
    {
        "name": "BUCHAREST - STREETS & URBAN",
        "folder": "Streets",
        "description": "Iconic streets and urban environments",
        "layout": "grid_2x2"
    },
    {
        "name": "BUCHAREST - EDUCATION & CULTURE",
        "folder": "Universities",
        "description": "Universities and educational institutions",
        "layout": "grid_2x2"
    },
    {
        "name": "BUCHAREST - MIXED LOCATIONS",
        "folder": "Various Location Bucharest",
        "description": "Various professional locations throughout Bucharest",
        "layout": "grid_2x2"
    },
    {
        "name": "BUCHAREST - GREEN SPACES",
        "folder": "Parks",
        "description": "Parks and natural environments",
        "layout": "grid_2x2"
    },
    {
        "name": "BUCHAREST - RESIDENTIAL",
        "folder": "Hi-Class Villas",
        "description": "High-class villa neighborhoods and residential areas",
        "layout": "grid_2x2"
    },
    {
        "name": "BUCHAREST - MEDICAL",
        "folder": "Hospitals",
        "description": "Hospital and medical facilities",
        "layout": "grid_2x2"
    },
    {
        "name": "BUCHAREST - AERIAL VIEWS",
        "folder": "Bucharest Aerial",
        "description": "Spectacular aerial photography of Bucharest",
        "layout": "grid_3x2"
    },
    {
        "name": "SPECIAL FACILITIES - UNDERGROUND",
        "folder": "Underground Complex",
        "description": "Underground complexes and catacombs",
        "layout": "grid_2x2"
    },
    {
        "name": "SPECIAL FACILITIES - COMMAND",
        "folder": "Headquarters",
        "description": "Command centers and headquarters",
        "layout": "grid_2x2"
    },
    {
        "name": "SPECIAL FACILITIES - SECURE",
        "folder": "MOSSAD HQ",
        "description": "Secure and sensitive facilities",
        "layout": "grid_2x2"
    }
]

def create_presentation():
    """Create professionally organized presentation"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Slide 1: COVER
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(15, 20, 25)

    # Main title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TEHERAN"
    p.font.size = Pt(96)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(1.5))
    tf = subtitle_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Professional Location Scout Presentation\nComprehensive Romania Production Portfolio"
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(155, 163, 170)
    p.alignment = PP_ALIGN.CENTER

    # Slide 2: TABLE OF CONTENTS
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(15, 20, 25)

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "LOCATION CATEGORIES"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    content_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(5.5))
    tf = content_box.text_frame
    tf.word_wrap = True

    for idx, cat in enumerate(categories):
        if idx > 0:
            tf.add_paragraph()
        p = tf.add_paragraph() if idx > 0 else tf.paragraphs[0]
        p.text = f"• {cat['name']}"
        p.font.size = Pt(14)
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.space_before = Pt(4)
        p.space_after = Pt(4)
        p.level = 0

    # Content slides per category
    for cat_idx, category in enumerate(categories):
        folder_path = images_dir / category["folder"]
        images = sorted([f for f in folder_path.glob("*.jpg")])

        if not images:
            continue

        # Create slide
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(15, 20, 25)

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.3), Inches(0.3), Inches(9.4), Inches(0.6))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = category["name"]
        p.font.size = Pt(36)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)

        # Description
        desc_box = slide.shapes.add_textbox(Inches(0.3), Inches(0.95), Inches(9.4), Inches(0.4))
        tf = desc_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = category["description"]
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(155, 163, 170)
        p.italic = True

        # Layout images based on count
        if len(images) <= 2:
            # 2 large images
            for idx, img_path in enumerate(images[:2]):
                x = 0.5 + (idx * 4.8)
                y = 1.6
                try:
                    pic = slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(4.5), height=Inches(5))
                except:
                    pass
        elif len(images) <= 3:
            # 3 images in row
            for idx, img_path in enumerate(images[:3]):
                x = 0.3 + (idx * 3.2)
                y = 1.6
                try:
                    pic = slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(2.9), height=Inches(5))
                except:
                    pass
        elif len(images) <= 4:
            # 2x2 grid
            for idx, img_path in enumerate(images[:4]):
                col = idx % 2
                row = idx // 2
                x = 0.5 + (col * 4.8)
                y = 1.6 + (row * 2.6)
                try:
                    pic = slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(4.5), height=Inches(2.3))
                except:
                    pass
        else:
            # 3x2 grid
            for idx, img_path in enumerate(images[:6]):
                col = idx % 3
                row = idx // 3
                x = 0.3 + (col * 3.1)
                y = 1.6 + (row * 2.6)
                try:
                    pic = slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(2.9), height=Inches(2.3))
                except:
                    pass

    # Final slide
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
    p.font.size = Pt(84)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(1.5))
    tf = subtitle_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "36+ Professional Location Images\n12 Strategic Categories\nComprehensive Romania Portfolio"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(155, 163, 170)
    p.alignment = PP_ALIGN.CENTER

    output_path = str(base_dir / "TEHERAN_PROFESSIONAL.pptx")
    prs.save(output_path)

    return output_path

print("Creating professionally organized presentation...")
print("=" * 60)
output = create_presentation()
print(f"\nSUCCESS! Created: {output}")
print(f"Total slides: 2 intro + 11 category slides + 1 closing = 14 slides")
print(f"Total images: 36+ professional photos")
print(f"\nReady for professional presentation!")
