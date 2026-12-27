from playwright.sync_api import Locator, Page, expect

from framework.components.common.action_menu_component import (
    ActionMenuComponent,
    MenuItemRole,
)
from framework.components.common.base_component import BaseComponent
from framework.components.home.copilot_chat_component import CopilotChatComponent


class DashboardComponent(BaseComponent):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self._container = page.locator('#dashboard.dashboard')
        self._copilot_chat = self._container.locator(
            'div[class*="copilotPreview"]'
        )
        self.heading = self._container.get_by_test_id(
            "copilot-chat-input-header"
        )
        self.dashboard_preview_options_button = self._container.get_by_role(
            "button", name="Dashboard preview options"
        )
        self.copilot_chat = CopilotChatComponent(page, self._copilot_chat)
        self.agent_button = self._copilot_chat.get_by_role(
            "button", name="Agent:"
        )
        '''New Dashboard'''
        self.pull_requests_heading = self._container.get_by_role(
            "heading", name="Pull requests"
        )
        self.pull_requests_view_link = self._container.get_by_role(
            "link", name="View all pull requests"
        )
        self.pull_requests_options_button = self._container.get_by_role(
            "button", name="Pull request options"
        )
        self.issues_heading = self._container.get_by_role(
            "heading", name="Issues"
        )
        self.issues_view_link = self._container.get_by_role(
            "link", name="View all issues"
        )
        self.issues_options_button = self._container.get_by_role(
            "button", name="Issue options"
        )
        ''''''

    def assert_copilot_chat_loaded(self) -> None:
        expect(self.heading).to_be_visible()
        expect(self.agent_button).to_be_visible()

    def assert_new_dashboard_loaded(self) -> None:
        self.assert_copilot_chat_loaded()
        expect(self.pull_requests_heading).to_be_visible()
        expect(self.issues_heading).to_be_visible()

    def open_preview_menu(self) -> ActionMenuComponent:
        return self.open_menu(self.dashboard_preview_options_button)

    def is_new_dashboard(self) -> bool:
        return self.pull_requests_heading.is_visible()

    def switch_to_new_dashboard(self) -> None:
        preview_menu = self.open_menu(self.dashboard_preview_options_button)
        preview_menu.get_item("Try the new dashboard").click()

        expect(self.pull_requests_heading).to_be_visible()
        expect(self.issues_heading).to_be_visible()
        
    def switch_to_classic_dashboard(self) -> None:
        preview_menu = self.open_menu(self.dashboard_preview_options_button)
        preview_menu.get_item("Switch to classic dashboard").click()

        expect(self.pull_requests_heading).to_be_hidden()
        expect(self.issues_heading).to_be_hidden()
