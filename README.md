# 自動化測試專案 (QA Engineer Assessment)

這是針對自動化測試工程師面試的 Part 1 實作，使用 Python + Selenium + Pytest。

## 1. 安裝環境 (Installation)

請開啟終端機 (Terminal) 並切換到本專案資料夾，執行以下指令來安裝所有需要的套件：

```bash
pip install -r requirements.txt

---

# Part 2: Bug Report

## Title (標題)
**[Bug] Validation error is displayed via browser Alert instead of inline red text**

## Severity & Priority (嚴重性與優先級)
* **Severity: Minor** (It doesn\'t crash the app, but it looks unprofessional and interrupts the user flow.)
* **Priority: Medium** (The spec clearly stated "no alerts," so we should fix this to match the requirements.)

## Pre-conditions & Steps to Reproduce (前置條件與重現步驟)
**Pre-conditions:**
1.  I have some items in my cart and I\'m on the Cart page ready to checkout.

**Steps:**
1.  Click the "Place Order" button.
2.  Do not enter "Name" and "Credit card" columns.
3.  Click the "Purchase" button.

## Expected Result vs. Actual Result (預期結果 vs. 實際結果)
* **Expected Result:** According to the spec: "I expected to see red error text right under the input boxes (as per the spec)."
* **Actual Result:** A native browser Alert pops up with the message "A native browser alert popped up saying \"Please fill out Name and Creditcard\". This forces the user to click \"OK\" before they can do anything else."

## (Optional) Improvement Suggestion
1.  The native alert feels a bit outdated (and annoying).
    It would be better if we could just use some simple JavaScript to show/hide a `<span class="error">` message below the fields.