import streamlit as st
from predict import load_model, predict_top_3

from nlp_parser import nlp_extract_parameters
import pdfplumber
import pytesseract
from PIL import Image
import re


# =====================================================
# TESSERACT PATH
# =====================================================

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Crop Recommendation System",
    page_icon="🌾",
    layout="wide"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(to right, #0f172a, #111827);
    color: white;
}

/* Title */
.main-title {
    font-size: 48px;
    font-weight: bold;
    color: white;
}

/* Glass Cards */
.glass {
    background: rgba(255,255,255,0.05);
    border-radius: 20px;
    padding: 25px;
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.1);
    box-shadow: 0px 4px 30px rgba(0,0,0,0.3);
}

/* Section Headers */
.section-title {
    font-size: 28px;
    font-weight: bold;
    color: #90EE90;
    margin-bottom: 20px;
}

/* Predict Button */
.stButton>button {
    width: 100%;
    background: linear-gradient(to right, #16a34a, #22c55e);
    color: white;
    font-size: 22px;
    border-radius: 12px;
    padding: 12px;
    border: none;
    font-weight: bold;
}

.stButton>button:hover {
    background: linear-gradient(to right, #15803d, #16a34a);
}

/* Result Cards */
.result-card {

    background: rgba(255,255,255,0.06);

    padding: 25px;

    border-radius: 24px;

    text-align: center;

    border: 1px solid rgba(255,255,255,0.12);

    margin-top: 15px;

    min-height: 340px;

    backdrop-filter: blur(14px);

    box-shadow:
        0px 8px 32px rgba(0,0,0,0.35);

    transition:
        transform 0.4s ease,
        box-shadow 0.4s ease,
        border 0.4s ease;

    position: relative;

    overflow: hidden;
}


/* Hover Animation */
.result-card:hover {

    transform:
        translateY(-12px)
        scale(1.03);

    box-shadow:
        0px 15px 40px rgba(34,197,94,0.35);

    border:
        1px solid rgba(34,197,94,0.5);
}


/* Glow Effect */
.result-card::before {

    content: "";

    position: absolute;

    top: -50%;

    left: -50%;

    width: 200%;

    height: 200%;

    background:
        radial-gradient(
            circle,
            rgba(34,197,94,0.12) 0%,
            transparent 70%
        );

    transform: rotate(25deg);

    pointer-events: none;
}


/* Ranking Badge */
.rank-badge {

    position: absolute;

    top: 15px;

    right: 15px;

    background: linear-gradient(
        to right,
        #22c55e,
        #16a34a
    );

    color: white;

    padding: 6px 14px;

    border-radius: 30px;

    font-size: 14px;

    font-weight: bold;

    box-shadow:
        0px 4px 15px rgba(34,197,94,0.4);
}


/* Crop Name */
.crop-name {

    font-size: 30px;

    font-weight: bold;

    color: #90EE90;

    margin-top: 25px;

    text-shadow:
        0px 0px 12px rgba(144,238,144,0.5);
}


/* Confidence Text */
.confidence {

    font-size: 24px;

    color: white;

    margin-top: 10px;
}


/* Reason Text */
.reason-text {

    font-size: 16px;

    color: #d1d5db;

    margin-top: 20px;

    line-height: 1.7;
}

.crop-name {
    font-size: 28px;
    font-weight: bold;
    color: #90EE90;
}

.confidence {
    font-size: 22px;
    color: white;
}

.reason-text {
    font-size: 16px;
    color: #d1d5db;
    margin-top: 15px;
    line-height: 1.6;
}

/* Upload Box */
.upload-box {
    padding: 20px;
    border-radius: 20px;
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD MODEL
# =====================================================

@st.cache_resource
def get_model():
    return load_model()

model = get_model()


# =====================================================
# EXTRACT PARAMETERS
# =====================================================




# =====================================================
# HEADER
# =====================================================

st.markdown(
    "<div class='main-title'>🌾 Crop Recommendation System</div>",
    unsafe_allow_html=True
)

st.write("AI-powered smart agriculture recommendation platform.")


# =====================================================
# MAIN LAYOUT
# =====================================================

left_col, right_col = st.columns([1.1, 1])


# =====================================================
# LEFT SIDE - FILE UPLOAD
# =====================================================

with left_col:

    st.markdown(
        """
        <div class="glass-card">
        <h2 style="
            color:white;
            margin-bottom:25px;
            font-size:38px;
            font-weight:700;
        ">
        📄 Upload Soil Report
        </h2>
        """,
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Upload Soil Report (PDF/Image)",
        type=["pdf", "png", "jpg", "jpeg"]
    )

    extracted_text = ""

    # =================================================
    # IF FILE UPLOADED
    # =================================================

    if uploaded_file is not None:

        st.success("File uploaded successfully!")

        # =============================================
        # PDF PROCESSING
        # =============================================

        if uploaded_file.type == "application/pdf":

            with pdfplumber.open(uploaded_file) as pdf:

                for page in pdf.pages:

                    # =================================
                    # DIRECT TEXT EXTRACTION
                    # =================================

                    text = page.extract_text()

                    if text:

                        extracted_text += text + "\n"

                    # =================================
                    # TABLE EXTRACTION
                    # =================================

                    tables = page.extract_tables()

                    if tables:

                        for table in tables:

                            for row in table:

                                if row:

                                    row_text = " ".join(
                                        [
                                            str(cell)

                                            for cell in row

                                            if cell is not None
                                        ]
                                    )

                                    extracted_text += (
                                        row_text + "\n"
                                    )

        # =============================================
        # IMAGE OCR
        # =============================================

        else:

            image = Image.open(uploaded_file)

            extracted_text = (
                pytesseract.image_to_string(image)
            )

        # =============================================
        # OCR FALLBACK
        # =============================================

        if extracted_text.strip() == "":

            st.warning(
                "Direct extraction failed. Using OCR..."
            )

            try:

                image = Image.open(uploaded_file)

                extracted_text = (
                    pytesseract.image_to_string(
                        image
                    )
                )

            except:

                st.error(
                    "OCR extraction failed."
                )

        # =============================================
        # NLP PARAMETER EXTRACTION
        # =============================================

        parameters = nlp_extract_parameters(
            extracted_text
        )

        clean_parameters = {}

        for key, value in parameters.items():

            if isinstance(value, dict):

                clean_parameters[key] = float(
                    value["value"]
                )

            else:

                clean_parameters[key] = 0

        # =============================================
        # DEFAULT VALUES
        # =============================================

        defaults = {

            "N": 90,

            "P": 42,

            "K": 43,

            "ph": 6.5,

            "temperature": 25,

            "humidity": 70,

            "rainfall": 200
        }

        for k, v in defaults.items():

            if k not in clean_parameters:

                clean_parameters[k] = v

        # =============================================
        # DISPLAY EXTRACTED PARAMETERS
        # =============================================

        st.markdown(
            """
            <h3 style="
                color:#90EE90;
                margin-top:30px;
                margin-bottom:20px;
                font-size:30px;
            ">
            🧪 Extracted Parameters
            </h3>
            """,
            unsafe_allow_html=True
        )

        st.json(clean_parameters)

    # =================================================
    # DEFAULT VALUES IF NO FILE
    # =================================================

    else:

        clean_parameters = {

            "N": 90,

            "P": 42,

            "K": 43,

            "ph": 6.5,

            "temperature": 25,

            "humidity": 70,

            "rainfall": 200
        }

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )


# =====================================================
# RIGHT SIDE - INPUTS
# =====================================================

with right_col:

    st.markdown("<div class='glass'>", unsafe_allow_html=True)

    st.markdown(
        "<div class='section-title'>🌱 Soil Parameters</div>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        N = st.number_input(
            "Nitrogen (N)",
            value=float(clean_parameters["N"])
        )

        K = st.number_input(
            "Potassium (K)",
            value=float(clean_parameters["K"])
        )

    with col2:
        P = st.number_input(
            "Phosphorus (P)",
            value=float(clean_parameters["P"])
        )

        ph = st.number_input(
            "pH Value",
            value=float(clean_parameters["ph"])
        )

    st.markdown("---")

    st.markdown(
        "<div class='section-title'>🌦 Environment Parameters</div>",
        unsafe_allow_html=True
    )

    col3, col4, col5 = st.columns(3)

    with col3:
        temperature = st.number_input(
            "Temp (°C)",
            value=float(clean_parameters["temperature"])
        )

    with col4:
        humidity = st.number_input(
            "Humidity (%)",
            value=float(clean_parameters["humidity"])
        )

    with col5:
        rainfall = st.number_input(
            "Rainfall (mm)",
            value=float(clean_parameters["rainfall"])
        )

    # Prediction Button
    predict_button = st.button("🔍 Predict Top 3 Crops")

    st.markdown("</div>", unsafe_allow_html=True)


# =====================================================
# PREDICTIONS
# =====================================================

if predict_button:

    input_data = [
        N,
        P,
        K,
        temperature,
        humidity,
        ph,
        rainfall
    ]

    results = predict_top_3(input_data, model)

    st.markdown("## 🌾 Recommended Crops")

    result_col1, result_col2, result_col3 = st.columns(3)

    cards = [result_col1, result_col2, result_col3]

    for idx, result in enumerate(results):

        with cards[idx]:

            st.markdown(f"""
            <div class="result-card">
                        

            <div class="crop-name">
            🌱 {result['crop'].title()}
            </div>

            <br>

            <div class="confidence">
            Confidence: {result['confidence_percent']}%
            </div>

            <div class="reason-text">
            {result['reason']}
            </div>

            </div>
            """, unsafe_allow_html=True)