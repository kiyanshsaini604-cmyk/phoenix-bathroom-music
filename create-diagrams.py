from PIL import Image, ImageDraw, ImageFont
import numpy as np
import os

output_dir = 'assets'

def create_schematic():
    """Create a schematic block diagram with content touching all 4 edges."""
    w, h = 1392, 752
    img = Image.new('RGB', (w, h), 'white')
    draw = ImageDraw.Draw(img)

    # Dark header bar spanning full width at top
    draw.rectangle([0, 0, w, 55], fill='#1a1a2e')
    try:
        title_font = ImageFont.truetype('arial.ttf', 28)
    except Exception:
        title_font = ImageFont.load_default()
    title = 'Phoenix Bathroom Music - System Block Diagram'
    tw = draw.textlength(title, font=title_font)
    draw.text((w//2 - tw//2, 10), title, fill='white', font=title_font)

    # Dark footer bar spanning full width at bottom
    draw.rectangle([0, h-30, w, h], fill='#1a1a2e')
    footer = 'Signal flow: microphone -> preamp -> processor -> display/amp/speaker + power inlet'
    fw = draw.textlength(footer, font=title_font)
    draw.text((w//2 - fw//2, h-22), footer, fill='#aaa', font=title_font)

    # Left vertical bar (dark, full height, between header and footer)
    draw.rectangle([0, 55, 15, h-30], fill='#2c3e50')
    draw.text((22, h//2 - 40), 'SYSTEM', fill='#2c3e50', font=title_font)

    # Right vertical bar
    draw.rectangle([w-15, 55, w, h-30], fill='#2c3e50')
    draw.text((w-130, h//2 - 40), 'DIAGRAM', fill='#2c3e50', font=title_font)

    # Component blocks filling the interior
    block_w, block_h = 200, 90
    blocks = [
        ('Microphone\n(with acoustic\nmembrane)', 40, 100, '#e8f4fd'),
        ('Mic Preamp\n& ADC', 300, 100, '#d4edda'),
        ('Voice\nProcessor\n(Vosk)', 560, 100, '#fff3cd'),
        ('Compute\nBoard\n(Pi Zero 2W)', 820, 100, '#f8d7da'),
        ('Display\n(SPI LCD)', 1080, 100, '#d1ecf1'),
        ('Audio Amp\n& Speaker', 40, 260, '#e2e3e5'),
        ('Power Inlet\n(panel-mount\nsealed)', 300, 260, '#ffffd6'),
        ('Speaker\nOutput', 560, 260, '#cce5ff'),
        ('User\nInterface\n(touch)', 820, 260, '#d4edda'),
        ('Network\n(WiFi)', 1080, 260, '#f8d7da'),
    ]

    # Connection arrows
    connections = [
        # Top row
        (240, 145, 300, 145),
        (500, 145, 560, 145),
        (760, 145, 820, 145),
        (1020, 145, 1080, 145),
        # Bottom row
        (240, 305, 300, 305),
        (500, 305, 560, 305),
        (760, 305, 820, 305),
        (1020, 305, 1080, 305),
        # Vertical
        (140, 190, 140, 260),
        (400, 190, 400, 260),
        (660, 190, 660, 260),
        (920, 190, 920, 260),
        (1140, 190, 1140, 260),
        # Cross
        (820, 145, 300, 260),   # compute -> power (back arc)
        (1080, 145, 560, 260),  # display -> amp
    ]

    for x1, y1, x2, y2 in connections:
        # For arc connections, use a curved path
        if abs(x2-x1) > abs(y2-y1) and y1 < y2:
            # Arc going down and back
            midx = (x1 + x2) // 2
            midy = (y1 + y2) // 2 + 80
            draw.line([(x1, y1), (midx, midy)], fill='#333333', width=2)
            draw.line([(midx, midy), (x2, y2)], fill='#333333', width=2)
        else:
            draw.line([(x1, y1), (x2, y2)], fill='#333333', width=3)
            angle = np.arctan2(y2-y1, x2-x1)
            ax = x2 - 12*np.cos(angle)
            ay = y2 - 12*np.sin(angle)
            draw.polygon([
                (x2, y2),
                (ax + 7*np.sin(angle), ay - 7*np.cos(angle)),
                (ax - 7*np.sin(angle), ay + 7*np.cos(angle))
            ], fill='#333333')

    # Draw blocks
    for (text, x, y, color) in blocks:
        bx = x
        by = y
        bw = block_w
        bh = block_h
        draw.rectangle([bx, by, bx+bw, by+bh], fill=color, outline='#333333', width=2)
        lines = text.split('\n')
        for i, line in enumerate(lines):
            tw = draw.textlength(line, font=None)
            draw.text((bx + (bw-tw)//2, by + (bh-len(lines)*22)//2 + i*22), line, fill='#1a1a1a')

    # Signal labels
    sig_labels = [
        (270, 135, 'audio'),
        (530, 135, 'digital'),
        (790, 135, 'I2S/SPI'),
        (1050, 135, 'display'),
        (140, 225, 'power'),
        (400, 225, 'I2S'),
        (920, 225, 'SPI'),
        (1140, 225, 'network'),
    ]
    for x, y, label in sig_labels:
        draw.text((x, y), label, fill='#555555')

    # Decorative corner marks to ensure edge content
    corner_size = 20
    draw.rectangle([0, h-20, corner_size, h], fill='#333333')  # bottom-left
    draw.rectangle([w-corner_size, h-20, w, h], fill='#333333')  # bottom-right
    draw.rectangle([0, 35, 8, 55], fill='#333333')  # top-left accent
    draw.rectangle([w-8, 35, w, 55], fill='#333333')  # top-right accent

    img.save(f'{output_dir}/schematic.png', 'PNG', optimize=True)
    print(f'schematic.png: {w}x{h} saved')


def create_audio_flow():
    """Create an audio signal flow diagram with content touching all 4 edges."""
    w, h = 1392, 752
    img = Image.new('RGB', (w, h), 'white')
    draw = ImageDraw.Draw(img)

    # Header bar - full width at top
    draw.rectangle([0, 0, w, 55], fill='#2c3e50')
    try:
        title_font = ImageFont.truetype('arial.ttf', 28)
    except Exception:
        title_font = ImageFont.load_default()
    title = 'Audio Signal Path: Microphone Capture to Speaker Playback'
    tw = draw.textlength(title, font=title_font)
    draw.text((w//2 - tw//2, 10), title, fill='white', font=title_font)

    # Footer bar - full width at bottom
    draw.rectangle([0, h-30, w, h], fill='#2c3e50')
    footer = 'Audio path: analog -> digital PCM -> network -> audio stream -> speaker'
    fw = draw.textlength(footer, font=title_font)
    draw.text((w//2 - fw//2, h-22), footer, fill='#aaa', font=title_font)

    # Left edge: signal type legend (vertical text on left side)
    draw.rectangle([0, 55, 30, h-30], fill='#34495e')
    draw.text((6, h//2 - 60), 'SIGNAL\nTYPES', fill='#ecf0f1', font=title_font)

    # Right edge: status indicator
    draw.rectangle([w-30, 55, w, h-30], fill='#34495e')
    draw.text((w-120, h//2 - 20), 'AUDIO\nPATH', fill='#ecf0f1', font=title_font)

    # Main flow: 7 stage boxes in a row, touching top and bottom interior
    stage_w, stage_h = 170, 130
    stages = [
        ('1. MIC\nCAPTURE\nMEMS mic\n16kHz mono', 30, 80, '#cce5ff'),
        ('2. ACOUSTIC\nMEMBRANE\nWaterproof\nvent cover', 230, 80, '#b7d7be'),
        ('3. PREAMP\n+ ADC\nGain stage\n16-bit PCM', 430, 80, '#fff3cd'),
        ('4. VOICE\nRECOGNITION\nVosk offline\nspeech-to-text', 630, 80, '#f8d7da'),
        ('5. INTENT\nPARSING\nExtract song\n& artist', 830, 80, '#d4edda'),
        ('6. MUSIC\nSERVER\nREQUEST\nNetwork call\nto Airsonic', 1030, 80, '#e2e3e5'),
        ('7. AUDIO\nSTREAM\nBACK\nServer resp.\naudio data', 1230, 80, '#cce5ff'),
    ]

    # Horizontal main signal path (full width, between header and stages)
    draw.line([(20, 65), (1370, 65)], fill='#333333', width=3)
    for x in [150, 350, 550, 750, 950, 1150]:
        draw.polygon([(x+12, 65), (x, 60), (x, 70)], fill='#555555')

    # Stage boxes
    for (text, x, y, color) in stages:
        draw.rectangle([x, y, x+stage_w, y+stage_h], fill=color, outline='#333333', width=2)
        lines = text.split('\n')
        for i, line in enumerate(lines):
            tw = draw.textlength(line, font=None)
            draw.text((x + (stage_w-tw)//2, y + (stage_h-len(lines)*16)//2 + i*16), line, fill='#1a1a1a')
        # Connector from main path to box
        draw.line([(x + stage_w//2, 65), (x + stage_w//2, y)], fill='#666666', width=2)
        draw.ellipse([x + stage_w//2 - 4, y - 4, x + stage_w//2 + 4, y + 4], fill='#333333')

    # Bottom section: flow description panel filling remaining space
    desc_y = 230
    draw.rectangle([30, desc_y, w-30, h-30], fill='#f8f9fa', outline='#cccccc', width=1)
    draw.text((50, desc_y + 10), 'Signal Flow Details:', fill='#2c3e50', font=title_font)

    flow_items = [
        '1. MEMS microphone captures sound pressure waves from voice',
        '2. Acoustic membrane filters water while passing audio frequencies',
        '3. Preamp amplifies mic signal, ADC digitizes to 16-bit PCM at 16kHz',
        '4. Vosk runs offline speech recognition on Pi Zero 2W (no cloud needed)',
        '5. Intent parser extracts song title and artist from "play X by Y" patterns',
        '6. HTTP request sent to Airsonic-Advanced music server over WiFi',
        '7. Server streams audio back over network to device',
        '8. Device decodes stream and plays through speaker amplifier',
    ]
    for i, item in enumerate(flow_items):
        draw.text((50, desc_y + 45 + i*22), item, fill='#444444')

    # Decorative corner marks
    cs = 15
    draw.rectangle([0, h-15, cs, h], fill='#333333')
    draw.rectangle([w-cs, h-15, w, h], fill='#333333')

    img.save(f'{output_dir}/audio-flow.png', 'PNG', optimize=True)
    print(f'audio-flow.png: {w}x{h} saved')


def create_voice_map():
    """Create a voice recognition pipeline diagram with content touching all 4 edges."""
    w, h = 1392, 752
    img = Image.new('RGB', (w, h), 'white')
    draw = ImageDraw.Draw(img)

    # Header bar
    draw.rectangle([0, 0, w, 55], fill='#1a1a2e')
    try:
        title_font = ImageFont.truetype('arial.ttf', 28)
    except Exception:
        title_font = ImageFont.load_default()
    title = 'Voice Recognition Pipeline - Wake Word to Track Selection'
    tw = draw.textlength(title, font=title_font)
    draw.text((w//2 - tw//2, 10), title, fill='white', font=title_font)

    # Footer bar
    draw.rectangle([0, h-30, w, h], fill='#1a1a2e')
    footer = 'Pipeline: wake word -> capture -> preprocess -> Vosk -> parse -> match -> play'
    fw = draw.textlength(footer, font=title_font)
    draw.text((w//2 - fw//2, h-22), footer, fill='#aaa', font=title_font)

    # Left and right edge bars
    draw.rectangle([0, 55, 15, h-30], fill='#2c3e50')
    draw.text((22, h//2 - 30), 'VOICE\nPIPELINE', fill='#2c3e50', font=title_font)
    draw.rectangle([w-15, 55, w, h-30], fill='#2c3e50')
    draw.text((w-100, h//2 - 30), 'MUSIC\nSYSTEM', fill='#2c3e50', font=title_font)

    # Pipeline stages in a 2-row x 4-column grid
    stage_w, stage_h = 300, 110
    top_stages = [
        ('1. WAKE WORD\nDETECTION\n"Hey Phoenix"\nDNN on Pi Zero\nLightweight model', 30, 80, '#cce5ff'),
        ('2. COMMAND\nCAPTURE\nRecord phrase\n5-second\ntimeout', 370, 80, '#d4edda'),
        ('3. PREPROCESS\nNOISE REDUCTION\nFilter & normalize\n16kHz mono PCM\nVoice activity detect', 710, 80, '#fff3cd'),
        ('4. VOSK\nRECOGNITION\nOffline speech-to-text\nSmall vocabulary\nTuned for music\nrequests', 1050, 80, '#f8d7da'),
    ]

    bot_stages = [
        ('5. INTENT\nPARSING\nExtract song title\n& artist name\nRegex + keyword\nmatching', 30, 250, '#d1ecf1'),
        ('6. LIBRARY\nMATCH\nSearch local\nmusic catalog\nFind track ID\nby title/artist', 370, 250, '#e2e3e5'),
        ('7. PLAYBACK\nTRIGGER\nSend track URL\nto music player\nStart streaming\nfrom server', 710, 250, '#cce5ff'),
        ('8. AUDIO\nOUTPUT\nDecode stream\nAmplify signal\nPlay through\nspeaker', 1050, 250, '#d4edda'),
    ]

    # Draw top stages
    for (text, x, y, color) in top_stages:
        draw.rectangle([x, y, x+stage_w, y+stage_h], fill=color, outline='#333333', width=2)
        lines = text.split('\n')
        for i, line in enumerate(lines):
            tw = draw.textlength(line, font=None)
            draw.text((x + (stage_w-tw)//2, y + (stage_h-len(lines)*16)//2 + i*16), line, fill='#1a1a1a')

    # Draw bottom stages
    for (text, x, y, color) in bot_stages:
        draw.rectangle([x, y, x+stage_w, y+stage_h], fill=color, outline='#333333', width=2)
        lines = text.split('\n')
        for i, line in enumerate(lines):
            tw = draw.textlength(line, font=None)
            draw.text((x + (stage_w-tw)//2, y + (stage_h-len(lines)*16)//2 + i*16), line, fill='#1a1a1a')

    # Arrows: top row left-to-right
    top_arrows = [
        (330, 135, 370, 135),
        (670, 135, 710, 135),
        (1010, 135, 1050, 135),
    ]
    for x1, y1, x2, y2 in top_arrows:
        draw.line([(x1, y1), (x2, y2)], fill='#333333', width=3)
        draw.polygon([(x2, y2), (x2-10, y2-6), (x2-10, y2+6)], fill='#333333')

    # Arrow from top-right down to bottom-right
    draw.line([(1200, 190), (1200, 250)], fill='#333333', width=3)
    draw.polygon([(1200, 250), (1194, 242), (1206, 242)], fill='#333333')

    # Bottom row left-to-right
    bot_arrows = [
        (330, 305, 370, 305),
        (670, 305, 710, 305),
        (1010, 305, 1050, 305),
    ]
    for x1, y1, x2, y2 in bot_arrows:
        draw.line([(x1, y1), (x2, y2)], fill='#333333', width=3)
        draw.polygon([(x2, y2), (x2-10, y2-6), (x2-10, y2+6)], fill='#333333')

    # Cross arrows from recognition to parsing stages
    draw.line([(1200, 190), (180, 250)], fill='#555555', width=2)
    draw.polygon([(180, 250), (186, 244), (174, 244)], fill='#555555')

    # Input/output labels on edges
    draw.text((60, 490), 'VOICE INPUT', fill='#1a1a2e')
    draw.text((w-120, 490), 'MUSIC OUTPUT', fill='#1a1a2e')

    # Bottom info bar
    draw.rectangle([15, h-30, w-15, h-10], fill='#f8f9fa', outline='#cccccc', width=1)
    draw.text((30, h-27), 'All processing runs offline on Pi Zero 2W  |  Vosk model: small English vocabulary  |  Music server: Airsonic-Advanced (Subsonic API)',
              fill='#555555')

    # Corner marks for edge content
    cs = 12
    draw.rectangle([0, h-12, cs, h], fill='#333333')
    draw.rectangle([w-cs, h-12, w, h], fill='#333333')

    img.save(f'{output_dir}/voice-map.png', 'PNG', optimize=True)
    print(f'voice-map.png: {w}x{h} saved')


if __name__ == '__main__':
    create_schematic()
    create_audio_flow()
    create_voice_map()
    print('Done - all 3 diagrams now have content touching all 4 edges')
