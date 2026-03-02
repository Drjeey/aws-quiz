#!/usr/bin/env python3
import subprocess, os

svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="80" fill="#0a0c10"/>
  <rect x="1" y="1" width="510" height="510" rx="79" fill="none" stroke="#1e2840" stroke-width="2"/>
  <!-- Grid lines -->
  <line x1="0" y1="128" x2="512" y2="128" stroke="#00d4ff" stroke-width="0.5" opacity="0.15"/>
  <line x1="0" y1="256" x2="512" y2="256" stroke="#00d4ff" stroke-width="0.5" opacity="0.15"/>
  <line x1="0" y1="384" x2="512" y2="384" stroke="#00d4ff" stroke-width="0.5" opacity="0.15"/>
  <line x1="128" y1="0" x2="128" y2="512" stroke="#00d4ff" stroke-width="0.5" opacity="0.15"/>
  <line x1="256" y1="0" x2="256" y2="512" stroke="#00d4ff" stroke-width="0.5" opacity="0.15"/>
  <line x1="384" y1="0" x2="384" y2="512" stroke="#00d4ff" stroke-width="0.5" opacity="0.15"/>
  <!-- AWS cloud shape simplified -->
  <text x="256" y="210" font-family="monospace" font-weight="900" font-size="120" fill="#ff6b35" text-anchor="middle">AWS</text>
  <text x="256" y="330" font-family="monospace" font-weight="700" font-size="52" fill="#00d4ff" text-anchor="middle">QUIZ</text>
  <!-- Accent line -->
  <rect x="156" y="350" width="200" height="3" rx="2" fill="#ff6b35"/>
</svg>'''

sizes = [72, 96, 128, 144, 152, 192, 384, 512]

with open('/home/claude/aws-quiz-pwa/icons/icon.svg', 'w') as f:
    f.write(svg)

# Use cairosvg or rsvg-convert if available, otherwise just copy svg
try:
    import cairosvg
    for size in sizes:
        cairosvg.svg2png(bytestring=svg.encode(), write_to=f'/home/claude/aws-quiz-pwa/icons/icon-{size}x{size}.png', output_width=size, output_height=size)
    print("Icons generated with cairosvg")
except ImportError:
    # Fallback: create simple colored PNGs using PIL
    try:
        from PIL import Image, ImageDraw, ImageFont
        import io
        for size in sizes:
            img = Image.new('RGBA', (size, size), (10, 12, 16, 255))
            draw = ImageDraw.Draw(img)
            # rounded rect simulation - just draw dark bg
            r = int(size * 0.15)
            draw.rounded_rectangle([0,0,size-1,size-1], radius=r, fill=(10,12,16,255), outline=(30,40,64,255), width=max(1, size//100))
            # Orange accent bar at top
            draw.rectangle([size//6, size//8, size*5//6, size//8 + max(2, size//40)], fill=(255,107,53,255))
            # Text "AWS"
            text_y = size * 3 // 8
            bar_h = max(2, size//20)
            draw.rectangle([size//4, text_y, size*3//4, text_y+bar_h], fill=(255,107,53,255))
            draw.rectangle([size//4, text_y+bar_h*2, size*3//4, text_y+bar_h*3], fill=(0,212,255,255))
            draw.rectangle([size//4, text_y+bar_h*5, size*3//4, text_y+bar_h*6], fill=(0,212,255,255))
            img.save(f'/home/claude/aws-quiz-pwa/icons/icon-{size}x{size}.png')
        print("Icons generated with PIL")
    except ImportError:
        # Minimal fallback - copy svg for all sizes
        import shutil
        for size in sizes:
            shutil.copy('/home/claude/aws-quiz-pwa/icons/icon.svg', f'/home/claude/aws-quiz-pwa/icons/icon-{size}x{size}.png')
        print("Fallback: using SVG copies")

