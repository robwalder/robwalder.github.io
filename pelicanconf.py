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

STATIC_PATHS = ["images", "extra/CNAME", "extra/about-redirect.html"]
EXTRA_PATH_METADATA = {
    "extra/CNAME": {"path": "CNAME"},
    # Keeps the old robwalder.com/about link working.
    "extra/about-redirect.html": {"path": "about/index.html"},
}

DEFAULT_PAGINATION = False
RELATIVE_URLS = True
