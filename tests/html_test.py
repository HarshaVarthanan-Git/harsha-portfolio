from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.styles = [], [], []
        self.feed((ROOT / 'index.html').read_text())
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs: self.ids.append(attrs['id'])
        if tag == 'a': self.links.append(attrs.get('href', ''))
        if tag == 'link' and attrs.get('rel') == 'stylesheet': self.styles.append(attrs['href'])

class SiteChecks(unittest.TestCase):
    def test_navigation_and_styles_resolve(self):
        page = Page()
        self.assertEqual(len(page.ids), len(set(page.ids)))
        for link in page.links:
            if link.startswith('#'): self.assertIn(link[1:], page.ids)
        for style in page.styles: self.assertTrue((ROOT / style).is_file())
    def test_projects_and_contact_are_present(self):
        page = Page()
        self.assertTrue(any('Social-Sphere' in link for link in page.links))
        self.assertTrue(any('Code-Hub' in link for link in page.links))
        self.assertTrue(any(link.startswith('mailto:') for link in page.links))

if __name__ == '__main__': unittest.main()
