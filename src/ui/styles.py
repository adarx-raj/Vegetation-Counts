"""Forest & Sage design system CSS for the Streamlit frontend."""


def get_global_css() -> str:
    """Return the complete CSS stylesheet for the Forest & Sage editorial UI."""
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600;700&display=swap');

:root {
  --forest: #01472e;
  --sage: #ccd5ae;
  --olive: #e9edc9;
  --cream: #fefae0;
  --moss: #a3b18a;
  --white: #ffffff;
  --shadow-forest: 0 24px 60px -12px rgba(1, 71, 46, 0.2);
  --shadow-forest-sm: 0 12px 32px -8px rgba(1, 71, 46, 0.2);
  --ease-editorial: cubic-bezier(0.16, 1, 0.3, 1);
}

/* Base & Reset */
html {
  scroll-behavior: smooth;
  font-size: 16px;
}

body, .stApp {
  background-color: var(--cream) !important;
  color: var(--forest) !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
  overflow-x: hidden !important;
}

/* Hide Streamlit default chrome without breaking layout */
#MainMenu,
footer[data-testid="stFooter"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] {
  display: none !important;
}

header[data-testid="stHeader"] {
  background: transparent !important;
  height: 0 !important;
  min-height: 0 !important;
  pointer-events: none !important;
}

/* Full-bleed block container */
.main .block-container,
[data-testid="stAppViewBlockContainer"] {
  padding: 0 !important;
  max-width: 100% !important;
  margin: 0 !important;
}

[data-testid="stVerticalBlock"] {
  gap: 0 !important;
}

/* Persistent SVG Fractal Noise Overlay */
.vc-noise-overlay {
  position: fixed;
  inset: 0;
  width: 100vw;
  height: 100vh;
  pointer-events: none;
  z-index: 9999;
  opacity: 0.04;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='vcNoise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23vcNoise)'/%3E%3C/svg%3E");
  background-repeat: repeat;
}

/* Typography Helpers */
.vc-anton {
  font-family: 'Anton', Impact, sans-serif !important;
  letter-spacing: -0.05em;
  line-height: 0.75;
  text-transform: uppercase;
  color: var(--forest);
}

.vc-label {
  font-family: 'Inter', sans-serif;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.28em;
  color: var(--forest);
}

/* Fixed Glassmorphic Pill Navbar */
.vc-nav-wrap {
  position: fixed;
  top: 1.25rem;
  left: 0;
  right: 0;
  z-index: 1000;
  display: flex;
  justify-content: center;
  padding: 0 1.5rem;
  pointer-events: none;
}

.vc-nav {
  pointer-events: auto;
  width: 100%;
  max-width: 1280px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 0.65rem 0.85rem 0.65rem 1.5rem;
  border-radius: 9999px;
  background: rgba(254, 250, 224, 0.76);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(1, 71, 46, 0.14);
  box-shadow: var(--shadow-forest-sm);
  transition: background 0.4s var(--ease-editorial), transform 0.4s var(--ease-editorial);
}

.vc-brand {
  font-family: 'Inter', sans-serif;
  font-weight: 700;
  font-size: 0.82rem;
  letter-spacing: 0.24em;
  text-transform: uppercase;
  color: var(--forest) !important;
  text-decoration: none !important;
  white-space: nowrap;
}

.vc-nav-links {
  display: flex;
  align-items: center;
  gap: 0.35rem;
}

.vc-nav-link {
  font-family: 'Inter', sans-serif;
  font-size: 0.74rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.22em;
  color: var(--forest) !important;
  text-decoration: none !important;
  padding: 0.55rem 1.1rem;
  border-radius: 9999px;
  transition: background-color 0.35s var(--ease-editorial), color 0.35s var(--ease-editorial);
}

.vc-nav-link:hover,
.vc-nav-link:focus-visible,
.vc-nav-link.is-active {
  background-color: var(--forest);
  color: var(--cream) !important;
  outline: none;
}

.vc-nav-right {
  display: flex;
  align-items: center;
  gap: 0.6rem;
}

