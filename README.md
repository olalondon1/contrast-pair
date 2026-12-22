# Contrast Pair

Check whether a text colour is easy to distinguish from its background before publishing a web page or classroom slide.

    python3 app.py 777777 FFFFFF

The first colour is the text. This example gives roughly 4.48 to 1, just below the normal-text AA threshold. Try 767676 instead. Decisions use the full ratio before display rounding. Quote colours beginning with a hash in your shell.

The tool uses WCAG relative luminance and contrast thresholds for solid sRGB pairs. Large text means at least 18 pt regular or 14 pt bold. It does not evaluate images, alpha blending, font rendering or overall accessibility.

[WCAG contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

## Setup and tests

Use Python 3.10 or later with the standard library. Run these commands from this project folder.

    python3 app.py --help
    python3 -m unittest -v
