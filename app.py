# ============================================================
#  Suchi2Sheet — Voter List OCR → Clean CSV/Excel
#  Run: streamlit run app.py
# ============================================================

import base64
import io
import os
import tempfile
from pathlib import Path

import pandas as pd
import streamlit as st
from PIL import Image
from docstrange import DocumentExtractor

# ============================================================
# 1. LOGO HELPERS (PNG / JPG / SVG / ICO — sab supported)
# ============================================================
LOGO_DIR = Path(__file__).parent / "assets"
LOGO_EXTENSIONS = [".png", ".svg", ".jpg", ".jpeg", ".ico"]

MIME_MAP = {
    ".png": "image/png",
    ".svg": "image/svg+xml",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".ico": "image/x-icon",
}


def find_logo():
    if not LOGO_DIR.exists():
        return None
    for ext in LOGO_EXTENSIONS:
        p = LOGO_DIR / f"logo{ext}"
        if p.exists():
            return p
    return None


def logo_to_base64(path):
    data = path.read_bytes()
    mime = MIME_MAP.get(path.suffix.lower(), "image/png")
    return base64.b64encode(data).decode(), mime


def logo_to_pil(path):
    ext = path.suffix.lower()
    if ext == ".svg":
        return None
    try:
        img = Image.open(path)
        return img.convert("RGBA") if img.mode != "RGBA" else img
    except Exception:
        return None


def get_page_icon():
    logo = find_logo()
    if logo is None:
        return "📄"
    if logo.suffix.lower() == ".svg":
        return str(logo)
    pil = logo_to_pil(logo)
    return pil if pil is not None else str(logo)


def get_header_logo_html():
    logo = find_logo()
    if logo is None:
        return '<span class="icon">📄</span>'
    b64, mime = logo_to_base64(logo)
    return (
        f'<img src="data:{mime};base64,{b64}" '
        f'class="header-logo" alt="Suchi2Sheet">'
    )


