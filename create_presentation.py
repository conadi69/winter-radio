#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# Create presentation
prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)

def add_title_slide(prs, title, subtitle):
    """Add title slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(15, 20, 25)  # Dark background

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(72)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(1))
    subtitle_frame = subtitle_box.text_frame
    p = subtitle_frame.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(28)
    p.font.color.rgb = RGBColor(155, 163, 170)
    p.alignment = PP_ALIGN.CENTER

def add_content_slide(prs, title, locations_data):
    """Add content slide with location grid"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(15, 20, 25)

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    # Locations in grid
    colors = [
        (45, 74, 63),    # Green
        (65, 105, 125),  # Blue
        (120, 85, 50),   # Brown
        (85, 100, 120),  # Gray-blue
    ]

    y_start = 1.3
    x_positions = [0.5, 5.3]
    for idx, loc in enumerate(locations_data):
        col = idx % 2
        row = idx // 2
        x = x_positions[col]
        y = y_start + (row * 2.8)

        # Background box
        shape = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(4.3), Inches(2.4))
        shape.fill.solid()
        rgb = colors[idx % len(colors)]
        shape.fill.fore_color.rgb = RGBColor(*rgb)
        shape.line.color.rgb = RGBColor(107, 127, 158)
        shape.line.width = Pt(2)

        # Location name
        text_frame = shape.text_frame
        text_frame.word_wrap = True
        text_frame.margin_bottom = Inches(0.1)
        text_frame.margin_left = Inches(0.2)
        text_frame.margin_right = Inches(0.2)

        p = text_frame.paragraphs[0]
        p.text = loc['name']
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER

        # Details
        p = text_frame.add_paragraph()
        p.text = f"{loc['region']}"
        p.font.size = Pt(11)
        p.font.color.rgb = RGBColor(216, 220, 224)
        p.alignment = PP_ALIGN.CENTER
        p.space_before = Pt(6)

        p = text_frame.add_paragraph()
        p.text = f"{loc['type']}"
        p.font.size = Pt(10)
        p.font.color.rgb = RGBColor(155, 163, 170)
        p.alignment = PP_ALIGN.CENTER

# Slide 1: Cover
add_title_slide(prs, "TEHERAN", "Professional Location Scout Presentation")

# Slide 2: Distant Locations
distant_locs = [
    {'name': 'Macinului Landscape', 'region': 'Carpathians', 'type': 'Mountain Landscape'},
    {'name': 'Catacombs Brasov', 'region': 'Brașov', 'type': 'Underground Structure'},
    {'name': 'ALEXENI AIRBASE', 'region': 'Giurgiu', 'type': 'Military Facility'},
    {'name': 'Sitorman Quarry', 'region': 'Constanța', 'type': 'Industrial Site'},
]
add_content_slide(prs, "Distant Locations (Part 1)", distant_locs)

# Slide 3: Distant Locations cont.
distant_locs_2 = [
    {'name': 'Huniazilor Castle', 'region': 'Hunedoara', 'type': 'Historical Castle'},
    {'name': 'Aerodrom CLINCENI', 'region': 'Ilfov', 'type': 'Aerodrome'},
    {'name': 'Enisala Babadag', 'region': 'Tulcea', 'type': 'Historical Site'},
    {'name': 'Rovinari', 'region': 'Gorj', 'type': 'Industrial Town'},
]
add_content_slide(prs, "Distant Locations (Part 2)", distant_locs_2)

# Slide 4: Bucharest Locations
bucharest_locs = [
    {'name': 'Streets', 'region': 'Bucharest', 'type': 'Urban Environment'},
    {'name': 'Universities', 'region': 'Bucharest', 'type': 'Educational'},
    {'name': 'Various Locations', 'region': 'Bucharest', 'type': 'Mixed'},
    {'name': 'Parks', 'region': 'Bucharest', 'type': 'Green Spaces'},
]
add_content_slide(prs, "Bucharest & Urban (Part 1)", bucharest_locs)

# Slide 5: Bucharest cont.
bucharest_locs_2 = [
    {'name': 'Hi-Class Villas', 'region': 'Bucharest', 'type': 'Residential'},
    {'name': 'Hospitals', 'region': 'Bucharest', 'type': 'Medical'},
    {'name': 'Bucharest Aerial', 'region': 'Bucharest', 'type': 'Aerial Views'},
]
add_content_slide(prs, "Bucharest & Urban (Part 2)", bucharest_locs_2)

# Slide 6: Special Facilities
special_locs = [
    {'name': 'Underground Complex', 'region': 'Bucharest', 'type': 'Catacombs'},
    {'name': 'Headquarters', 'region': 'Bucharest', 'type': 'Command Center'},
    {'name': 'Weapons Depot', 'region': 'Bucharest', 'type': 'Military'},
    {'name': 'MOSSAD HQ', 'region': 'Bucharest', 'type': 'Secret Facility'},
]
add_content_slide(prs, "Strategic & Special Facilities", special_locs)

# Slide 7: Closing
slide = prs.slides.add_slide(prs.slide_layouts[6])
background = slide.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = RGBColor(15, 20, 25)

title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(2))
title_frame = title_box.text_frame
title_frame.word_wrap = True
p = title_frame.paragraphs[0]
p.text = "PRODUCTION READY"
p.font.size = Pt(80)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 255, 255)
p.alignment = PP_ALIGN.CENTER

subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(1))
subtitle_frame = subtitle_box.text_frame
p = subtitle_frame.paragraphs[0]
p.text = "Comprehensive Location Portfolio for Ambitious TV Production"
p.font.size = Pt(20)
p.font.color.rgb = RGBColor(155, 163, 170)
p.alignment = PP_ALIGN.CENTER

# Save
output_path = "C:/Users/user/winter-radio/TEHERAN_PRESENTATION.pptx"
prs.save(output_path)

print(f"PowerPoint created: {output_path}")
print(f"Total slides: {len(prs.slides)}")
