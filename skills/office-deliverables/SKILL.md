---
name: office-deliverables
description: >
  Produce Word, Excel and PowerPoint files from reviewed text and check every page as an image before delivery. Use when a client expects office formats. Do not use for the content itself, or for Markdown documents that stay in a repository.
license: MIT
metadata:
  version: "0.1.0"
  tags: "office, documents, delivery"
---

# Office Deliverables

## Steps

1. **Text first.** Write and review in Markdown. Convert only when the content is accepted.
2. **Generate with a script**, using open-source libraries (for example `python-docx`, `openpyxl`, `python-pptx`), so a correction means running it again.
3. **Use real styles**: headings, lists, table headers, page numbers. No headings made with bold text.
4. **Convert to PDF and look at every page** as an image (for example with LibreOffice in headless mode).
5. **Clean the file properties**: author, company, comments, tracked changes.

## Rules

- Word: one-page summary first, then the detail. Tables fit the page width.
- Excel: one table per sheet, frozen header row, filters, no hidden sheets, formulas instead of typed totals.
- PowerPoint: one message per slide, stated in the title. No text smaller than 14 pt.
- Set the document language so the spelling check works.
- If a tool is missing, deliver the Markdown and say what was not produced. Never claim a check you didn't make.