# ============================================================
# 2. PAGE CONFIG (Favicon)
# ============================================================
st.set_page_config(
    page_title="Suchi2Sheet — Voter List OCR → CSV/Excel",
    page_icon=get_page_icon(),
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# 3. CUSTOM CSS
# ============================================================
st.markdown("""
<style>
html, body, [class*="css"] {
    font-family: 'Source Sans Pro', -apple-system, BlinkMacSystemFont, sans-serif;
    color: #262730;
}
.stApp { background-color: #FFFFFF; }
.block-container { max-width: 1100px; padding: 2rem 2rem 3rem 2rem; }

/* HEADER */
.app-header {
    display: flex; align-items: center; gap: 14px; margin-bottom: 6px;
}
.app-header .icon { font-size: 2.4rem; }
.header-logo {
    height: 52px; width: auto; max-width: 52px;
    object-fit: contain; border-radius: 8px;
}
.app-header h1 {
    font-size: 2rem; font-weight: 700;
    margin: 0; color: #262730; line-height: 1.2;
}
.app-subtitle {
    font-size: 1rem; color: #6C757D;
    margin: 0 0 24px 0; line-height: 1.5;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #F0F2F6;
    border-right: 1px solid #E1E4E8;
}
.sidebar-title {
    font-size: 1.05rem; font-weight: 700;
    color: #262730; margin-bottom: 0.5rem;
}
.sidebar-label {
    font-size: 0.85rem; font-weight: 600;
    color: #495057; margin-bottom: 4px; display: block;
}

/* UPLOAD */
[data-testid="stFileUploader"] {
    border: 2px dashed #CCCCCC;
    border-radius: 12px; padding: 1.5rem;
    background-color: #FFFFFF;
    transition: all 0.2s ease;
}
[data-testid="stFileUploader"]:hover {
    border-color: #0068C9;
    background-color: #F8FBFF;
}

/* BUTTONS */
.stButton > button {
    width: 100%; height: 3rem;
    font-size: 1rem; font-weight: 600;
    border-radius: 8px; border: none;
    background-color: #0068C9; color: #FFFFFF;
    transition: all 0.2s ease;
}
.stButton > button:hover {
    background-color: #0056A8;
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(0, 104, 201, 0.25);
}
.stButton > button:disabled {
    background-color: #B8C4CE; cursor: not-allowed;
    transform: none; box-shadow: none;
}
.stDownloadButton > button {
    width: 100%; height: 2.75rem; font-weight: 600;
    border-radius: 8px; border: 2px solid #0068C9;
    background-color: #FFFFFF; color: #0068C9;
}
.stDownloadButton > button:hover {
    background-color: #0068C9; color: #FFFFFF;
}

/* BANNERS */
.success-banner {
    background-color: #D4EDDA; color: #155724;
    border-left: 5px solid #28A745;
    border-radius: 8px; padding: 1rem 1.25rem;
    font-weight: 600; display: flex; align-items: center;
    gap: 10px; margin-bottom: 1rem;
}
.success-banner .count { font-weight: 700; color: #0B5D1E; }

.error-banner {
    background-color: #F8D7DA; color: #721C24;
    border-left: 5px solid #DC3545;
    border-radius: 8px; padding: 1rem 1.25rem;
    display: flex; align-items: flex-start;
    gap: 10px; margin-bottom: 1rem;
}
.error-banner .title {
    font-weight: 700; display: block; margin-bottom: 4px;
}

.info-box {
    background-color: #E8F4FD; color: #0C5460;
    border-left: 4px solid #0068C9;
    border-radius: 8px; padding: 0.85rem 1rem;
    font-size: 0.88rem; line-height: 1.5; margin-top: 1rem;
}

.disclaimer {
    font-size: 0.82rem; color: #6C757D;
    background-color: #FFF9E6;
    border-left: 4px solid #FFC107;
    padding: 0.75rem 1rem;
    border-radius: 8px; margin-top: 1rem; line-height: 1.5;
}

.section-title {
    font-size: 1.15rem; font-weight: 600;
    color: #262730; margin: 1.25rem 0 0.75rem 0;
    display: flex; align-items: center; gap: 8px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E1E4E8;
    border-radius: 10px; overflow: hidden;
}
[data-testid="stDataFrame"] thead tr th {
    background-color: #F0F2F6 !important;
    color: #262730 !important;
    font-weight: 700 !important;
}

@media (max-width: 768px) {
    .block-container { padding: 1rem; }
    .app-header h1 { font-size: 1.5rem; }
    .header-logo { height: 40px; max-width: 40px; }
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 4. SIDEBAR — Logo + Settings
# ============================================================
with st.sidebar:
    logo_path = find_logo()
    if logo_path is not None:
        try:
            st.logo(str(logo_path), size="large")
        except Exception:
            st.image(str(logo_path), width=140)

    st.markdown('<div class="sidebar-title">⚙️ SETTINGS</div>',
                unsafe_allow_html=True)

    st.markdown('<span class="sidebar-label">Input ka type chunein</span>',
                unsafe_allow_html=True)
    input_mode = st.selectbox(
        "Input ka type chunein",
        ["File Upload", "URL / Website Link"],
        label_visibility="collapsed",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    local_gpu = st.checkbox(
        "Local GPU mode (privacy)",
        value=False,
        help="100% local processing ke liye NVIDIA GPU + CUDA chahiye.",
    )

    st.markdown("""
    <div class="info-box">
        ℹ️ <strong>Privacy tip:</strong> Voter data sensitive ho to
        Local GPU mode use karein. Warna cloud mode fastest hai.
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# 5. HEADER
# ============================================================
st.markdown(f"""
<div class="app-header">
    {get_header_logo_html()}
    <h1>Suchi2Sheet</h1>
</div>
<p class="app-subtitle">
    Voter list, Form 20, polling center list, 2003 voter list —
    PDF, scan image, DOCX, XLSX, PPTX ya URL upload karein.
    Tool OCR karke clean CSV / Excel mein convert kar dega.
</p>
""", unsafe_allow_html=True)

# ============================================================
# 6. INPUT AREA
# ============================================================
uploaded = None
url = ""

if input_mode == "File Upload":
    st.markdown('<div class="section-title">📤 File Upload Karein</div>',
                unsafe_allow_html=True)
    uploaded = st.file_uploader(
        "PDF / Image / Excel / Word file yahan drop karein",
        type=["pdf", "png", "jpg", "jpeg", "tif", "tiff", "bmp",
              "docx", "xlsx", "pptx"],
        label_visibility="collapsed",
    )
else:
    st.markdown('<div class="section-title">🌐 URL Paste Karein</div>',
                unsafe_allow_html=True)
    url = st.text_input(
        "PDF / image / webpage ka direct URL paste karein",
        placeholder="https://example.com/voter-list.pdf",
        label_visibility="collapsed",
    )

# ============================================================
# 7. PROCESS BUTTON
# ============================================================
has_input = (uploaded is not None) or (bool(url.strip()))
run = st.button("🚀  Process karein", disabled=not has_input,
                use_container_width=True)


# ============================================================
# 8. CSV → DataFrame Helper
# ============================================================
def csv_to_df(csv_data):
    if csv_data is None:
        return pd.DataFrame()
    if isinstance(csv_data, pd.DataFrame):
        return csv_data
    if isinstance(csv_data, list):
        if csv_data and isinstance(csv_data[0], pd.DataFrame):
            return pd.concat(csv_data, ignore_index=True)
        return pd.DataFrame(csv_data)
    if isinstance(csv_data, dict):
        return pd.DataFrame(csv_data)
    if isinstance(csv_data, str):
        text = csv_data.strip()
        if not text:
            return pd.DataFrame()
        for sep in [",", ";", "\t", "|"]:
            try:
                return pd.read_csv(io.StringIO(text), sep=sep)
            except Exception:
                continue
        return pd.DataFrame({"raw_output": [text]})
    return pd.DataFrame()


# ============================================================
# 9. PROCESS LOGIC
# ============================================================
if run:
    with st.spinner("Suchi2Sheet document process kar raha hai..."):
        temp_path = None
        source_name = "document"

        try:
            extractor = (DocumentExtractor(gpu=True) if local_gpu
                         else DocumentExtractor())

            if uploaded is not None:
                suffix = Path(uploaded.name).suffix or ".pdf"
                with tempfile.NamedTemporaryFile(
                    delete=False, suffix=suffix
                ) as tmp:
                    tmp.write(uploaded.getvalue())
                    temp_path = tmp.name
                result = extractor.extract(temp_path)
                source_name = uploaded.name
            else:
                result = extractor.extract(url.strip())
                source_name = url.strip().split("/")[-1] or "webpage"

            csv_data = result.extract_csv()
            df = csv_to_df(csv_data)

            if df.empty:
                st.markdown("""
                <div class="error-banner">
                    <span style="font-size:1.3rem;">❌</span>
                    <div>
                        <span class="title">CSV table nahi mila.</span>
                        Document mein table/columns clear nahi hain,
                        ya scan blurry hai. 300 DPI par dobara try karein.
                    </div>
                </div>
                """, unsafe_allow_html=True)
                st.stop()

            # Clean
            df = df.dropna(how="all").reset_index(drop=True)
            df = df.loc[:, ~df.columns.astype(str).str.match(r"^Unnamed: \d+$")]
            df = df.dropna(axis=1, how="all")

            # Success banner
            st.markdown(f"""
            <div class="success-banner">
                <span style="font-size:1.3rem;">✅</span>
                <span>Suchi2Sheet complete —
                    <span class="count">{len(df)} rows</span>,
                    <span class="count">{len(df.columns)} columns</span>
                </span>
            </div>
            """, unsafe_allow_html=True)

            # Preview
            st.markdown('<div class="section-title">🔍 Preview</div>',
                        unsafe_allow_html=True)
            st.dataframe(df, use_container_width=True, height=420)

            # Downloads
            csv_bytes = df.to_csv(index=False).encode("utf-8-sig")
            excel_buf = io.BytesIO()
            with pd.ExcelWriter(excel_buf, engine="openpyxl") as writer:
                df.to_excel(writer, index=False,
                            sheet_name="Suchi2Sheet_Data")
            excel_bytes = excel_buf.getvalue()

            c1, c2 = st.columns(2)
            with c1:
                st.download_button(
                    "⬇️  CSV download karein",
                    data=csv_bytes,
                    file_name=f"Suchi2Sheet_{Path(source_name).stem}.csv",
                    mime="text/csv",
                    use_container_width=True,
                )
            with c2:
                st.download_button(
                    "⬇️  Excel download karein",
                    data=excel_bytes,
                    file_name=f"Suchi2Sheet_{Path(source_name).stem}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument."
                         "spreadsheetml.sheet",
                    use_container_width=True,
                )

            st.markdown("""
            <div class="disclaimer">
                ⚠️ <strong>Note:</strong> OCR mein 100% accuracy guarantee
                nahi hoti. Download se pehle preview verify karein.
            </div>
            """, unsafe_allow_html=True)

        except Exception as e:
            st.markdown(f"""
            <div class="error-banner">
                <span style="font-size:1.3rem;">❌</span>
                <div>
                    <span class="title">Processing error</span>
                    {str(e)}
                </div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("""
            <div class="info-box">
                💡 <strong>Tip:</strong> GPU mode fail ho raha hai to
                checkbox band karke cloud mode try karein.
            </div>
            """, unsafe_allow_html=True)

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)