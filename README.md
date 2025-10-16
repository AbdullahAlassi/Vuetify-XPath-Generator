# 🧭 Vuetify XPath Generator

A desktop tool built with **PySide6 (Qt for Python)** that helps QA testers and automation engineers quickly **generate Selenium XPaths** for **Vuetify dropdowns**.  
It also produces ready-to-use Python Selenium code snippets for easy integration into test scripts.

---

## 🧩 Features

✅ Generate **Dropdown XPath** and **Option XPath** automatically  
✅ Copy results directly to clipboard  
✅ Display a **ready Selenium code example** using `WebDriverWait`  
✅ Simple, responsive, and minimal UI (PySide6)  
✅ Works offline — no browser or network required

---

## 🧱 Tech Stack

| Component | Description |
|------------|--------------|
| **Language** | Python 3.8+ |
| **Framework** | PySide6 (Qt for Python) |
| **Dependencies** | None beyond PySide6 |
| **License** | MIT |

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/Vuetify-XPath-Generator.git
cd Vuetify-XPath-Generator

2️⃣ Create a Virtual Environment (optional but recommended)
python -m venv .venv


Activate it:

Windows:

.venv\Scripts\activate


macOS/Linux:

source .venv/bin/activate

3️⃣ Install Dependencies
pip install PySide6


Reference: PySide6 on PyPI

4️⃣ Run the App
python vuetify_xpath_gui.py


🖥️ Usage

Paste the Vuetify dropdown HTML snippet in the “HTML Input” field

Enter:

Label text (e.g., Team Relation)

Option text (e.g., Admin)

Click Generate XPath

Copy your XPaths or use the Selenium Example tab


🧪 Example Output

Dropdown XPath

//label[contains(text(),'Team Relation')]/ancestor::div[contains(@class,'app-autocomplete') or contains(@class,'v-col')][1]//div[@role='combobox' and @aria-haspopup='menu'][1]


Option XPath

//div[@role='menu' or @role='listbox']//div[contains(@class,'v-list-item-title') and normalize-space(text())='Admin']


Selenium Example

dropdown = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//label[contains(text(),'Team Relation')]/ancestor::div[contains(@class,'app-autocomplete') or contains(@class,'v-col')][1]//div[@role='combobox' and @aria-haspopup='menu'][1]"))
)
dropdown.click()

option = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//div[@role='menu' or @role='listbox']//div[contains(@class,'v-list-item-title') and normalize-space(text())='Admin']"))
)
option.click()


⚙️ Build an Executable (Optional)

If you want to create a one-click .exe version (Windows):

pip install pyinstaller
pyinstaller --noconsole --onefile vuetify_xpath_gui.py


The executable will appear inside the dist/ folder.


🧑‍💻 Author

Abdullah Alassi
Software Engineer & QA Automation Developer
📍 Bremen, Germany
https://www.linkedin.com/in/abdullah-alassi-b121752b0/
https://github.com/AbdullahAlassi/
