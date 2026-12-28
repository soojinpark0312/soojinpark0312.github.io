"""Run python _source/build.py from the repository root."""
from pathlib import Path

pages = dict(index="Home", projects="Engineering Projects",
             analysis="Motorsport Analysis", research="Research & Publications",
             cv="CV", contact="Contact")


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
<link rel="stylesheet" href="style.css?v=4">
</head>
<body>
<header><div class="wrap bar">
<a class="brand" href="index.html">Soojin Park</a>
<button hidden aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav">{links}</nav>
</div></header>
<main>{body}</main>
<footer><div class="wrap bar">© Soojin Park<a href="contact.html">Contact →</a></div></footer>
<script src="menu.js"></script>
</body></html>
""", encoding="utf-8")

def heading(title):
    return f'<h1>{title}</h1>'


def section(title, content):
    return f'<section><h2>{title}</h2><div>{content}</div></section>'


def figure(src, alt, caption):
    return (f'<figure><img loading="lazy" src="{src}" alt="{alt}">'
            f'<figcaption>{caption}</figcaption></figure>')


def table(caption, columns, rows):
    labels = ''.join(f'<th scope="col">{name}</th>' for name in columns)
    data = ''.join('<tr>' + ''.join(f'<td>{cell}</td>' for cell in row)
                   + '</tr>' for row in rows)
    return (f'<div class="scroll" tabindex="0"><table><caption>{caption}</caption>'
            f'<thead><tr>{labels}</tr></thead><tbody>{data}</tbody></table></div>')


projects = {
    "telemetry": dict(
        title="Telemetry & Performance Analysis",
        overview="Independent Formula 1 race data analysis and driver performance evaluation.",
        objective="Identify where drivers gain or lose time and examine how their inputs differ.",
        tools="Python for telemetry processing and comparison.",
        method="Compare speed traces, throttle application and braking patterns alongside tyre degradation profiles.",
        limitations="Telemetry alone cannot separate driver inputs from differences in car performance and tyre condition."),
    "simulation": dict(
        title="Vehicle Dynamics & Simulation",
        overview="Planned project: vehicle modelling and lap time simulation.",
        objective="Explore how vehicle dynamics influence simulated lap times.",
        results="Simulation and validation are planned."),
    "controls": dict(
        title="Control Systems Engineering",
        overview="Model-based control, system identification and optimisation for battery electric vehicles.",
        objective="Improve vehicle efficiency through adaptive thermal control in collaboration with Jaguar Land Rover.",
        tools="Model predictive control and design of experiments.",
        method="Combine system-level simulation with designed experiments to evaluate the energy demands of different thermal control strategies."),
    "brakes": dict(
        title="Ventilated Brake Disc Design",
        overview="Mechanical engineering research into brake disc geometry, heat dissipation and structural stability.",
        objective="Improve heat dissipation while maintaining structural stability.",
        tools="Transient thermal simulation, shape optimisation and physical rig testing.",
        method="Vary hole and slit geometry, assess thermal and structural performance and compare simulations with rig tests.",
        results="Physical rig tests verified the optimised design. See the <a href='research.html'>selected publications</a> for related studies.",
        insights="The choice of disc geometry depends on both heat dissipation and structural stability.")
}


def project_page(slug, project):
    links = ' · '.join(f'<a href="{project[key]}">{label}</a>'
                       for key, label in [('code', 'Source code'), ('report', 'Technical report')]
                       if project.get(key))
    body = heading(project['title'])
    for label, key in [
        ('Project Overview', 'overview'), ('Engineering Objective', 'objective'),
        ('Tools & Technologies', 'tools'), ('Methodology', 'method'),
        ('Results & Validation', 'results'), ('Engineering Insights', 'insights'),
        ('Limitations', 'limitations'), ('Source Code & Technical Report', 'resources')
    ]:
        content = (links or 'No public files available.') if key == 'resources' else project.get(key, 'Details to follow.')
        body += section(label, f'<p>{content}</p>' + project.get('media', {}).get(key, ''))
    page(slug, f'<div class="wrap detail">{body}<a href="projects.html">All engineering projects</a></div>', project['title'])


cards = ''
for slug, project in projects.items():
    project_page(slug, project)
    cards += f"""<a class="card" href="{slug}.html">
    <h3>{project['title']}</h3><p>{project['overview']}</p></a>"""

page("index", f"""
<div class="hero" id="home"><div class="wrap">
<small>Motorsport Engineering</small>
<h1>Hi, I’m Soojin Park</h1>
<h2>Controls & Performance Engineering</h2>
<div class="car" data-view="0"><img draggable="false" src="views.webp" alt="Front three-quarter view of a red Formula 1 car"></div>
<script type="module" src="car.js?v=4"></script>
<div class="actions"><a class="btn" href="projects.html">Explore projects</a>
<a class="btn" href="cv.html">View CV</a></div></div></div>
<div class="wrap block" id="projects"><p>I’m a PhD researcher at Loughborough University. I study how thermal control affects electric vehicle efficiency and independently analyse Formula 1 telemetry.</p>
<h2>Engineering Projects</h2>{cards}</div>""")

page("projects", '<div class="wrap detail">' + heading(pages["projects"]) + cards + '</div>')

details = {
    "analysis": [
        ("Formula 1 telemetry", 'I use Python to compare speed traces, braking, throttle inputs and tyre degradation across drivers. <a href="telemetry.html">View the analysis method</a>.'),
        ("Race studies", "Race selections, data sources and comparisons will appear here when available.")],
    "research": [
        ("PhD research", "Adaptive Optimisation of Thermal Energy Controls for BEV Efficiency"),
        ("Collaboration", "Loughborough University, in collaboration with Jaguar Land Rover."),
        ("Selected publications", """Park, S.J. et al. (2023). Simulation-based optimisation and experimental validation of ventilated brake disc design. <cite>Advances in Mechanical Engineering</cite>.</p>
        <p>Park, S.J. et al. (2022). Brake disc hole and slit shape optimisation for improved thermal and structural performance. <cite>Applied Sciences</cite>.""")],
    "cv": [
        ("Doctoral research", """<strong>PhD in Automotive Engineering</strong> · April 2024 – present</p>
        <p>At Loughborough University, I study adaptive control of battery electric vehicle thermal systems with Jaguar Land Rover. My research combines system-level simulation, model predictive control and experimental design. <a href="research.html">Research and publications</a>"""),
        ("Education", """<strong>MEng in Mechanical Engineering</strong> · Yeungnam University, 2021–2023</p>
        <p>I optimised ventilated brake disc geometry and tested the design on a physical rig.</p>
        <p><strong>BEng in Mechanical Engineering</strong> · Yeungnam University, 2017–2021</p>
        <p>I developed and experimentally validated an electromagnetic actuation system."""),
        ("Engineering experience", """As a research assistant in Korea (2018–2023), I designed and tested mechanical and electromechanical prototypes, comparing simulation predictions with physical measurements.</p>
        <p>My other projects include seating layouts for autonomous electric vehicles, vehicle frame analysis and explicit impact modelling."""),
        ("Motorsport and teaching", """Since January 2025, I have independently analysed Formula 1 driver performance using Python. My outreach work includes the S-RC Cup and MATLAB workshops as a MathWorks Student Ambassador.</p>
        <p>I also taught undergraduate engineering mathematics, kinematics and finite element methods as a teaching assistant (2021–2022)."""),
        ("Technical skills", "MATLAB, Simulink, Python and Excel for modelling and analysis. ANSYS, LS-DYNA, CATIA V5, Working Model and PIAnO for simulation, design and optimisation.")],
}
for slug, entries in details.items():
    title = "Curriculum Vitae" if slug == "cv" else pages[slug]
    body = heading(title) + "".join(section(name, f'<p>{text}</p>') for name, text in entries)
    page(slug, f'<div class="wrap detail">{body}</div>')

email = 'soojin.park.0312@gmail.com'
page('contact', f"""<div class="wrap detail"><h1>Contact</h1>
<p>For engineering and research enquiries, contact me at {email}.</p>
<div class="actions">
<a class="btn" href="https://www.linkedin.com/in/soojin-park-a520b1306/">LinkedIn</a>
<a class="btn" href="mailto:{email}">Email</a>
<a class="btn" href="https://github.com/soojinpark0312">GitHub</a>
<a class="btn" href="cv.html">CV</a>
</div></div>""")
