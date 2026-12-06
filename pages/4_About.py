import streamlit as st
from app_utils import load_css, page_header, t
load_css()
page_header(t("about_title"),t("about_text"))
a,b=st.columns(2,gap="large")
with a:
 st.markdown(f'<div class="glass"><div class="eyebrow">01 · COMPUTER VISION</div><h2>◉ {t("about_skin")}</h2><p class="muted">{t("about_skin_text")}</p><h3>Five image categories</h3><ul><li>Acne and Rosacea</li><li>Actinic Keratosis and related lesions</li><li>Atopic Dermatitis</li><li>Cellulitis and Impetigo</li><li>Eczema</li></ul></div>',unsafe_allow_html=True)
with b:
 st.markdown(f'<div class="glass"><div class="eyebrow">02 · FINANCIAL TIME SERIES</div><h2>⌁ {t("about_stock")}</h2><p class="muted">{t("about_stock_text")}</p><h3>Forecast design</h3><ul><li>60 historical trading sessions</li><li>Daily returns as model input</li><li>20 future trading sessions</li><li>Adjusted closing-price reconstruction</li></ul></div>',unsafe_allow_html=True)
st.write("")
st.markdown('<div class="glass"><div class="eyebrow">PROJECT OBJECTIVE</div><h3>From model development to practical inference</h3><p class="muted">The notebooks document dataset preparation, exploratory analysis, model training, validation and evaluation. This application provides an interface for using the saved models and communicating their outputs clearly.</p></div>',unsafe_allow_html=True)
