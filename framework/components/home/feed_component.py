from playwright.sync_api import Locator, Page, expect

from framework.components.home.feed_item_component import FeedItemComponent


class FeedComponent:
    def __init__(self, page: Page) -> None:

        self._container = page.locator("feed-container")
        self._content = self._container.locator(
            '[data-target="feed-container.content"]'
        )

        self.heading = self._container.get_by_role(
            "heading", name="Feed", exact=True
        )
        self.filter_button = self._container.get_by_role("button", name="Filter")
        self.feed_items = self._container.get_by_role(
            "region", name="repository body", exact=False
        )

        self.feed_items_header = self.feed_items.locator(
            "heading", has_text="Trending repositories"
        )
        self.see_more_link = self.feed_items_header.get_by_role(
            "link", name="See more"
        )

    def assert_loaded(self) -> None:
        expect(self._content).to_be_visible()
        expect(self.heading).to_be_visible()
        expect(self.filter_button).to_be_visible()
        expect(self.feed_items).not_to_have_count(0)

    def get_item_by_index(self, index: int) -> FeedItemComponent:
        """Returns the repository feed item at a specific zero-based index."""
        return FeedItemComponent(self.feed_items.nth(index))

    def is_classic_dashboard(self) -> bool:
        return self.heading.is_visible()