.vc-status-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.48rem 0.95rem;
  border-radius: 9999px;
  background: rgba(163, 177, 138, 0.35);
  border: 1px solid rgba(1, 71, 46, 0.15);
  font-size: 0.68rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.2em;
  color: var(--forest);
  white-space: nowrap;
}

.vc-status-dot {
  width: 7px;
  height: 7px;
  border-radius: 9999px;
  background-color: var(--forest);
}

.vc-nav-cta {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0.6rem 1.25rem;
  border-radius: 9999px;
  background: var(--forest);
  color: var(--cream) !important;
  text-decoration: none !important;
  font-size: 0.72rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.24em;
  transition: transform 0.35s var(--ease-editorial), box-shadow 0.35s var(--ease-editorial);
  white-space: nowrap;
}

.vc-nav-cta:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-forest-sm);
}

.vc-mobile-toggle {
  display: none;
  background: var(--forest);
  color: var(--cream);
  border: none;
  border-radius: 9999px;
  padding: 0.5rem 0.95rem;
  font-size: 0.7rem;
  font-weight: 600;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  cursor: pointer;
}

.vc-mobile-drawer {
  display: none;
  position: fixed;
  top: 5.25rem;
  left: 1rem;
  right: 1rem;
  z-index: 999;
  padding: 1.25rem;
  border-radius: 2rem;
  background: rgba(254, 250, 224, 0.94);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(1, 71, 46, 0.16);
  box-shadow: var(--shadow-forest);
  flex-direction: column;
  gap: 0.5rem;
}

.vc-mobile-drawer.is-open {
  display: flex;
}

/* Hero Section */
.vc-hero {
  position: relative;
  min-height: 100vh;
  width: 100%;
  background-color: var(--sage);
  border-bottom-left-radius: 5rem;
  border-bottom-right-radius: 5rem;
  padding: 8.5rem 2.5rem 5rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow: hidden;
  box-shadow: var(--shadow-forest);
}

.vc-hero-inner {
  position: relative;
  z-index: 3;
  max-width: 1380px;
  width: 100%;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 2.5rem;
}

.vc-hero-kicker {
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.55rem 1.2rem;
  border-radius: 9999px;
  background: rgba(254, 250, 224, 0.55);
  border: 1px solid rgba(1, 71, 46, 0.16);
  width: fit-content;
}

.vc-hero-title {
  font-family: 'Anton', Impact, sans-serif;
  font-size: clamp(4.2rem, 19vw, 23vw);
  line-height: 0.75;
  letter-spacing: -0.05em;
  text-transform: uppercase;
  color: var(--forest);
  margin: 0;
  word-break: break-word;
}

.vc-char {
  display: inline-block;
  opacity: 0;
  transform: translateY(48px);
  animation: vcCharReveal 0.85s var(--ease-editorial) forwards;
}

