<!-- ============================================================ -->
<!--                    SUCHI2SHEET README                         -->
<!-- ============================================================ -->

<div align="center">

<img src="assets/web-app-manifest-192x192.png" alt="Suchi2Sheet Logo" width="140" height="140" />

# Suchi2Sheet

### 📄 Voter List OCR → Clean CSV & Excel

**Ek zero-code tool jo scanned voter lists, Form 20, polling center lists aur election PDFs ko clean, column-wise CSV/Excel mein convert karta hai.**

[![Made with Python](https://img.shields.io/badge/Made%20with-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Powered by DocStrange](https://img.shields.io/badge/Powered%20by-DocStrange-0068C9?style=for-the-badge)](https://github.com/NanoNets/docstrange)
[![License: MIT](https://img.shields.io/badge/License-MIT-28A745?style=for-the-badge)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-FFC107?style=for-the-badge)](CONTRIBUTING.md)
[![India](https://img.shields.io/badge/Made%20in-India%20🇮🇳-FF9933?style=for-the-badge)](https://en.wikipedia.org/wiki/India)

[🚀 Quick Start](#-quick-start) · [✨ Features](#-features) · [🖼️ Screenshots](#️-screenshots) · [📖 Usage](#-usage) · [🤝 Contributing](#-contributing)

</div>

---

## 🌟 What is Suchi2Sheet?

**Suchi2Sheet** (सूची = list/roll + 2Sheet = to sheet) ek simple, powerful tool hai jo Indian election documents ko digital banata hai.

Aap PDF, scanned image, DOCX, XLSX, PPTX ya kisi bhi URL se data upload karein — tool **AI-powered OCR** se tables extract karke **clean CSV ya Excel file** bana deta hai. No coding. No complicated setup. Just drag, drop, and download.

> 🎯 **Kis Kaam Aata Hai?**
> - 📋 **Voter List (Electoral Roll)** — scanned pages se voter data
> - 🗳️ **Form 20** — booth-wise voting data
> - 🏢 **Polling Center List** — center details
> - 📜 **2003 Voter List** — purani voter rolls
> - 📊 **Kisi Bhi Election PDF** — jo bhi table ho

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🎯 Core Capabilities
- 🔍 **AI-powered OCR** — Hindi & English dono
- 📄 **Multi-format input** — PDF, PNG, JPG, DOCX, XLSX, PPTX
- 🌐 **URL support** — kisi bhi website ka direct link
- 📊 **Smart table extraction** — column-wise clean data
- 🧹 **Auto cleaning** — empty rows/columns hataata hai
- ⬇️ **CSV + Excel export** — dono formats

</td>
<td width="50%">

### 🎨 User Experience
- 🚀 **One-click launch** — `.bat` file se turant start
- 🖥️ **Desktop app (EXE)** — bina Python ke chale
- ☁️ **Cloud deployment** — shareable link
- 🎨 **Custom logo** — favicon + header + sidebar + EXE icon
- 📱 **Responsive UI** — mobile, tablet, desktop
- 🌙 **Dark mode** — system theme follow karta hai

</td>
</tr>
</table>

---

## 🖼️ Screenshots

<!--
  Screenshots add karne ke liye:
  1. docs/screenshots/ folder banayein
  2. Ye 4 files upload karein:
     - home-upload.png
     - home-url.png
     - processing.png
     - result.png
  3. Neeche wale comment ko hata dein
-->

<!--
<div align="center">

### 🏠 Home Screen

| **Upload Mode** | **URL Mode** |
|:---:|:---:|
| ![Home Screen](docs/screenshots/home-upload.png) | ![URL Mode](docs/screenshots/home-url.png) |
| *File upload ke saath* | *URL paste ke saath* |

### 🔍 Processing & Results

| **Processing** | **Preview & Download** |
|:---:|:---:|
| ![Processing](docs/screenshots/processing.png) | ![Result](docs/screenshots/result.png) |
| *OCR chal raha hai* | *Clean table + download buttons* |

</div>
-->

> 📸 **Screenshots jaldi aa rahe hain!** Tab tak tool ka live demo dekhne ke liye niche Quick Start follow karein.

---

## 🚀 Quick Start

### 📋 Prerequisites

Before you begin, make sure you have:

- ✅ **Python 3.10+** — [Download](https://www.python.org/downloads/)
- ✅ **Git** (optional) — [Download](https://git-scm.com/)
- ✅ **4 GB RAM** (minimum), **8 GB recommended**
- ✅ **Internet connection** (cloud mode ke liye)

### ⚡ 3-Minute Setup

```bash
# 1. Repository clone karein
git clone https://github.com/KumarNarendra0619/Suchi2Sheet.git
cd Suchi2Sheet

# 2. Dependencies install karein
pip install -r requirements.txt

# 3. Tool run karein
streamlit run app.py
```

Browser automatically khul jayega: **`http://localhost:8501`** 🎉

### 🖱️ One-Click Launch (Windows)

1. `Start_Suchi2Sheet.bat` par **double-click** karein
2. Tool ready! Browser khud khul jayega

---

## 🎮 Usage

### 📤 Input Methods

<table>
<tr>
<th>Method</th>
<th>Kaise Use Karein</th>
<th>Best For</th>
</tr>
<tr>
<td>📁 <strong>File Upload</strong></td>
<td>File drag-and-drop karein ya browse karein</td>
<td>Local files (PDF, images)</td>
</tr>
<tr>
<td>🌐 <strong>URL Paste</strong></td>
<td>Direct link paste karein</td>
<td>Website se PDF/image</td>
</tr>
</table>

### 🔄 Step-by-Step Process

```
┌─────────────────┐
│  1. Input Type  │  ← Dropdown se chunein (File / URL)
│     Select      │
└────────┬────────┘
         ▼
┌─────────────────┐
│  2. File Upload │  ← Drag-and-drop ya URL paste
│     or URL      │
└────────┬────────┘
         ▼
┌─────────────────┐
│  3. Click       │  ← "🚀 Process karein" button
│     Process     │
└────────┬────────┘
         ▼
┌─────────────────┐
│  4. Preview     │  ← Table verify karein
│     Table       │
└────────┬────────┘
         ▼
┌─────────────────┐
│  5. Download    │  ← CSV ya Excel download
│  CSV / Excel    │
└─────────────────┘
```

### 💡 Pro Tips

- **📸 Scan Quality:** Voter list ko **300 DPI** par scan karein — best OCR results
- **📄 One Page at a Time:** Pehle 1 page par test karein, phir poora document
- **🔍 Verify Data:** OCR mein 100% accuracy nahi hoti — download se pehle preview check karein
- **⚡ Cloud Mode:** Fastest hai, par sensitive data ke liye local GPU mode use karein
- **🎨 Custom Logo:** `assets/web-app-manifest-192x192.png` rakhein (ya apna logo `assets/` folder mein)

---

## 🛠️ Tech Stack

<div align="center">

| Category | Technologies |
|:---:|:---|
| **Frontend** | ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) ![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white) ![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white) |
| **Backend** | ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white) |
| **OCR Engine** | ![DocStrange](https://img.shields.io/badge/DocStrange-0068C9?logo=ai&logoColor=white) ![Tesseract](https://img.shields.io/badge/Tesseract-4A4A4A?logo=google&logoColor=white) |
| **Image Processing** | ![Pillow](https://img.shields.io/badge/Pillow-3776AB?logo=python&logoColor=white) ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white) |
| **Export** | ![OpenPyXL](https://img.shields.io/badge/OpenPyXL-217346?logo=microsoftexcel&logoColor=white) |

</div>

---

## 📁 Project Structure

```text
Suchi2Sheet/
│
├── 📄 app.py                    # Main application (Streamlit + OCR logic)
├── 📄 requirements.txt          # Python dependencies
├── 📄 Start_Suchi2Sheet.bat     # One-click launcher (Windows)
├── 📄 README.md                 # You are reading this!
├── 📄 LICENSE                   # MIT License
│
├── 📁 assets/                   # Static assets
│   ├── 🖼️ Logo3D.png            # Main 3D logo
│   ├── 🖼️ web-app-manifest-192x192.png  # README logo (used above)
│   ├── 🖼️ logo.svg              # Vector logo
│   ├── 🖼️ logo-96x96.png        # Small logo
│   ├── 🖼️ favicon-Logo.png      # Favicon
│   └── 🖼️ logo.ico              # EXE icon
│
├── 📁 docs/                     # Documentation (optional)
│   └── 📁 screenshots/          # App screenshots (jab upload karein)
│
└── 📁 dist/                     # Build output (EXE, when built)
    └── Suchi2Sheet.exe          # Standalone desktop app
```

---

## 🎯 Use Cases

### 🗳️ Election Data Management

> Electoral data ko digital banayein — voter lists, booth data, polling center details.

### 📊 Data Analysis & Research

> Researchers, journalists, aur analysts ke liye — election documents ko structured data mein convert karein.

### 🏛️ Government & NGO Work

> Local administration aur NGOs ke liye — paper records ko searchable digital format mein le jayein.

### 📚 Historical Data Preservation

> 2003 ya usse purani voter lists ko modern format mein preserve karein.

---

## 🌐 Deployment Options

<table>
<tr>
<td align="center" width="33%">

### 🖥️ Local Desktop
**Zero setup**

```bash
streamlit run app.py
```

**Best for:** Personal use, privacy

</td>
<td align="center" width="33%">

### 📦 Desktop EXE
**No Python needed**

```bash
streamlit-desktop-app build app.py \
  --name Suchi2Sheet \
  --icon=assets/logo.ico
```

**Best for:** Sharing with non-technical users

</td>
<td align="center" width="33%">

### ☁️ Cloud Link
**Share with anyone**

1. Push to GitHub
2. Deploy on [Streamlit Cloud](https://share.streamlit.io)
3. Share URL

**Best for:** Team collaboration

</td>
</tr>
</table>

---

## ⚠️ Important Notes

### 🔒 Privacy

- **Cloud Mode:** Document processing ke liye data cloud par ja sakta hai
- **Local GPU Mode:** 100% offline processing (requires NVIDIA GPU + CUDA)
- **Sensitive Data:** Voter lists ke liye local mode ya EXE recommended

### 🎯 Accuracy

- OCR mein **100% accuracy guarantee nahi** hoti
- Scan quality matter karta hai — **300 DPI recommended**
- Hamesha **preview verify karein** download se pehle

### 🚫 Limitations

- ❌ **Shapefiles (`.shp`)** supported nahi — GIS tools (QGIS) use karein
- ❌ **100% offline CPU** mode nahi (GPU ya cloud chahiye)
- ❌ **Handwriting** accurately nahi padhta (printed text best)

---

## 🤝 Contributing

Contributions welcome hain! 🎉

### Kaise Contribute Karein

1. **Fork** karein repository ko
2. **Create a branch** — `git checkout -b feature/AmazingFeature`
3. **Commit changes** — `git commit -m 'Add some AmazingFeature'`
4. **Push to branch** — `git push origin feature/AmazingFeature`
5. **Open Pull Request**

### Contribution Ideas

- 🐛 **Bug Fixes** — koi bug mila? fix karein
- ✨ **New Features** — naya feature add karein
- 📖 **Documentation** — README improve karein
- 🌐 **Translations** — Hindi, Tamil, Telugu, Bengali support
- 🎨 **UI/UX Improvements** — design better karein
- 🧪 **Tests** — test cases add karein

### Guidelines

- Clean code likhein (PEP 8 follow karein)
- Comments add karein
- Test karein changes ko
- Update README agar naya feature add karein

---

## 📝 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2024 Suchi2Sheet Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## 🙏 Acknowledgments

<div align="center">

**Made with ❤️ for India 🇮🇳**

Special thanks to:

| Project | What It Does |
|---|---|
| [**DocStrange**](https://github.com/NanoNets/docstrange) | AI-powered OCR engine |
| [**Streamlit**](https://streamlit.io) | Beautiful Python UI framework |
| [**Tesseract OCR**](https://github.com/tesseract-ocr/tesseract) | Open-source OCR |
| [**Pillow**](https://python-pillow.org) | Image processing |
| [**Pandas**](https://pandas.pydata.org) | Data manipulation |

</div>

---

## 📞 Contact & Support

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/KumarNarendra0619/Suchi2Sheet)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:your-email@example.com)

**Questions? Suggestions? Bugs?**

[Open an Issue](https://github.com/KumarNarendra0619/Suchi2Sheet/issues/new) · [Start a Discussion](https://github.com/KumarNarendra0619/Suchi2Sheet/discussions)

</div>

---

<div align="center">

### ⭐ Agar Suchi2Sheet pasand aaya to star zaroor dein!

**Har star is tool ko aur log tak pahunchata hai**

---

**⬆️ [Back to Top](#suchi2sheet)**

Made with ❤️ and ☕ by the Suchi2Sheet community

</div>
