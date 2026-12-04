# From Idea to Object

A beginner's guide to 3D design, 3D printing and CNC machining on Windows: choosing free design software, measuring with calipers, designing a first part, exporting STL files, slicing, printing PLA, and the basics of CNC machining metal.

Read it at https://mgeezy1.github.io/3d-design-guide/ or open `index.html` in a browser.

## Updating the site

1. Export the guide doc as HTML.
2. Run `python3 build.py <exported.html>`. It rebuilds `index.html` with the diagram images and a contents list, and removes the byline.
3. If a diagram was added or redrawn, save its picture in `images/` and add it to `DIAGRAMS` in `build.py`.
4. Commit and push to the `gh-pages` branch, which GitHub Pages publishes.