@keyframes vcCharReveal {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.vc-hero-bottom {
  display: grid;
  grid-template-columns: 1.2fr 0.8fr;
  gap: 2.5rem;
  align-items: end;
  margin-top: 1rem;
}

.vc-hero-sub {
  font-size: clamp(1.05rem, 1.6vw, 1.35rem);
  line-height: 1.55;
  color: var(--forest);
  max-width: 560px;
  margin: 0 0 2rem 0;
  font-weight: 500;
}

.vc-cta-row {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  align-items: center;
}

.vc-btn-primary {
  display: inline-flex;
  align-items: center;
  gap: 0.65rem;
  padding: 1.05rem 2.1rem;
  border-radius: 9999px;
  background: var(--forest);
  color: var(--cream) !important;
  text-decoration: none !important;
  font-size: 0.78rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.28em;
  box-shadow: var(--shadow-forest-sm);
  transition: transform 0.45s var(--ease-editorial), background-color 0.35s var(--ease-editorial);
}

.vc-btn-primary:hover {
  transform: translateY(-4px);
}

.vc-btn-secondary {
  display: inline-flex;
  align-items: center;
  gap: 0.65rem;
  padding: 1.05rem 2.1rem;
  border-radius: 9999px;
  background: rgba(254, 250, 224, 0.75);
  color: var(--forest) !important;
  border: 1.5px solid rgba(1, 71, 46, 0.3);
  text-decoration: none !important;
  font-size: 0.78rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.28em;
  transition: transform 0.45s var(--ease-editorial), background-color 0.35s var(--ease-editorial);
}

.vc-btn-secondary:hover {
  background: var(--cream);
  transform: translateY(-4px);
}

/* Floating Organic Drone Visuals */
.vc-hero-floats {
  position: relative;
  display: flex;
  justify-content: flex-end;
  align-items: flex-end;
  gap: 1.25rem;
  min-height: 240px;
}

.vc-float-card {
  border-radius: 3rem;
  overflow: hidden;
  border: 2px solid rgba(1, 71, 46, 0.18);
  box-shadow: var(--shadow-forest);
  background: var(--olive);
  animation: float 7s ease-in-out infinite;
}

.vc-float-card.is-delayed {
  animation-delay: -3.2s;
  transform: translateY(-16px);
}

.vc-float-card img {
  display: block;
  width: 210px;
  height: 155px;
  object-fit: cover;
}

.vc-float-caption {
  padding: 0.55rem 1rem;
  font-size: 0.65rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.22em;
  color: var(--forest);
  background: rgba(254, 250, 224, 0.85);
}

@keyframes float {
  0%, 100% {
    transform: translateY(0) rotate(0deg);
  }
  50% {
    transform: translateY(-20px) rotate(5deg);
  }
}

/* Workspace Section Wrapper */
.vc-section-header {
  max-width: 1280px;
  margin: 0 auto;
  padding: 5.5rem 2rem 2rem;
}

.vc-section-title {
  font-family: 'Anton', Impact, sans-serif;
  font-size: clamp(3rem, 11vw, 15vw);
  line-height: 0.78;
  letter-spacing: -0.05em;
  text-transform: uppercase;
  color: var(--forest);
  margin: 0.75rem 0 1rem;
}

.vc-section-desc {
  font-size: 1.05rem;
  line-height: 1.6;
  color: var(--forest);
  max-width: 680px;
  opacity: 0.9;
}

/* Constrain Streamlit interactive blocks cleanly inside workspace */
[data-testid="stFileUploader"],
[data-testid="stHorizontalBlock"],
[data-testid="stAlert"],
[data-testid="stProgress"],
.stButton,
.stDownloadButton {
  max-width: 1280px !important;
  margin-left: auto !important;
  margin-right: auto !important;
  padding-left: 2rem !important;
  padding-right: 2rem !important;
}

/* Nested columns shouldn't double-pad */
[data-testid="stHorizontalBlock"] [data-testid="stHorizontalBlock"],
[data-testid="stHorizontalBlock"] .stButton,
[data-testid="stHorizontalBlock"] .stDownloadButton,
[data-testid="stHorizontalBlock"] [data-testid="stAlert"] {
  padding-left: 0 !important;
  padding-right: 0 !important;
}

/* Upload Dropzone Styling */
[data-testid="stFileUploader"] {
  margin-top: 1rem !important;
  margin-bottom: 1.5rem !important;
}

[data-testid="stFileUploader"] > label {
  font-family: 'Inter', sans-serif !important;
  font-size: 0.75rem !important;
  font-weight: 600 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.25em !important;
  color: var(--forest) !important;
  margin-bottom: 0.75rem !important;
}

[data-testid="stFileUploaderDropzone"] {
  background-color: var(--olive) !important;
  border: 2px dashed rgba(1, 71, 46, 0.35) !important;
  border-radius: 2.5rem !important;
  padding: 2.5rem 2rem !important;
  box-shadow: var(--shadow-forest-sm) !important;
  transition: border-color 0.35s var(--ease-editorial), background-color 0.35s var(--ease-editorial), transform 0.35s var(--ease-editorial) !important;
}

[data-testid="stFileUploaderDropzone"]:hover {
  border-color: var(--forest) !important;
  background-color: rgba(204, 213, 174, 0.55) !important;
}

[data-testid="stFileUploaderDropzone"] * {
  color: var(--forest) !important;
}

[data-testid="stFileUploaderDropzone"] button {
  background-color: var(--forest) !important;
  color: var(--cream) !important;
  border: none !important;
  border-radius: 9999px !important;
  padding: 0.65rem 1.5rem !important;
  font-size: 0.74rem !important;
  font-weight: 600 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.22em !important;
}

/* Streamlit Buttons (including Blur-Reveal Analyze button) */
.stButton > button,
.stDownloadButton > button {
  border-radius: 9999px !important;
  padding: 0.9rem 2rem !important;
  font-family: 'Inter', sans-serif !important;
  font-size: 0.75rem !important;
  font-weight: 600 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.25em !important;
  transition: all 0.45s var(--ease-editorial) !important;
  min-height: 48px !important;
}

.stButton > button[kind="primary"] {
  background-color: var(--forest) !important;
  color: var(--cream) !important;
  border: 1.5px solid var(--forest) !important;
  box-shadow: var(--shadow-forest-sm) !important;
  position: relative !important;
  overflow: hidden !important;
}

.stButton > button[kind="primary"]:hover {
  background-color: var(--white) !important;
  color: var(--forest) !important;
  transform: translateY(-4px) !important;
  box-shadow: var(--shadow-forest) !important;
}

.stButton > button[kind="secondary"],
.stDownloadButton > button {
  background-color: var(--olive) !important;
  color: var(--forest) !important;
  border: 1.5px solid rgba(1, 71, 46, 0.28) !important;
}

.stButton > button[kind="secondary"]:hover,
.stDownloadButton > button:hover {
  background-color: var(--forest) !important;
  color: var(--cream) !important;
  transform: translateY(-3px) !important;
}

/* Rounded Image Containers */
[data-testid="stImage"] {
  border-radius: 2.5rem !important;
  overflow: hidden !important;
  background: var(--olive) !important;
  border: 1.5px solid rgba(1, 71, 46, 0.14) !important;
  box-shadow: var(--shadow-forest-sm) !important;
  padding: 0.65rem !important;
}

[data-testid="stImage"] img {
  border-radius: 2rem !important;
}

[data-testid="stImageCaption"] {
  color: var(--forest) !important;
  font-family: 'Inter', sans-serif !important;
  font-size: 0.78rem !important;
  font-weight: 600 !important;
  letter-spacing: 0.12em !important;
  text-transform: uppercase !important;
  padding-top: 0.5rem !important;
}

/* File Metadata Card */
.vc-meta-strip {
  max-width: 1280px;
  margin: 0.75rem auto 1.25rem;
  padding: 0 2rem;
}

.vc-meta-card {
  background: var(--olive);
  border: 1.5px solid rgba(1, 71, 46, 0.16);
  border-radius: 2rem;
  padding: 1.15rem 1.75rem;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  box-shadow: var(--shadow-forest-sm);
}

.vc-meta-item {
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
}

.vc-meta-value {
  font-weight: 600;
  font-size: 0.95rem;
  color: var(--forest);
}

/* Editorial Results Hero Metric */
.vc-result-banner {
  max-width: 1280px;
  margin: 2rem auto 1.5rem;
  padding: 0 2rem;
}

.vc-result-banner-inner {
  background: var(--sage);
  border-radius: 3rem;
  padding: 2.75rem 3rem;
  border: 1.5px solid rgba(1, 71, 46, 0.16);
  box-shadow: var(--shadow-forest);
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 2rem;
}

.vc-count-display {
  font-family: 'Anton', Impact, sans-serif;
  font-size: clamp(3.2rem, 8vw, 7.5rem);
  line-height: 0.82;
  letter-spacing: -0.04em;
  color: var(--forest);
  text-transform: uppercase;
  margin: 0.5rem 0 0;
}

.vc-metrics-row {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}

.vc-metric-pill {
  background: rgba(254, 250, 224, 0.82);
  border: 1px solid rgba(1, 71, 46, 0.16);
  border-radius: 2rem;
  padding: 0.95rem 1.45rem;
  min-width: 135px;
}

.vc-metric-num {
  font-family: 'Anton', Impact, sans-serif;
  font-size: 2rem;
  line-height: 1;
  color: var(--forest);
}

/* Feature Grid Section (Olive Background) */
.vc-features {
  background-color: var(--olive);
  border-radius: 5rem;
  margin-top: 4rem;
  padding: 6rem 2.5rem;
  box-shadow: var(--shadow-forest);
}

.vc-features-inner {
  max-width: 1280px;
  margin: 0 auto;
}

.vc-feature-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 2rem;
  margin-top: 3rem;
}

