from html.parser import HTMLParser
from urllib.parse import urljoin


class SocialParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.image = None
        self.description = None
        self.in_paragraph = False
        self.before_more = True
        self.text = []

    def handle_starttag(self, tag, attrs):
        if tag == "img" and self.image is None:
            self.image = dict(attrs).get("src")

        if tag == "p" and not self.description and self.before_more:
            self.in_paragraph = True
            self.text = []

    def handle_data(self, data):
        if self.in_paragraph:
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag == "p" and self.in_paragraph:
            paragraph = " ".join("".join(self.text).split())

            if paragraph:
                self.description = paragraph[:160]

            self.in_paragraph = False

    def handle_comment(self, data):
        if data.strip() == "more":
            self.before_more = False


def on_page_content(html, page, config, files):
    # Only process blog posts
    if not page.file.src_uri.startswith("blog/posts/"):
        return html

    parser = SocialParser()
    parser.feed(html)

    # Extract the first photograph
    if parser.image and page.canonical_url:
        page.meta["social_image"] = urljoin(
            page.canonical_url,
            parser.image
        )

    # Extract the first paragraph
    if parser.description and not page.meta.get("description"):
        page.meta["description"] = parser.description

    return html