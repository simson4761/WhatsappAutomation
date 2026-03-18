# WhatsApp Group Automator

A Python-based automation tool that extracts phone numbers from Excel spreadsheets and automatically creates WhatsApp groups using Selenium.

## 🚀 Features

- **Excel Extraction:** Automatically parses `.xlsx` files and identifies Indian phone numbers using Regex.  
- **Smart Filtering:** Removes duplicates and formats numbers to the standard 10-digit format.  
- **Bulk Processing:** Supports "chunking" large contact lists (e.g., 1000 contacts per group) to comply with WhatsApp limits.  
- **Real-time Progress:** Displays an estimated time of arrival (ETA), average time per contact, and a summary of successful/failed additions.  
- **Dynamic Group Naming:** Automatically appends indices to group names (e.g., `MyGroup_1`, `MyGroup_2`).  

## 🛠️ Prerequisites

Before running the script, ensure you have the following installed:

- Python 3.7+  
- Google Chrome Browser  
- ChromeDriver (must match your installed Chrome version)  

### Required Python Libraries

```bash
pip install selenium openpyxl
```

## ⚙️ Configuration

Open the script and update the following variables:

Update the `GROUP_NAME` to the name you want.


### Group Name
```python
GROUP_NAME = "Your_Group_Name"
```

### 📂 File Path

Update the `INPUT_FILE` path in the `extract_number()` function:

```python
INPUT_FILE = "/path/to/your/contacts.xlsx"
```

## 🚀 Usage Instructions

1.  **Prepare Excel**: Ensure your phone numbers are in the file. The script searches all cells, so column placement doesn't matter.
2.  **Run the Script**:
    ```bash
    python your_script_name.py
    ```
3.  **QR Authentication**: A Chrome window will open. Scan the QR code with your phone immediately.
4.  **Automation**: Once logged in, the script will take over and start creating groups.

## ⚠️ Important Disclaimer

> **Warning:** This tool is for educational purposes. 
> * **Account Risk**: Automated group creation can lead to your WhatsApp account being **permanently banned**.
> * **Rate Limiting**: Do not set delays too low; WhatsApp monitors for bot-like patterns.
> * **Contact Recognition**: WhatsApp Web usually requires numbers to be saved in your phone's address book to find them via the search bar.

---

## 🛠️ Troubleshooting

* **"No contacts found"**: Ensure the numbers are saved in your phone's contact list and synced with WhatsApp.
* **Element Not Found**: WhatsApp Web updates its UI frequently. You may need to update the XPATHs in the `create_group` function.


