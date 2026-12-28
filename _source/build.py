"""Run python _source/build.py from the repository root."""
from pathlib import Path

pages = dict(index="Home", projects="Engineering Projects",
             analysis="Motorsport Analysis", research="Research & Publications",
             cv="CV", contact="Contact")

projects = [
    ("telemetry", "Telemetry & Performance Analysis", "Race data analysis and driver performance evaluation.", "Project overview"),
    ("simulation", "Vehicle Dynamics & Simulation", "Vehicle modelling and lap time simulation.", "Planned project"),
    ("controls", "Control Systems Engineering", "Model-based control, system identification and optimisation.", "Project overview"),
]

def page(slug, body, project=None):
    active = "projects" if project else slug
    links = ""
    for key, name in pages.items():
        current = ' aria-current="page"' if key == active and not project else ''
        links += f'<a href="{key}.html"{current}>{name}</a>\n'
    title = project or pages[active]
    Path(slug + ".html").write_text(f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Soojin Park – Motorsport Engineering</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><div class="wrap bar">
<a class="brand" href="index.html"><i></i>SOOJIN PARK</a>
<button hidden aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav">{links}</nav>
</div></header>
<main>{body}</main>
<footer><div class="wrap bar">© Soojin Park<a href="contact.html">Contact →</a></div></footer>
<script src="menu.js"></script>
</body></html>
""", encoding="utf-8")

def heading(title, label):
    return f'<div class="intro"><small>{label}</small><h1>{title}<em>.</em></h1></div>'

def section(title, text):
    return f'<section><h2>{title}</h2><p>{text}</p></section>'

def project_page(slug, title, summary, status, method="Details to follow.", results="No results published."):
    body = heading(title, status) + section("Scope", summary)
    body += section("Method", method) + section("Results", results)
    page(slug, f'<div class="wrap detail">{body}<a class="link" href="projects.html">← All projects</a></div>', title)

cards = '<div class="cards">'
for number, item in enumerate(projects, 1):
    project_page(*item)
    slug, title, summary, status = item
    cards += f"""<a class="card" href="{slug}.html">
    <div class="meta">0{number} / {status}<span>→</span></div>
    <h3>{title}</h3><p>{summary}</p></a>"""
cards += '</div>'

page("index", f"""
<div class="hero" id="home"><div class="wrap grid">
<div><small>Motorsport Engineering</small>
<h1>Soojin Park<em>.</em></h1>
<h2>Controls & Performance Engineering</h2>
<p>PhD Researcher at Loughborough University</p>
<div class="actions"><a class="btn" href="projects.html">Explore projects <span>→</span></a>
<a class="btn outline" href="cv.html">View CV →</a></div></div>
<figure><img src="circuit.svg" alt="Illustrative circuit outline with a bend highlighted in red">
<figcaption>FIG. 01 &nbsp; / &nbsp; CIRCUIT STUDY</figcaption></figure>
</div></div>
<div class="wrap block" id="projects">
<div class="bar"><h2>Engineering Projects</h2><a class="link" href="projects.html">View all →</a></div>
{cards}</div>""")

page("projects", '<div class="wrap block">' + heading(pages["projects"],"Portfolio") + cards + '</div>')

details = {
    "analysis": [
        ("Formula 1 telemetry", "Independent analysis of Formula 1 telemetry and driver performance."),
        ("Race studies", "Race selections, data sources and comparisons will appear here when available.")],
    "research": [
        ("PhD research", "Adaptive Optimisation of Thermal Energy Controls for BEV Efficiency"),
        ("Collaboration", "Loughborough University, in collaboration with Jaguar Land Rover."),
        ("Publications", "Publication details and links to papers will appear here when available.")],
    "cv": [
        ("PhD Researcher", 'Loughborough University · <a class="link" href="research.html">Research details →</a>'),
        ("Engineering interests", "Automotive engineering, model-based control and motorsport performance."),
        ("Full CV", "A downloadable CV will be added when available.")],
    "contact": [
        ("GitHub", '<a class="link" href="https://github.com/soojinpark0312">github.com/soojinpark0312 →</a>'),
        ("Email", "A professional email address will be added here when available.")],
}
for slug, entries in details.items():
    title = "Curriculum Vitae" if slug == "cv" else pages[slug]
    body = heading(title, "Soojin Park") + "".join(section(*entry) for entry in entries)
    page(slug, f'<div class="wrap detail">{body}</div>')
