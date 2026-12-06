import streamlit as st
import pandas as pd
import plotly.express as px
from PIL import Image
from app_utils import load_css, page_header, t, SKIN_CLASSES, run_cnn, locate_first, MODEL_DIR_CANDIDATES

load_css()
page_header(t("skin"), "Fine-tuned ResNet18 · 5 dataset classes · RGB image input", icon=":material/dermatology:")
uploaded = st.file_uploader(t("upload"), type=["jpg","jpeg","png","webp"])
if uploaded:
 image = Image.open(uploaded).convert("RGB")
 left,right = st.columns([.88,1.12],gap="large")
 with left:
  st.markdown('<div class="glass">',unsafe_allow_html=True)
  st.image(image,use_container_width=True)
  st.markdown('</div>',unsafe_allow_html=True)
  go = st.button(t("classify"),type="primary",use_container_width=True)
 with right:
  if go:
   probs, path, error = run_cnn(image)
   if probs is None:
    st.error(t("demo_note") if error is None else f"Could not load CNN checkpoint: {error}")
    st.caption("Expected one of: resnet18_skin_disease_best.pth or resnet18_finetuned_best.pth")
   else:
    order = probs.argsort()[::-1]
    best = int(order[0])
    st.success(t("real_note"))
    st.markdown(f'<div class="glass"><div class="eyebrow">{t("predicted")}</div><h2 style="font-size:1.8rem;margin:.4rem 0">{SKIN_CLASSES[best]}</h2><div style="font-size:1.45rem;color:#6ED6C6;font-weight:750">{probs[best]*100:.1f}% <span style="font-size:.9rem;color:#AFC3D7">{t("confidence")}</span></div></div>',unsafe_allow_html=True)
    df = pd.DataFrame({"Class": SKIN_CLASSES, "Probability": probs})
    df = df.sort_values("Probability", ascending=True)
    df["Score"] = df["Probability"].map(lambda value: f"{value:.1%}")
    fig = px.bar(
        df, x="Probability", y="Class", orientation="h", text="Score",
        range_x=[0, 1], color="Probability",
        color_continuous_scale=[[0, "#31516B"], [0.55, "#168BA5"], [1, "#59D5C2"]],
        hover_data={"Probability": ":.1%", "Score": False}
    )
    fig.update_traces(textposition="outside", cliponaxis=False, marker_line_width=0,
                      textfont=dict(size=12, color="#EAF4FA"),
                      hovertemplate="<b>%{y}</b><br>Probability: %{x:.1%}<extra></extra>")
    fig.update_layout(
        template="plotly_dark", height=360,
        margin=dict(l=8, r=48, t=12, b=12),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(title="Class probability", tickformat=".0%", range=[0, 1.08],
                   showgrid=True, gridcolor="rgba(174,199,218,.12)", zeroline=False),
        yaxis=dict(title="", tickfont=dict(size=11), showgrid=False),
        coloraxis_showscale=False, showlegend=False,
        font=dict(color="#DCE8F2", family="Inter, sans-serif"),
        bargap=0.34
    )
    st.markdown(f"#### {t('scores')}")
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    st.caption(t("warning_skin"))
else:
 st.markdown('<div class="glass"><h3>Image analysis workspace</h3><p class="muted">Upload a JPG, PNG or WEBP image. The prediction and class-score visualization will appear here.</p></div>',unsafe_allow_html=True)
