import os
import sys
import datetime
import configparser

# Ensure UTF-8 output in Windows consoles
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# 1. FIXED TOOLS (Manual links in the script)
market_platforms = [
    {"name": "Trading View", "desc": "Technical Charts", "tag": "Web", "type": "external", "link": "https://tradingview.com"},
    {"name": "Screener.in", "desc": "Stock Analysis", "tag": "Web", "type": "external", "link": "https://screener.in"},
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

def get_url_from_file(filepath):
    """Reliably reads Windows .url files using configparser and fallback logic"""
    try:
        config = configparser.ConfigParser()
        config.read(filepath, encoding='utf-8')
        if 'InternetShortcut' in config and 'URL' in config['InternetShortcut']:
            return config.get('InternetShortcut', 'URL')
    except Exception:
        pass
    
    try:
        with open(filepath, 'r', encoding='latin-1') as f:
            for line in f:
                if line.strip().lower().startswith('url='):
                    return line.split('=', 1)[1].strip()
    except Exception:
        return None

def get_file_info(extension):
    mapping = {
        '.pdf': ('pdf', 'Form'),
        '.doc': ('word', 'Word'),
        '.docx': ('word', 'Word'),
        '.xls': ('word', 'Excel'),
        '.xlsx': ('word', 'Excel'),
        '.jpg': ('image', 'JPEG'),
        '.jpeg': ('image', 'JPEG'),
        '.png': ('image', 'PNG'),
        '.webp': ('image', 'WEBP'),
    }
    return mapping.get(extension.lower(), ('external', 'File'))

def scan_files():
    form_items = []
    project_items = []
    scanned_links = []
    seen_links = {item['link'].lower().rstrip('/') for item in market_platforms}
    
    # SCAN LINKS FOLDER
    if os.path.exists('links'):
        for filename in sorted(os.listdir('links')):
            if filename.startswith(('.', '~')):
                continue
            if filename.lower().endswith('.url'):
                filepath = os.path.join('links', filename)
                url = get_url_from_file(filepath)
                if url and url.lower().rstrip('/') not in seen_links:
                    name = os.path.splitext(filename)[0]
                    scanned_links.append({
                        "name": name.replace('_', ' ').title(),
                        "desc": "Web Shortcut",
                        "tag": "Link", "type": "external", "link": url
                    })
                    seen_links.add(url.lower().rstrip('/'))

    # SCAN FORMS & DOCUMENTS
    for folder in ['documents', 'images']:
        if os.path.exists(folder):
            for filename in os.listdir(folder):
                if filename.startswith(('.', '~')):
                    continue
                filepath = os.path.join(folder, filename)
                if os.path.isfile(filepath):
                    mtime = os.path.getmtime(filepath)
                    name, ext = os.path.splitext(filename)
                    ftype, tag = get_file_info(ext)
                    form_items.append({
                        "name": name.replace('_', ' ').title(),
                        "desc": f"Added: {datetime.datetime.fromtimestamp(mtime).strftime('%b %d')}",
                        "tag": tag, "type": ftype, "link": filepath.replace('\\', '/'), "time": mtime
                    })

    # SCAN PROJECTS
    if os.path.exists('projects'):
        for item in os.listdir('projects'):
            if item.startswith(('.', '~')):
                continue
            p_path = os.path.join('projects', item)
            if os.path.isfile(p_path) and item.lower().endswith('.html'):
                name = os.path.splitext(item)[0].replace('_', ' ').title()
                project_items.append({
                    "name": name,
                    "desc": "Web Tool", "tag": "Project", "type": "project", 
                    "link": f"projects/{item}", "time": os.path.getmtime(p_path)
                })
            elif os.path.isdir(p_path):
                htmls = [f for f in os.listdir(p_path) if f.lower().endswith('.html') and not f.startswith(('.', '~'))]
                if htmls:
                    target = 'index.html' if 'index.html' in htmls else htmls[0]
                    project_items.append({
                        "name": item.replace('_', ' ').title(),
                        "desc": "Local Project", "tag": "Project", "type": "project", 
                        "link": f"projects/{item}/{target}", "time": os.path.getmtime(p_path)
                    })
    
    form_items.sort(key=lambda x: x['name'].lower())
    project_items.sort(key=lambda x: x['time'], reverse=True)
    return scanned_links, form_items, project_items

def generate_card(item):
    desc = item.get('desc', item.get('description', 'Web Tool'))
    icon = item['name'][:1].upper() if item.get('name') else '📄'
    return f'''
    <a href="{item['link']}" target="_blank" class="service-card">
        <div class="icon-box">{icon}</div>
        <div class="info">
            <div class="title">{item['name']}</div>
            <div class="description">{desc}</div>
            <div class="tag tag-{item['type']}">{item['tag']}</div>
        </div>
    </a>'''

def build():
    if not os.path.exists("template.html"):
        print("[!] template.html not found!")
        return
    
    new_links, forms, projects = scan_files()
    all_tools = market_platforms + new_links
    
    with open("template.html", "r", encoding="utf-8") as f:
        content = f.read()
    
    content = content.replace("{{MARKET_ITEMS}}", "".join([generate_card(i) for i in all_tools]))
    content = content.replace("{{RESOURCE_ITEMS}}", "".join([generate_card(i) for i in forms]))
    content = content.replace("{{PROJECT_ITEMS}}", "".join([generate_card(i) for i in projects]))

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(content)
        
    print("Dashboard Build Complete!")
    print(f"   - Manual Tools: {len(market_platforms)}")
    print(f"   - Folder Links: {len(new_links)}")
    print(f"   - Forms: {len(forms)}")
    print(f"   - Projects: {len(projects)}")

if __name__ == "__main__":
    build()