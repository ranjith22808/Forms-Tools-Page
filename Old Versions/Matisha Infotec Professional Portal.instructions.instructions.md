📂 README: Matisha Infotec Professional Portal
This file contains the instructions and documentation for your automated management portal. This system is designed for Ranjith Kumar to organize web development projects, financial tools, and business documents.

📋 System Overview
The portal is a Static Site Generator. Instead of manually editing HTML, you use a Python script to scan your folders and build a professional dashboard automatically.

Tools: Dedicated to external web utilities like Trading View, Screener.in, and AI image enhancers.

Forms: Local documents (PDF, Word, JPEG) sorted Alphabetically (A-Z).

Projects: Your custom HTML tools (like Promissory Note or Resume Builder) sorted by Date (Newest First).

🏗️ Folder Structure
For the automation to work, your main folder must look exactly like this:

Plaintext

/Matishainfotec-web/
│
├── builder.py            <-- The Python Logic
├── template.html         <-- The Design File
├── index.html            <-- The Generated Portal (Open this in Browser)
│
├── documents/            <-- Put your PDFs and Word files here
├── images/               <-- Put your JPEGs and PNGs here
└── projects/             <-- Put your .html tools or project folders here
🚀 How to Use
Add Files:

Drop your legal or financial forms into documents/.

Drop your web tool files (e.g., Rental_Agreement.html) into projects/.

Run the Builder:

Open your terminal or command prompt.

Run: python builder.py.

View Results:

Open index.html in Chrome or Edge.

Use the Search Bar to instantly filter through your tools.

🛠️ Customization
Change Card Size: Open template.html, find .services-grid, and adjust the minmax(320px, 1fr) value. Lower numbers make cards smaller.

Add Web Links: Open builder.py and add new entries to the market_platforms list at the top of the script.

🔮 Recovery Prompt
If you ever need to recreate this entire system from scratch, use this prompt:

"I need a Python-based Static Site Generator for my professional portal. It needs a 'template.html' with a modern white theme and a search bar. The 'builder.py' script must scan 'documents' (A-Z sorted), 'images', and 'projects' (Date sorted). It should handle individual HTML files and subfolders within the projects directory. Include a 'Tools' section for manual web links like TradingView."