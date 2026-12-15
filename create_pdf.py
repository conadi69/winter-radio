#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.pdfgen import canvas
import io

# Create PDF
pdf_path = "C:/Users/user/winter-radio/TEHERAN_DISTANT_LOCATIONS.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=landscape(A4), topMargin=0.5*inch, bottomMargin=0.5*inch)

# Styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=36,
    textColor=colors.HexColor('#ffffff'),
    spaceAfter=12,
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
)

location_style = ParagraphStyle(
    'Location',
    parent=styles['Normal'],
    fontSize=14,
    textColor=colors.HexColor('#ffffff'),
    alignment=TA_CENTER,
    fontName='Helvetica-Bold',
    spaceAfter=6
)

desc_style = ParagraphStyle(
    'Description',
    parent=styles['Normal'],
    fontSize=10,
    textColor=colors.HexColor('#d8dce0'),
    alignment=TA_CENTER,
    fontName='Helvetica'
)

# Content
story = []

# Title slide
title_data = [[Paragraph("TEHERAN", ParagraphStyle(
    'Title',
    parent=styles['Heading1'],
    fontSize=72,
    textColor=colors.HexColor('#ffffff'),
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
))]]

title_table = Table(title_data, colWidths=[8*inch])
title_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#0f1419')),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('HEIGHT', (0, 0), (-1, -1), 7*inch),
]))
story.append(title_table)

subtitle = Paragraph("Distant Locations - Production Scout", ParagraphStyle(
    'Subtitle',
    parent=styles['Normal'],
    fontSize=20,
    textColor=colors.HexColor('#9ba3aa'),
    alignment=TA_CENTER,
    fontName='Helvetica'
))
story.append(subtitle)
story.append(PageBreak())

# Location data
locations = [
    {
        'name': 'Macinului Landscape',
        'region': 'Carpathian Region',
        'type': 'Mountain Landscape',
        'features': 'Scenic mountain views, forests, natural setting'
    },
    {
        'name': 'Catacombs Brasov',
        'region': 'Brașov',
        'type': 'Underground Structure',
        'features': 'Historical catacombs, underground passages'
    },
    {
        'name': 'ALEXENI AIRBASE',
        'region': 'Giurgiu',
        'type': 'Military Facility',
        'features': 'Airfield, strategic location, infrastructure'
    },
    {
        'name': 'Sitorman Quarry Constanta',
        'region': 'Constanța',
        'type': 'Industrial Site',
        'features': 'Quarry, mining operations, industrial landscape'
    },
    {
        'name': 'HUNIAZILOR CASTLE HUNEDOARA',
        'region': 'Hunedoara',
        'type': 'Historical Castle',
        'features': 'Medieval fortress, architectural landmark'
    },
    {
        'name': 'Aerodrom CLINCENI',
        'region': 'Ilfov',
        'type': 'Aerodrome',
        'features': 'Airfield, aviation facility, strategic location'
    },
    {
        'name': 'ENISALA BABADAG',
        'region': 'Tulcea',
        'type': 'Historical Site',
        'features': 'Fortress ruins, Danube delta region'
    },
    {
        'name': 'ROVINARI',
        'region': 'Gorj',
        'type': 'Industrial Town',
        'features': 'Mining operations, industrial infrastructure'
    }
]

# Add location cards
for i, loc in enumerate(locations):
    # Location name
    name_para = Paragraph(f"<b>{loc['name']}</b>", location_style)

    # Details table
    details_data = [
        [
            Paragraph(f"<b>Region:</b> {loc['region']}", desc_style),
            Paragraph(f"<b>Type:</b> {loc['type']}", desc_style)
        ],
        [
            Paragraph(f"<b>Features:</b> {loc['features']}", desc_style),
            ''
        ]
    ]

    details_table = Table(details_data, colWidths=[3.5*inch, 3.5*inch])
    details_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#1a1d24')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#d8dce0')),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BORDER', (0, 0), (-1, -1), 1),
        ('BORDERCOLOR', (0, 0), (-1, -1), colors.HexColor('#4a5568')),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#4a5568')),
    ]))

    # Location box
    location_data = [[name_para], [details_table]]
    location_table = Table(location_data, colWidths=[7*inch])
    location_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#0f1419')),
        ('BORDER', (0, 0), (-1, -1), 2),
        ('BORDERCOLOR', (0, 0), (-1, -1), colors.HexColor('#6b7f9e')),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ]))

    story.append(location_table)

    if i < len(locations) - 1:
        story.append(Spacer(1, 0.3*inch))

    # Page break every 2 locations
    if (i + 1) % 2 == 0 and i < len(locations) - 1:
        story.append(PageBreak())

# Build PDF
doc.build(story)

print(f"PDF created: {pdf_path}")
