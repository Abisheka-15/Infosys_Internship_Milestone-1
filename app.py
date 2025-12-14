import streamlit as st
import cv2
from hand_tracking import HandDetector

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Hand Gesture Volume Control",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background: radial-gradient(circle at top, #0f2027, #000000);
}

.neon-title {
    font-size: 44px;
    font-weight: 700;
    text-align: center;
    color: #00fff7;
    text-shadow: 0 0 25px #00fff7;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #9ffcff;
    margin-bottom: 30px;
}

.card {
    background: rgba(0, 0, 0, 0.65);
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 0 18px rgba(0, 255, 247, 0.6);
}

.status-text {
    font-size: 26px;
    font-weight: 600;
    text-align: center;
    margin-top: 15px;
}

.center-btn button {
    width: 100%;
    font-size: 18px;
    padding: 10px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<div class='neon-title'>🖐 Hand Gesture Volume Control</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Milestone 1 – Hand Detection Dashboard</div>", unsafe_allow_html=True)

# ---------------- MAIN LAYOUT ----------------
left_space, center_col, right_space = st.columns([1, 6, 1])

with center_col:
    cam_col, info_col = st.columns([3, 2], gap="large")

    # ----------- CAMERA CARD -----------
    with cam_col:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### 📷 Live Camera Feed")
        frame_window = st.image([])
        st.markdown("</div>", unsafe_allow_html=True)

    # ----------- INFO CARD -----------
    with info_col:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### 🎛 Control Panel")

        start = st.button("▶ Start Webcam", key="start", help="Start hand detection")
        status_box = st.empty()

        st.markdown("</div>", unsafe_allow_html=True)

# ---------------- LOGIC ----------------
if start:
    cap = cv2.VideoCapture(0)
    detector = HandDetector()

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        frame, hand_status = detector.detect_hands(frame)

        if hand_status == "OPEN":
            status_box.markdown(
                "<div class='status-text' style='color:#00ff99;'>HAND OPEN</div>",
                unsafe_allow_html=True
            )
        elif hand_status == "CLOSED":
            status_box.markdown(
                "<div class='status-text' style='color:#ff4d6d;'>HAND CLOSED</div>",
                unsafe_allow_html=True
            )
        else:
            status_box.markdown(
                "<div class='status-text' style='color:#cccccc;'>NO HAND DETECTED</div>",
                unsafe_allow_html=True
            )

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_window.image(frame)

    cap.release()
