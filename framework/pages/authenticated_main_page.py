from playwright.sync_api import Page, expect

from framework.components.header.main_header_component import MainHeaderComponent
from framework.components.header.main_menu_component import MainMenuComponent
from framework.components.header.user_menu_component import UserMenuComponent
from framework.components.home.changelog_component import ChangelogComponent
from framework.components.home.dashboard_component import DashboardComponent
from framework.components.home.feed_component import FeedComponent, FeedItemComponent
from framework.components.home.repository_sidebar_component import (
    RepositorySidebarComponent,
)
from framework.pages.base_page import BasePage


class AuthenticatedMainPage(BasePage):
    PAGE_PATH: str = "/"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.header: MainHeaderComponent = MainHeaderComponent(page)
        self.main_menu: MainMenuComponent = MainMenuComponent(page)
        self.user_menu: UserMenuComponent = UserMenuComponent(page)
        self.feed: FeedComponent = FeedComponent(page)
        self.changelog: ChangelogComponent = ChangelogComponent(page)
        self.repository_sidebar: RepositorySidebarComponent = (
            RepositorySidebarComponent(page)
        )
        self.dashboard: DashboardComponent = DashboardComponent(page)

    def assert_loaded(self) -> None:
        pass

    def _wait_for_dashboard(self) -> None:
        expect(
            self.dashboard.pull_requests_heading.or_(self.feed.heading)
            ).to_be_visible()

    def ensure_new_dashboard(self) -> None:
        self._wait_for_dashboard()
        if self.dashboard.is_new_dashboard():
            return

        if not self.feed.is_classic_dashboard():
            raise AssertionError("Unknown dashboard state")

        self.dashboard.switch_to_new_dashboard()
        self.dashboard.assert_new_dashboard_loaded()

    def ensure_classic_dashboard(self) -> None:
        self._wait_for_dashboard()
        print("Feed visible:", self.feed.is_classic_dashboard())
        print("New dashboard visible:", self.dashboard.is_new_dashboard())
        if self.feed.is_classic_dashboard():
            return

        if not self.dashboard.is_new_dashboard():
            raise AssertionError("Unknown dashboard state")

        self.dashboard.switch_to_classic_dashboard()
        self.feed.assert_loaded()