.vc-feature-card {
  position: relative;
  border-radius: 2.5rem;
  background: var(--cream);
  border: 1.5px solid rgba(1, 71, 46, 0.14);
  overflow: hidden;
  box-shadow: var(--shadow-forest-sm);
  display: flex;
  flex-direction: column;
  transition: transform 0.6s var(--ease-editorial), box-shadow 0.6s var(--ease-editorial);
}

.vc-feature-card:hover {
  transform: translateY(-8px);
  box-shadow: var(--shadow-forest);
}

.vc-card-media {
  position: relative;
  height: 230px;
  overflow: hidden;
  border-bottom: 1.5px solid rgba(1, 71, 46, 0.12);
}

.vc-card-media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.8s var(--ease-editorial);
}

.vc-feature-card:hover .vc-card-media img,
.vc-feature-card:focus-within .vc-card-media img {
  transform: scale(1.06);
}

/* Blur-Reveal Overlay & Button */
.vc-blur-overlay {
  position: absolute;
  inset: 0;
  background: rgba(1, 71, 46, 0.3);
  backdrop-filter: blur(2px);
  -webkit-backdrop-filter: blur(2px);
  display: flex;
  align-items: flex-end;
  justify-content: center;
  padding-bottom: 0.75rem;
  opacity: 0;
  transition: opacity 0.55s var(--ease-editorial);
}

