import scrapy
from greek_dishes_scraper.items import GreekDishesItem

class WikipediaGreekDishesSpider(scrapy.Spider):
    name = "wikipedia_greek_dishes"
    allowed_domains = ["en.wikipedia.org"]
    start_urls = [
        "https://en.wikipedia.org/wiki/List_of_Greek_dishes"
    ]

    def parse(self, response):
        # Select all dish links in the main content
        dish_links = response.css("div.mw-parser-output ul li a::attr(href)").getall()
        
        for link in dish_links:
            # Only internal Wikipedia links
            if link.startswith("/wiki/") and not ":" in link:
                url = response.urljoin(link)
                yield scrapy.Request(url, callback=self.parse_dish_page)

    def parse_dish_page(self, response):
        item = GreekDishesItem()
        item['name'] = response.css("h1#firstHeading::text").get()
        item['url'] = response.url
        # Take first paragraph as description
        paragraphs = response.css("div.mw-parser-output > p::text").getall()
        paragraphs = [p.strip() for p in paragraphs if p.strip()]
        item['description'] = paragraphs[0] if paragraphs else ""
        yield item