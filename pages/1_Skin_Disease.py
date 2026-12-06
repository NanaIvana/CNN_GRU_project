import streamlit as st
import pandas as pd
import plotly.express as px
from PIL import Image
from app_utils import apply_theme, language_selector, tr, SKIN_CLASSES, classify_skin_image, demo_skin_prediction

apply_theme()
lang = language_selector()
st.title("◉  " + tr("skin", lang))
st.caption("ResNet18 · 5 classes · 224 × 224 RGB input")
st.markdown('<div class="glass-card"><p class="muted">Upload an image to inspect the classification workflow. The real checkpoint will be used automatically when installed.</p></div>', unsafe_allow_html=True)

uploaded = st.file_uploader(tr("upload", lang), type=["jpg", "jpeg", "png", "webp"])
if uploaded:
    image = Image.open(uploaded).convert("RGB")
    left, right = st.columns([0.9, 1.1], gap="large")
    with left:
        st.image(image, caption="Uploaded image", use_container_width=True)
        run = st.button(tr("predict", lang), type="primary", use_container_width=True)
    with right:
        if run:
            probs, status = classify_skin_image(image)
            is_demo = probs is None
            if is_demo:
                probs = demo_skin_prediction(image)
                st.info(tr("demo_notice", lang))
            else:
                st.success(tr("real_notice", lang))
            order = probs.argsort()[::-1]
            best = int(order[0])
            st.markdown("### Prediction result")
            st.metric("Predicted class", SKIN_CLASSES[best], f"{probs[best]*100:.1f}% confidence")
            result = pd.DataFrame({"Class": SKIN_CLASSES, "Score": probs})
            result = result.sort_values("Score", ascending=True)
            fig = px.bar(result, x="Score", y="Class", orientation="h", range_x=[0, 1], text=result["Score"].map(lambda x: f"{x:.1%}"))
            fig.update_layout(template="plotly_dark", height=380, margin=dict(l=8,r=8,t=20,b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", xaxis_title="Class score", yaxis_title="")
            fig.update_traces(marker_color="#28A9C5", textposition="outside", cliponaxis=False)
            st.plotly_chart(fig, use_container_width=True)
            if is_demo:
                st.warning("DEMO ONLY — this score is simulated and must not be interpreted as a medical or AI prediction.")
            st.caption(tr("image_warning", lang))
else:
    st.markdown('<div class="glass-card"><h3>Image analysis workspace</h3><p class="muted">Your uploaded image and model scores will appear here. Supported formats: JPG, JPEG, PNG and WEBP.</p></div>', unsafe_allow_html=True)

with st.expander("Model and data requirements"):
    st.write("Place `resnet18_skin_disease_best.pth` in `outputs/models/`. The model must be a torchvision ResNet18 with a five-output fully connected layer. Confirm the class order and image padding/normalization against the training notebook before enabling real inference.")
    st.write("Expected class order:")
    for i, name in enumerate(SKIN_CLASSES, 1):
        st.write(f"{i}. {name}")
