# coding: utf-8

import pandas as pd
import os

# --- Import CSV (CAMBIO CLAVE) ---
talks = pd.read_csv(r"C:\Users\josee\OneDrive\Documentos\GitHub\JoseEmilianoCG.github.io\markdown_generator\talks.csv", header=0, encoding="utf-8")

# --- Escape caracteres especiales para YAML ---
html_escape_table = {
    "&": "&amp;",
    '"': "&quot;",
    "'": "&apos;"
}

def html_escape(text):
    if isinstance(text, str):
        return "".join(html_escape_table.get(c, c) for c in text)
    else:
        return ""

# --- Generación de archivos markdown ---
for _, item in talks.iterrows():
    
    # Asegurar strings
    title = str(item.get("title", "")).strip()
    url_slug = str(item.get("url_slug", "")).strip()
    date = str(item.get("date", "")).strip()
    
    md_filename = f"{date}-{url_slug}.md"
    html_filename = f"{date}-{url_slug}"
    
    md = "---\n"
    md += f'title: "{html_escape(title)}"\n'
    md += "collection: talks\n"
    
    talk_type = str(item.get("type", "")).strip()
    if len(talk_type) > 0:
        md += f'type: "{html_escape(talk_type)}"\n'
    else:
        md += 'type: "Talk"\n'
    
    md += f"permalink: /talks/{html_filename}\n"
    
    venue = str(item.get("venue", "")).strip()
    if venue:
        md += f'venue: "{html_escape(venue)}"\n'
        
    if date:
        md += f"date: {date}\n"
    
    location = str(item.get("location", "")).strip()
    if location:
        md += f'location: "{html_escape(location)}"\n'
           
    md += "---\n"
    
    talk_url = str(item.get("talk_url", "")).strip()
    if talk_url:
        md += f"\n[More information here]({talk_url})\n"
        
    description = str(item.get("description", "")).strip()
    if description:
        md += f"\n{html_escape(description)}\n"
        
    # Guardar archivo
    output_path = os.path.join(r"C:\Users\josee\OneDrive\Documentos\GitHub\JoseEmilianoCG.github.io\_talks", os.path.basename(md_filename))
    
    with open(output_path, 'w', encoding="utf-8") as f:
        f.write(md)