.vc-feature-card:hover .vc-blur-overlay,
.vc-feature-card:focus-within .vc-blur-overlay {
  opacity: 1;
}

.vc-blur-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0.85rem 1.75rem;
  border-radius: 9999px;
  background: var(--white);
  color: var(--forest) !important;
  text-decoration: none !important;
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.28em;
  box-shadow: var(--shadow-forest-sm);
  transform: translateY(0);
  transition: transform 0.55s var(--ease-editorial);
}

.vc-feature-card:hover .vc-blur-btn,
.vc-feature-card:focus-within .vc-blur-btn {
  transform: translateY(-32px);
}

.vc-card-body {
  padding: 2rem;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  flex: 1;
}

.vc-card-title {
  font-family: 'Anton', Impact, sans-serif;
  font-size: 2rem;
  line-height: 0.95;
  letter-spacing: -0.02em;
  text-transform: uppercase;
  color: var(--forest);
  margin: 0;
}

.vc-card-text {
  font-size: 0.95rem;
  line-height: 1.6;
  color: var(--forest);
  opacity: 0.88;
  margin: 0;
}

.vc-card-touch-link {
  margin-top: auto;
  padding-top: 0.5rem;
  font-size: 0.72rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.22em;
  color: var(--forest) !important;
  text-decoration: none;
}

/* About / Pipeline Section */
.vc-about {
  max-width: 1280px;
  margin: 0 auto;
  padding: 6rem 2rem;
}

.vc-pipeline-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1.75rem;
  margin-top: 2.5rem;
}

.vc-step-card {
  background: var(--sage);
  border-radius: 2.5rem;
  padding: 2.25rem;
  border: 1.5px solid rgba(1, 71, 46, 0.14);
  box-shadow: var(--shadow-forest-sm);
}

.vc-step-num {
  font-family: 'Anton', Impact, sans-serif;
  font-size: 3.25rem;
  line-height: 0.85;
  color: var(--forest);
  opacity: 0.35;
  margin-bottom: 1rem;
}

