import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QTextEdit,
    QLineEdit, QPushButton, QHBoxLayout, QTabWidget, QGroupBox
)
from PySide6.QtGui import QFont, QGuiApplication


class VuetifyXPathGenerator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Vuetify XPath Generator")
        self.setMinimumWidth(800)
        self.build_ui()

    def build_ui(self):
        layout = QVBoxLayout()
        tabs = QTabWidget()

        # --- Main tab ---
        main_tab = QWidget()
        main_layout = QVBoxLayout()

        self.html_input = QTextEdit()
        self.html_input.setPlaceholderText(
            "Paste Vuetify dropdown HTML here...")
        main_layout.addWidget(QLabel("HTML Input"))
        main_layout.addWidget(self.html_input)

        self.option_input = QLineEdit()
        self.option_input.setPlaceholderText(
            "Enter option text (e.g. user, admin)...")
        main_layout.addWidget(QLabel("Option Text"))
        main_layout.addWidget(self.option_input)

        self.label_input = QLineEdit()
        self.label_input.setPlaceholderText(
            "Enter label text (e.g. Team Relation)...")
        main_layout.addWidget(QLabel("Associated Label Text"))
        main_layout.addWidget(self.label_input)

        generate_btn = QPushButton("Generate XPath")
        generate_btn.clicked.connect(self.generate_xpath)
        main_layout.addWidget(generate_btn)

        self.dropdown_xpath = QTextEdit()
        self.dropdown_xpath.setReadOnly(True)
        self.option_xpath = QTextEdit()
        self.option_xpath.setReadOnly(True)

        dropdown_box = QGroupBox("Dropdown XPath")
        dropdown_layout = QVBoxLayout()
        dropdown_layout.addWidget(self.dropdown_xpath)
        dropdown_box.setLayout(dropdown_layout)
        main_layout.addWidget(dropdown_box)

        option_box = QGroupBox("Option XPath")
        option_layout = QVBoxLayout()
        option_layout.addWidget(self.option_xpath)
        option_box.setLayout(option_layout)
        main_layout.addWidget(option_box)

        copy_buttons_layout = QHBoxLayout()
        copy_dropdown = QPushButton("Copy Dropdown XPath")
        copy_dropdown.clicked.connect(
            lambda: self.copy_to_clipboard(self.dropdown_xpath.toPlainText()))
        copy_option = QPushButton("Copy Option XPath")
        copy_option.clicked.connect(
            lambda: self.copy_to_clipboard(self.option_xpath.toPlainText()))
        copy_buttons_layout.addWidget(copy_dropdown)
        copy_buttons_layout.addWidget(copy_option)
        main_layout.addLayout(copy_buttons_layout)

        main_tab.setLayout(main_layout)

        # --- Example Tab ---
        example_tab = QWidget()
        example_layout = QVBoxLayout()
        self.selenium_example = QTextEdit()
        self.selenium_example.setReadOnly(True)
        self.selenium_example.setFont(QFont("Courier New", 10))
        example_layout.addWidget(QLabel("Selenium Example"))
        example_layout.addWidget(self.selenium_example)
        example_tab.setLayout(example_layout)

        tabs.addTab(main_tab, "XPath Generator")
        tabs.addTab(example_tab, "Selenium Example")

        layout.addWidget(tabs)
        self.setLayout(layout)

    def generate_xpath(self):
        option_text = self.option_input.text().strip()
        label_text = self.label_input.text().strip()

        # --- Dropdown XPath ---
        if label_text:
            dropdown_xpath = (
                f"//label[contains(text(),'{label_text}')]/ancestor::div[contains(@class,'app-autocomplete') or contains(@class,'v-col')][1]"
                f"//div[@role='combobox' and @aria-haspopup='menu'][1]"
            )
        else:
            dropdown_xpath = "❌ No label text provided."

    # --- Option XPath ---
        if option_text:
            option_xpath = (
                f"//div[@role='menu' or @role='listbox']"
                f"//div[contains(@class,'v-list-item-title') and normalize-space(text())='{option_text}']"
            )
        else:
            option_xpath = "⚠️ No option text provided."

        self.dropdown_xpath.setPlainText(dropdown_xpath)
        self.option_xpath.setPlainText(option_xpath)
        self.selenium_example.setPlainText(
            self.build_example(dropdown_xpath, option_xpath)
        )

    def build_example(self, dd_xpath, opt_xpath):
        return (
            "from selenium.webdriver.common.by import By\n"
            "from selenium.webdriver.support.ui import WebDriverWait\n"
            "from selenium.webdriver.support import expected_conditions as EC\n\n"
            "# Open dropdown\n"
            f"dropdown = WebDriverWait(driver, 10).until(\n"
            f"    EC.element_to_be_clickable((By.XPATH, \"{dd_xpath}\"))\n"
            ")\n"
            "dropdown.click()\n\n"
            "# Select option\n"
            f"option = WebDriverWait(driver, 10).until(\n"
            f"    EC.element_to_be_clickable((By.XPATH, \"{opt_xpath}\"))\n"
            ")\n"
            "option.click()\n"
        )

    def copy_to_clipboard(self, text):
        QGuiApplication.clipboard().setText(text)


def main():
    app = QApplication(sys.argv)
    window = VuetifyXPathGenerator()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
