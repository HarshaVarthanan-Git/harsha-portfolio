# Harsha Varthanan Portfolio

A responsive static portfolio for software engineering projects. The page highlights the Next.js OD implementation, Java Social Sphere and the Code Hub prototype.

## Run locally

Requires Python 3.

~~~sh
python3 -m http.server 8000 --bind 127.0.0.1
~~~

Open http://127.0.0.1:8000.

## Structure

- `index.html` contains the page content and navigation.
- `assets/css/portfolio.css` contains responsive styles.
- `tests/html_test.py` checks navigation, local styles and project links.

The page has no runtime dependencies or contact service. The résumé PDF is generated from `scripts/generate_resume.py` using ReportLab. The OD Next.js repository link can be added after publication. Review the résumé details before sharing it.

## Verification

~~~sh
python3 -m unittest discover -s tests -p '*_test.py' -v
~~~
