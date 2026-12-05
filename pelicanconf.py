AUTHOR = "Robert Walder"
SITENAME = "Robert Walder"
SITEURL = ""
TIMEZONE = "America/Denver"
DEFAULT_LANG = "en"

PATH = "content"
THEME = "theme"

# Pages only: no blog, feeds, tags or archives.
DIRECT_TEMPLATES = []
ARTICLE_PATHS = []
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
ARTICLE_SAVE_AS = ""
CATEGORY_SAVE_AS = ""
TAG_SAVE_AS = ""
AUTHOR_SAVE_AS = ""

# Menu order, matching the old site.
DISPLAY_PAGES_ON_MENU = False
MENUITEMS = (("About", "/index.html"), ("Publications", "/publications/index.html"))

# Profile links: shown in the home-page hero and the footer.
SOCIAL = (
    ("LinkedIn", "https://www.linkedin.com/in/robwalder"),
    ("Google Scholar", "https://scholar.google.com/citations?user=eGoPu6AAAAAJ&hl=en"),
    ("ResearchGate", "https://www.researchgate.net/profile/Robert_Walder"),
    ("GitHub", "https://github.com/robwalder"),
)
SITE_DESCRIPTION = (
    "Robert Walder, Ph.D. Staff Scientist at Illumina. "
    "Proteomics assay development, biosensors and single-molecule biophysics."
)

STATIC_PATHS = ["images", "extra/CNAME", "extra/about-redirect.html"]
EXTRA_PATH_METADATA = {
    "extra/CNAME": {"path": "CNAME"},
    # Keeps the old robwalder.com/about link working.
    "extra/about-redirect.html": {"path": "about/index.html"},
}

DEFAULT_PAGINATION = False
RELATIVE_URLS = True
