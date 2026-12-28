# Soojin Park portfolio

GitHub Pages serves the committed HTML from the root. Edit shared content and templates in `_source/build.py`, run `python3 _source/build.py` from this directory and commit the resulting HTML with your changes.

Add a dictionary entry to `projects` using a unique slug. Supply title and overview, then objective, tools, method, results, insights and limitations as available. Use trusted HTML. Optional fields inside a project might look like this once the files exist:

```python
media={
    "method": figure("assets/setup.jpg", "Description of test setup", "Test setup"),
    "results": figure("assets/plot.svg", "Describe the trend", "Measured response")
               + table("Measurements", ["Variable", "Value"], rows),
},
report="assets/report.pdf",
code=repository_url,
```

Use a list of lists for rows and a verified URL for repository_url. Omit unavailable resources. Remove obsolete HTML manually if changing a slug.

Preview with `python3 -m http.server 8000` at http://localhost:8000/.

## Home page

The centred overlay and paired actions adapt [Ashif Elahi’s React Personal Portfolio](https://github.com/Deadcoder001/React-Personal-Portfolio) to static HTML. See vendor/template-LICENSE.txt. The robot scene is replaced by an original single-seater model in car.js, rendered with locally bundled Three.js r160 (vendor/three-LICENSE.txt). car.webp is a still of that model for browsers without WebGL 2. Reduced motion disables pointer tracking.
