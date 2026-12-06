import streamlit as st
from app_utils import load_css, page_header, t

load_css()
page_header("DeepVision Studio", t("tagline"))
st.markdown(f"""
<div class="hero">
 <div class="eyebrow">{t('modules')}</div>
 <h1>From visual patterns<br/>to future signals.</h1>
 <p>{t('intro')}</p>
 <p style="font-size:.88rem;color:#77D0DF;font-weight:700">{t('project')} · MASTER 2 DATA SCIENCE</p>
</div>
""", unsafe_allow_html=True)
st.write("")
a,b = st.columns(2, gap="large")
with a:
 st.markdown(f'<div class="glass"><div class="eyebrow">01 · COMPUTER VISION</div><h2>◉ {t("skin")}</h2><p class="muted">{t("skin_desc")}</p><div style="color:#62C8D9;font-weight:700">RESNET18 · 5 CLASSES</div></div>',unsafe_allow_html=True)
 st.page_link("pages/2_Skin.py", label=t("explore")+" · Skin", icon=":material/biotech:")
with b:
 st.markdown(f'<div class="glass"><div class="eyebrow">02 · TIME-SERIES FORECASTING</div><h2>⌁ {t("stock")}</h2><p class="muted">{t("stock_desc")}</p><div style="color:#62C8D9;font-weight:700">GRU · 20 TRADING SESSIONS</div></div>',unsafe_allow_html=True)
 st.page_link("pages/3_Stock.py", label=t("explore")+" · MCD", icon=":material/monitoring:")
st.write("")
st.markdown(f'<div class="glass"><div class="eyebrow">WHY THIS PROJECT</div><h3>Turning trained models into usable tools</h3><p class="muted">{t("about_text")}</p></div>',unsafe_allow_html=True)