/* Footer */
.vc-footer {
  background-color: var(--forest);
  color: var(--sage);
  border-top-left-radius: 5rem;
  border-top-right-radius: 5rem;
  padding: 5rem 2.5rem 3rem;
  margin-top: 2rem;
}

.vc-footer-inner {
  max-width: 1280px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1.4fr 0.8fr 0.8fr;
  gap: 3rem;
}

.vc-footer-brand {
  font-family: 'Anton', Impact, sans-serif;
  font-size: clamp(2.2rem, 4vw, 3.5rem);
  line-height: 0.88;
  letter-spacing: -0.03em;
  text-transform: uppercase;
  color: var(--sage);
  margin: 0 0 1rem;
}

.vc-footer-heading {
  font-size: 0.72rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.28em;
  color: var(--moss);
  margin-bottom: 1rem;
}

.vc-footer-link {
  display: block;
  color: var(--sage) !important;
  text-decoration: none !important;
  font-size: 0.92rem;
  margin-bottom: 0.55rem;
  transition: opacity 0.25s ease;
}

.vc-footer-link:hover {
  opacity: 0.75;
}

.vc-footer-bottom {
  max-width: 1280px;
  margin: 3.5rem auto 0;
  padding-top: 1.75rem;
  border-top: 1px solid rgba(204, 213, 174, 0.22);
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 1rem;
  font-size: 0.78rem;
  color: var(--moss);
  letter-spacing: 0.14em;
  text-transform: uppercase;
}

/* Scroll Reveal */
.vc-reveal {
  opacity: 0;
  transform: translateY(100px);
  transition: opacity 1.2s var(--ease-editorial), transform 1.2s var(--ease-editorial);
}

.vc-reveal.is-visible {
  opacity: 1;
  transform: translateY(0);
}

/* Responsive Breakpoints */
@media (max-width: 1024px) {
  .vc-hero-bottom {
    grid-template-columns: 1fr;
  }
  .vc-hero-floats {
    justify-content: flex-start;
  }
  .vc-feature-grid,
  .vc-pipeline-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .vc-footer-inner {
    grid-template-columns: 1fr 1fr;
  }
}

@media (max-width: 768px) {
  .vc-nav-links,
  .vc-status-pill,
  .vc-nav-cta {
    display: none;
  }
  .vc-mobile-toggle {
    display: inline-flex;
  }
  .vc-hero {
    border-bottom-left-radius: 2.5rem;
    border-bottom-right-radius: 2.5rem;
    padding: 7rem 1.25rem 3.5rem;
    min-height: auto;
  }
  .vc-features {
    border-radius: 2.5rem;
    padding: 4rem 1.25rem;
  }
  .vc-footer {
    border-top-left-radius: 2.5rem;
    border-top-right-radius: 2.5rem;
    padding: 3.5rem 1.25rem 2.5rem;
  }
  .vc-feature-grid,
  .vc-pipeline-grid,
  .vc-footer-inner {
    grid-template-columns: 1fr;
  }
  .vc-float-card img {
    width: 145px;
    height: 110px;
  }
  .vc-result-banner-inner {
    padding: 1.75rem;
    border-radius: 2rem;
  }
  [data-testid="stFileUploader"],
  [data-testid="stHorizontalBlock"],
  [data-testid="stAlert"],
  [data-testid="stProgress"],
  .stButton,
  .stDownloadButton,
  .vc-meta-strip,
  .vc-result-banner,
  .vc-section-header,
  .vc-about {
    padding-left: 1.25rem !important;
    padding-right: 1.25rem !important;
  }
}

/* Reduced Motion */
@media (prefers-reduced-motion: reduce) {
  html {
    scroll-behavior: auto;
  }
  .vc-char,
  .vc-float-card {
    animation: none !important;
    opacity: 1 !important;
    transform: none !important;
  }
  .vc-reveal {
    opacity: 1 !important;
    transform: none !important;
    transition: none !important;
  }
  * {
    transition-duration: 0.01ms !important;
  }
}
</style>
"""
