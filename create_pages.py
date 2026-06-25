import os
import re

readme_path = "README.md"
with open(readme_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Create separate pages
os.makedirs("pages", exist_ok=True)
os.makedirs("assets", exist_ok=True)

items = [
    ("The Naive RAG Era (~2020–2023)", "the-naive-rag-era", "A detailed overview of Naive RAG."),
    ("The Advanced RAG Era (~2023–2024)", "the-advanced-rag-era", "A detailed overview of Advanced RAG."),
    ("The Modular, Agentic, & Graph RAG Era (~2024–Present)", "the-modular-agentic-graph-rag-era", "A detailed overview of Modular, Agentic, and Graph RAG."),
    ("Corrective RAG (CRAG)", "corrective-rag-crag", "A detailed overview of Corrective RAG."),
    ("Self-RAG (Self-Reflective RAG)", "self-rag", "A detailed overview of Self-RAG."),
    ("Speculative RAG", "speculative-rag", "A detailed overview of Speculative RAG."),
    ("Vector-Based Retrieval (Dense RAG)", "vector-based-retrieval", "A detailed overview of Dense RAG."),
    ("Keyword-Based Retrieval (Sparse RAG / BM25)", "keyword-based-retrieval", "A detailed overview of Sparse RAG and BM25."),
    ("Hybrid RAG (Dense + Sparse Fusion)", "hybrid-rag", "A detailed overview of Hybrid RAG."),
    ("GraphRAG (Entity-Relationship RAG)", "graphrag", "A detailed overview of GraphRAG."),
    ('The "Lost in the Middle" Phenomenon', "lost-in-the-middle", "A detailed overview of the Lost in the Middle phenomenon."),
    ("Vector Database Scaling & Indexing", "vector-database-scaling", "A detailed overview of Vector Database Scaling & Indexing."),
    ("Enterprise Conversational Customer Support", "enterprise-conversational-customer-support", "A detailed overview of Enterprise Conversational Customer Support using RAG."),
    ("Automated Regulatory & Legal Document Auditing", "automated-regulatory-legal-document-auditing", "A detailed overview of Automated Regulatory & Legal Document Auditing using RAG."),
    ("Medical Diagnostic & Clinical Decision Support", "medical-diagnostic-clinical-decision-support", "A detailed overview of Medical Diagnostic & Clinical Decision Support using RAG.")
]

for title, slug, desc in items:
    # Write page content
    page_content = f"# {title}\n\n{desc}\n\n## Architecture Diagram\n\n```mermaid\ngraph TD;\n  A[Input Query] --> B[Retrieve Knowledge];\n  B --> C[Augment Prompt];\n  C --> D[Generate Output];\n```\n\n[Back to README](../README.md)\n"
    with open(f"pages/{slug}.md", "w", encoding="utf-8") as f:
        f.write(page_content)
    
    # Replace in README
    # We replace exact string "**{title}**" with "**[{title}](pages/{slug}.md)**"
    content = content.replace(f"**{title}**", f"**[{title}](pages/{slug}.md)**")


# 2. SVG Banner
banner_svg = '''<svg width="1200" height="300" viewBox="0 0 1200 300" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4F46E5"/>
      <stop offset="100%" stop-color="#EC4899"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="300" fill="url(#bg)"/>
  <text x="600" y="150" font-family="Arial, sans-serif" font-size="80" font-weight="bold" fill="white" text-anchor="middle" dominant-baseline="middle">Awesome RAG</text>
  <text x="600" y="220" font-family="Arial, sans-serif" font-size="30" fill="white" text-anchor="middle">Retrieval-Augmented Generation: Evolution, Variants, &amp; Applications</text>
</svg>'''
with open("assets/banner.svg", "w", encoding="utf-8") as f:
    f.write(banner_svg)

# Decorate README (Emojis, Banners, SEO, Badges)
# Find the `# Awesome-RAG` line and replace it.
badges = '<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a> <a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>'
header_replacement = f"""<div align="center">
  <img src="assets/banner.svg" alt="Awesome RAG Banner" width="100%"/>
</div>

# 🚀 Awesome-RAG

<div align="center">
{badges}
</div>

> **A curated, comprehensive, and SEO-optimized list of awesome Retrieval-Augmented Generation (RAG) architectures, variants, tutorials, and practical applications.**
"""
content = re.sub(r'# Awesome-RAG', header_replacement, content, count=1)

# Add emojis to H2
content = content.replace("## Retrieval-Augmented Generation", "## 🧠 Retrieval-Augmented Generation")
content = content.replace("## 1. The Chronological Evolution", "## 🕰️ 1. The Chronological Evolution")
content = content.replace("## 2. Core Functional & Architectural Variants", "## 🏗️ 2. Core Functional & Architectural Variants")
content = content.replace("## 3. Data Structuring & Retrieval Modality Types", "## 🗄️ 3. Data Structuring & Retrieval Modality Types")
content = content.replace("## 4. Production Engineering Challenges & Mitigations", "## 🛠️ 4. Production Engineering Challenges & Mitigations")
content = content.replace("## 5. Frontier Real-World Applications", "## 🚀 5. Frontier Real-World Applications")

# 3. Add Star History
star_history = """

## 🌟 Star History
<div align="center">
<a href="https://www.star-history.com/?repos=ishandutta2007/Awesome-RAG&type=date&legend=bottom-right">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-RAG&type=date&theme=dark&legend=bottom-right" />
<source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-RAG&type=date&legend=bottom-right" />
<img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-RAG&type=date&legend=bottom-right" />
</picture>
</a>
</div>
"""
if "## 🌟 Star History" not in content:
    content += star_history

# 4. Replace chartrepos with chart?repos
content = content.replace("chartrepos", "chart?repos")

# 5. Replace https://github.com/sindresorhus/awesome with https://github.com/ishandutta2007/Awesome-Awesome-Awesome
content = content.replace("https://github.com/sindresorhus/awesome", "https://github.com/ishandutta2007/Awesome-Awesome-Awesome")

with open(readme_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Script execution completed successfully!")
