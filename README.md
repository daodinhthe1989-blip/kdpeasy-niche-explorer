# 🔍 KDPEasy Niche Explorer

A free VIP gift tool from KDPEasy Studio.

**300 curated KDP niches** with competition + demand + comp titles + why-it-sells reasoning, plus a **combinator** for fresh idea generation and a **5-step verification workflow** so customers know exactly how to double-check on Amazon.

**Live app:** https://kdpeasy-niche-explorer.streamlit.app

---

## 🇻🇳 Hướng dẫn deploy (dành cho anh chủ tool)

### Bước 1 — Tạo repo mới trên GitHub
1. Mở https://github.com/new
2. **Repository name:** `kdpeasy-niche-explorer`
3. **Public** ✅
4. ✅ Tick "Add a README file"
5. Bấm **Create repository**

### Bước 2 — Upload **5 file** vào repo
Trong repo vừa tạo, bấm **Add file → Upload files**, kéo cả **5 file** trong thư mục `C:\Users\Admin\Downloads\KDPEasy-Niche-Explorer\`:

- `app.py`
- `niches_data.py` ← **file mới, đừng quên**
- `requirements.txt`
- `runtime.txt`
- `README.md`

Bấm **Commit changes**.

> ⚠️ Tool này khác các tool trước — có **2 file Python** thay vì 1. `niches_data.py` chứa toàn bộ 300 niches, `app.py` là UI. Cả 2 file đều cần upload.

### Bước 3 — Deploy lên Streamlit Cloud
1. Mở https://share.streamlit.io
2. Bấm **Create app → Deploy a public app from GitHub**
3. **Repository:** `daodinhthe1989-blip/kdpeasy-niche-explorer`
4. **Branch:** `main`
5. **Main file path:** `app.py`
6. **App URL:** `kdpeasy-niche-explorer`
7. Bấm **Deploy**

Đợi ~2 phút. Mật khẩu vào tool: **`KDPGIFT2026`**

---

## 🇺🇸 How customers use it

### The 4-tab workflow

**Tab 1 — Browse & Filter**
- Filter by category (7 categories), competition (LOW/MED/HIGH), demand (LOW/MED/HIGH), and search keywords
- Sort automatically shows HIGH demand + LOW competition first (hidden gems)
- Save any niche to your Favorites list with one click

**Tab 2 — Niche Combinator**
- Pick book category + audience + theme + season
- Get 12 fresh niche ideas from smart templates
- Great for brainstorming a unique angle nobody else has

**Tab 3 — My Favorites**
- All saved niches in one clean table
- Export as CSV for your publishing roadmap
- Use as a shortlist to research further

**Tab 4 — How to Research**
- 5-step Amazon verification workflow
- Exact BSR thresholds and competition counts
- Go/no-go decision criteria

### Honest positioning

This tool is **not real-time Amazon data** — think of the 300 niches as a **curated starting point** hand-researched July 2026.

Amazon shifts weekly. Always run the 5-step verification (Tab 4) before you commit to a book.

That said, the library gives you a **massive head start** compared to searching Amazon blind. Most creators say the hardest part isn't verifying niches — it's finding candidate niches to verify. This library solves that.

### Perfect workflow
1. Filter for 🟢 LOW competition + 🔴 HIGH demand
2. Save 10-20 candidates to Favorites
3. Export to CSV
4. Run 5-step Amazon check on top 3-5
5. Publish the ones that pass ✅

---

## 🛠️ Tech stack
- **Streamlit** — UI framework
- **pandas** — CSV export for favorites

No paid APIs. No AI. Just curated data + smart filters.

---

Made with ❤️ by **KDPEasy Studio** as a thank-you to our VIP list.

*Data curated July 2026. Verify on Amazon before publishing.*
