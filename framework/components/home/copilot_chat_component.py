import re

from playwright.sync_api import Locator, Page, expect

from framework.components.common.action_menu_component import (
    ActionMenuComponent,
    MenuItemRole,
)
from framework.components.common.base_component import BaseComponent
from framework.components.home.repository_picker_component import (
    RepositoryPickerComponent,
)


class CopilotChatComponent(BaseComponent):
    def __init__(self, page: Page, container: Locator) -> None:
        super().__init__(page)
        self._container = container

        self.textbox = self._container.get_by_role(
            "textbox", name="Send a message"
        )
        self.attach_button = self._container.get_by_role(
            "button", name="Attach"
        )
        self.mode_button = self._container.get_by_role(
            "button", name="Select CLI agent mode", exact=False
        )
        self.model_button = self._container.get_by_role(
            "button", name="Model:", exact=False
        )
        self.chat_locator = self._container.get_by_role(
            "button", name="Chat (Personal)"
        )
        self.repo_locator = self._container.get_by_role(
            "button", name=re.compile(r"Repository: .*")
        )
        self.select_chat_or_repository_button = self.chat_locator.or_(self.repo_locator)
        self.select_environment_button = self._container.get_by_role(
            "button", name="Environment: Cloud"
        )
        self.view_token_usage_button = self._container.get_by_role(
            "button", name="View token usage"
        )
        self.send_message_button = self._container.get_by_role(
            "button", name="Send message", exact=True
        )

    def assert_loaded(self) -> None:
        expect(self.textbox).to_be_visible()
        expect(self.select_chat_or_repository_button).to_be_visible()
        expect(self.send_message_button).to_be_visible()

    def open_chat_or_repository_dialog(self) -> ActionMenuComponent:
        return self.open_menu(self.ask_button, MenuItemRole.RADIO)

    def open_all_repositories_dialog(self) -> RepositoryPickerComponent:
        self.select_repository_button.click()
        picker = RepositoryPickerComponent(self.select_repository_dialog)
        picker.assert_loaded()

        return picker

    def open_add_files_and_spaces_dialog(self) -> ActionMenuComponent:
        return self.open_menu(self.attach_button)
