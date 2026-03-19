import os
import datetime

# 1. TOOLS SECTION (Manual Web Links)
market_platforms = [
    {"name": "Trading View", "desc": "Technical Charts", "tag": "Web", "type": "external", "link": "https://tradingview.com"},
    {"name": "Denomination Calculator", "desc": "INR Denomination calculator", "tag": "Web", "type": "external", "link": "https://rupicallculator.netlify.app/"},
    {"name": "Cutout Pro", "desc": "AI Image Enhancer & Upscaler", "tag": "Web", "type": "external", "link": "https://www.cutout.pro/photo-enhancer-sharpener-upscaler"},
    {"name": "Picsart", "desc": "AI Image Enhancer", "tag": "Web", "type": "external", "link": "https://picsart.com/ai-image-enhancer/"},
    {"name": "Remove BG", "desc": "Remove Image Background", "tag": "Web", "type": "external", "link": "https://www.remove.bg/"},
    {"name": "Watermark Remover", "desc": "Online AI Remover", "tag": "Web", "type": "external", "link": "https://www.watermarkremover.io/"},
    {"name": "Area Calculator", "desc": "Land Area Calculation Tool", "tag": "Web", "type": "external", "link": "https://landareaconvert.netlify.app/"},
    {"name": "Image Compressor", "desc": "Resize & Compress Images", "tag": "Web", "type": "external", "link": "https://www.iloveimg.com/resize-image"},
    {"name": "Image Resizer", "desc": "Resize Image Online", "tag": "Web", "type": "external", "link": "https://imageresizer.com/"},
    {"name": "PDF Compressor", "desc": "Compress PDF Files", "tag": "Web", "type": "external", "link": "https://www.ilovepdf.com/compress_pdf"}
]

def get_file_info(extension):
    mapping = {
        '.pdf': ('pdf', 'Form'),
        '.docx': ('word', 'Word'),
        '.doc': ('word', 'Word'),
        '.jpg': ('image', 'JPEG'),
        '.jpeg': ('image', 'JPEG'),
        '.png': ('image', 'PNG'),
    }
    return mapping.get(extension.lower(), ('external', 'File'))

def scan_files():
    form_items = []
    project_items = []
    
    # SCAN FORMS (Documents & Images)
    for folder in ['documents', 'images']:
        if os.path.exists(folder):
            for filename in os.listdir(folder):
                filepath = os.path.join(folder, filename)
                if os.path.isfile(filepath):
                    mtime = os.path.getmtime(filepath)
                    date_str = datetime.datetime.fromtimestamp(mtime).strftime('%b %d')
                    name, ext = os.path.splitext(filename)
                    file_type, tag = get_file_info(ext)
                    form_items.append({
                        "name": name.replace('_', ' ').title(),
                        "desc": f"Added: {date_str}",
                        "tag": tag, "type": file_type, "link": filepath.replace('\\', '/'), "time": mtime
                    })

    # SCAN PROJECTS (Individual Files & Folders)
    if os.path.exists('projects'):
        for item in os.listdir('projects'):
            p_path = os.path.join('projects', item)
            if os.path.isfile(p_path) and item.lower().endswith('.html'):
                mtime = os.path.getmtime(p_path)
                name, ext = os.path.splitext(item)
                project_items.append({
                    "name": name.replace('_', ' ').title(),
                    "desc": "Web Tool",
                    "tag": "Project", "type": "project", "link": f"projects/{item}".replace('\\', '/'), "time": mtime
                })
            elif os.path.isdir(p_path):
                html_files = [f for f in os.listdir(p_path) if f.lower().endswith('.html')]
                if html_files:
                    target = 'index.html' if 'index.html' in html_files else html_files[0]
                    mtime = os.path.getmtime(p_path)
                    project_items.append({
                        "name": item.replace('_', ' ').title(),
                        "desc": "Local Project",
                        "tag": "Project", "type": "project", "link": f"projects/{item}/{target}".replace('\\', '/'), "time": mtime
                    })
    
    # --- UPDATED SORTING LOGIC ---
    # Sort Forms Alphabetically (A to Z)
    form_items.sort(key=lambda x: x['name'].lower()) 
    
    # Sort Projects by Date (Newest First)
    project_items.sort(key=lambda x: x['time'], reverse=True)
    
    return form_items, project_items

def generate_card(item):
    return f'''
    <a href="{item['link']}" target="_blank" class="service-card">
        <div class="icon-box">{item['name'][0]}</div>
        <div class="info">
            <div class="title">{item['name']}</div>
            <div class="description">{item['desc']}</div>
            <div class="tag tag-{item['type']}">{item['tag']}</div>
        </div>
    </a>'''

def build():
    if not os.path.exists("template.html"):
        print("❌ Error: template.html missing!")
        return
    forms, projects = scan_files()
    with open("template.html", "r", encoding="utf-8") as f:
        content = f.read()
    content = content.replace("{{MARKET_ITEMS}}", "".join([generate_card(i) for i in market_platforms]))
    content = content.replace("{{RESOURCE_ITEMS}}", "".join([generate_card(i) for i in forms]))
    content = content.replace("{{PROJECT_ITEMS}}", "".join([generate_card(i) for i in projects]))
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ Success! Forms sorted A-Z. Projects sorted by Date.")

if __name__ == "__main__":
    build()