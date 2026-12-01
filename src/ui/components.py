"""HTML component builders and motion script for Vegetation Counter."""

import base64
from pathlib import Path
from typing import Optional

import cv2
import streamlit as st

from src.config import RAW_DATA_DIR, RESULTS_DIR


@st.cache_data(show_spinner=False)
def load_thumbnail_data_uri(image_path_str: str, max_width: int = 560) -> Optional[str]:
    """Load an image from disk and return a compressed base64 JPEG data URI."""
    path = Path(image_path_str)
    if not path.is_file():
        return None
    img = cv2.imread(str(path))
    if img is None:
        return None
    h, w = img.shape[:2]
    if w > max_width:
        scale = max_width / w
        img = cv2.resize(img, (max_width, max(1, round(h * scale))), interpolation=cv2.INTER_AREA)
    ok, buf = cv2.imencode(".jpg", img, [int(cv2.IMWRITE_JPEG_QUALITY), 82])
    if not ok:
        return None
    b64 = base64.b64encode(buf.tobytes()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def _staggered_headline(text: str, step: float = 0.05) -> str:
    """Wrap each character in an animated span with 0.05s stagger."""
    words_html = []
    char_index = 0
    for word in text.split(" "):
        chars = []
        for ch in word:
            delay = f"{char_index * step:.2f}s"
            chars.append(f'<span class="vc-char" style="animation-delay:{delay}">{ch}</span>')
            char_index += 1
        words_html.append(f'<span style="display:inline-block;white-space:nowrap;">{"".join(chars)}</span>')
        char_index += 1
    return " ".join(words_html)


def render_noise_and_navbar(status_text: str) -> str:
    """Return HTML for the fixed fractal noise overlay and glassmorphic navbar."""
    return f"""
<div class="vc-noise-overlay" aria-hidden="true"></div>
<div class="vc-nav-wrap">
  <nav class="vc-nav" aria-label="Primary Navigation">
    <a href="#overview" class="vc-brand">- VEGETATION COUNTER</a>
    <div class="vc-nav-links">
      <a href="#overview" class="vc-nav-link is-active" data-nav="overview">Overview</a>
      <a href="#analyze" class="vc-nav-link" data-nav="analyze">Analyze</a>
      <a href="#results" class="vc-nav-link" data-nav="results">Results</a>
      <a href="#about" class="vc-nav-link" data-nav="about">About</a>
    </div>
    <div class="vc-nav-right">
      <span class="vc-status-pill">
        <span class="vc-status-dot"></span>
        {status_text}
      </span>
      <a href="#analyze" class="vc-nav-cta">Analyze</a>
      <button type="button" class="vc-mobile-toggle" id="vcMobileToggle" aria-expanded="false" aria-controls="vcMobileDrawer">
        Menu
      </button>
    </div>
  </nav>
</div>
<div class="vc-mobile-drawer" id="vcMobileDrawer" aria-label="Mobile Navigation">
  <a href="#overview" class="vc-nav-link" data-nav="overview">Overview</a>
  <a href="#analyze" class="vc-nav-link" data-nav="analyze">Analyze</a>
  <a href="#results" class="vc-nav-link" data-nav="results">Results</a>
  <a href="#about" class="vc-nav-link" data-nav="about">About</a>
</div>
"""


def render_hero_section() -> str:
    """Return HTML for the full-viewport Sage hero section."""
    raw_thumb = load_thumbnail_data_uri(str(RAW_DATA_DIR / "Copy of DJI_20260309172518_0076_D.JPG"))
    res_thumb = load_thumbnail_data_uri(str(RESULTS_DIR / "Copy of DJI_20260309172518_0076_D.JPG"))

    floats_html = ""
    if raw_thumb or res_thumb:
        cards = []
        if raw_thumb:
            cards.append(
                f'<div class="vc-float-card">'
                f'<img src="{raw_thumb}" alt="Aerial drone crop field capture" />'
                f'<div class="vc-float-caption">DJI Aerial Frame</div>'
                f"</div>"
            )
        if res_thumb:
            cards.append(
                f'<div class="vc-float-card is-delayed">'
                f'<img src="{res_thumb}" alt="Segmented vegetation mask with row plant detections" />'
                f'<div class="vc-float-caption">Row Detection Output</div>'
                f"</div>"
            )
        floats_html = f'<div class="vc-hero-floats">{"".join(cards)}</div>'

    headline_html = _staggered_headline("COUNT WHAT GROWS.", step=0.05)

    return f"""
<section id="overview" class="vc-hero">
  <div class="vc-hero-inner">
    <div class="vc-hero-kicker vc-label">
      <span>Aerial Crop Intelligence</span>
      <span>•</span>
      <span>OpenCV + SciPy</span>
    </div>
    <h1 class="vc-hero-title">{headline_html}</h1>
    <div class="vc-hero-bottom">
      <div>
        <p class="vc-hero-sub">
          Aerial vegetation intelligence. Automated plant detection. Precise field-level analysis
          built on HSV green segmentation, crop-row peak alignment, and connected-component counting.
        </p>
        <div class="vc-cta-row">
          <a href="#analyze" class="vc-btn-primary">Start Analysis</a>
          <a href="#about" class="vc-btn-secondary">Detection Pipeline</a>
        </div>
      </div>
      {floats_html}
    </div>
  </div>
</section>
"""


def render_features_section() -> str:
    """Return HTML for the Olive-background FIELD INTELLIGENCE 3-column grid."""
    img1 = load_thumbnail_data_uri(str(RAW_DATA_DIR / "DJI_20260310121357_0170_D (1).JPG"))
    img2 = load_thumbnail_data_uri(str(RESULTS_DIR / "DJI_20260310121357_0170_D (1).JPG"))
    img3 = load_thumbnail_data_uri(str(RAW_DATA_DIR / "Copy of DJI_20260309172518_0076_Dc.JPG"))

    cards = [
        (
            img1,
            "Aerial Image Analysis",
            "Automatically downscales high-resolution DJI drone frames up to 3000 px on the longest side for consistent CPU throughput.",
            "#analyze",
            "Upload Frame",
        ),
        (
            img2,
            "Automated Plant Detection",
            "Segments green canopy in HSV color space, removes morphological noise, and isolates plant components between 200 and 8,000 px.",
            "#about",
            "Inspect Logic",
        ),
        (
            img3,
            "Vegetation Counting",
            "Projects vegetation density vertically to locate crop-row peaks and deduplicates detections within a 60 px radius.",
            "#results",
            "View Results",
        ),
    ]

    cards_html = []
    for thumb, title, desc, href, cta in cards:
        media_block = ""
        if thumb:
            media_block = f"""
            <div class="vc-card-media">
              <img src="{thumb}" alt="{title}" />
              <div class="vc-blur-overlay">
                <a href="{href}" class="vc-blur-btn">{cta}</a>
              </div>
            </div>
            """
        cards_html.append(
            f"""
            <article class="vc-feature-card vc-reveal">
              {media_block}
              <div class="vc-card-body">
                <h3 class="vc-card-title">{title}</h3>
                <p class="vc-card-text">{desc}</p>
                <a href="{href}" class="vc-card-touch-link">{cta} →</a>
              </div>
            </article>
            """
        )

    return f"""
<section class="vc-features">
  <div class="vc-features-inner">
    <div class="vc-reveal">
      <div class="vc-label">Operational Capabilities</div>
      <h2 class="vc-section-title">FIELD INTELLIGENCE</h2>
      <p class="vc-section-desc">
        Every metric and visual output in this workspace is computed directly by the repository's
        deterministic OpenCV and SciPy pipeline—no mock counts or external cloud inference.
      </p>
    </div>
    <div class="vc-feature-grid">
      {"".join(cards_html)}
    </div>
  </div>
</section>
"""


def render_about_section() -> str:
    """Return HTML for the transparent Detection Pipeline / About section."""
    return """
<section id="about" class="vc-about">
  <div class="vc-reveal">
    <div class="vc-label">How It Works</div>
    <h2 class="vc-section-title">PIPELINE</h2>
    <p class="vc-section-desc">
      Three deterministic computer-vision stages turn raw aerial imagery into annotated plant masks
      and reproducible field counts, both in this browser UI and via <code>python main.py</code>.
    </p>
  </div>
  <div class="vc-pipeline-grid">
    <div class="vc-step-card vc-reveal">
      <div class="vc-step-num">01</div>
      <h3 class="vc-card-title">HSV Vegetation Mask</h3>
      <p class="vc-card-text">
        Converts BGR drone frames to HSV and thresholds green foliage ([25, 30, 30] to [95, 255, 255]),
        followed by 5×5 morphological opening and closing to suppress soil speckle.
      </p>
    </div>
    <div class="vc-step-card vc-reveal">
      <div class="vc-step-num">02</div>
      <h3 class="vc-card-title">Crop-Row Peak Finding</h3>
      <p class="vc-card-text">
        Sums vegetation pixels vertically, smooths the 1D profile with a Gaussian kernel, and locates
        crop rows using <code>scipy.signal.find_peaks</code> spaced at least 400 px apart.
      </p>
    </div>
    <div class="vc-step-card vc-reveal">
      <div class="vc-step-num">03</div>
      <h3 class="vc-card-title">Corridor Counting</h3>
      <p class="vc-card-text">
        Scans 30 px vertical strips centered on each row via <code>connectedComponentsWithStats</code>,
        filters area outliers, deduplicates within 60 px, and plots red detection markers.
      </p>
    </div>
  </div>
</section>
"""


def render_footer() -> str:
    """Return HTML for the Forest-colored editorial footer."""
    return """
<footer class="vc-footer">
  <div class="vc-footer-inner">
    <div>
      <div class="vc-footer-brand">- VEGETATION COUNTER</div>
      <p style="color:#ccd5ae;opacity:0.88;line-height:1.65;max-width:440px;margin:0;">
        Aerial vegetation intelligence and automated crop-row plant counting powered by deterministic
        computer vision.
      </p>
    </div>
    <div>
      <div class="vc-footer-heading">Navigation</div>
      <a href="#overview" class="vc-footer-link">Overview</a>
      <a href="#analyze" class="vc-footer-link">Analyze</a>
      <a href="#results" class="vc-footer-link">Results</a>
      <a href="#about" class="vc-footer-link">About Pipeline</a>
    </div>
    <div>
      <div class="vc-footer-heading">Technology Stack</div>
      <span class="vc-footer-link">Python 3 &amp; Streamlit</span>
      <span class="vc-footer-link">OpenCV (HSV &amp; Morphology)</span>
      <span class="vc-footer-link">SciPy Signal Peak Detection</span>
      <span class="vc-footer-link">NumPy Array Processing</span>
    </div>
  </div>
  <div class="vc-footer-bottom">
    <span>Vegetation Counts • Aerial Field Analysis</span>
    <span>Forest &amp; Sage Editorial System</span>
  </div>
</footer>
"""


def get_motion_script() -> str:
    """Return lightweight JS for IntersectionObserver scroll reveals, nav active state, and mobile menu."""
    return """
<script>
(function() {
  const doc = window.parent && window.parent.document ? window.parent.document : document;

  // Scroll Reveal via IntersectionObserver
  const reveals = doc.querySelectorAll('.vc-reveal');
  if ('IntersectionObserver' in window.parent) {
    const observer = new window.parent.IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach((el) => observer.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add('is-visible'));
  }

  // Smooth anchor scrolling inside Streamlit scroll container
  const scrollLinks = doc.querySelectorAll('a[href^="#"]');
  scrollLinks.forEach((link) => {
    if (link.dataset.vcBound) return;
    link.dataset.vcBound = '1';
    link.addEventListener('click', (e) => {
      const targetId = link.getAttribute('href').slice(1);
      const target = doc.getElementById(targetId);
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        const drawer = doc.getElementById('vcMobileDrawer');
        const toggle = doc.getElementById('vcMobileToggle');
        if (drawer && drawer.classList.contains('is-open')) {
          drawer.classList.remove('is-open');
          if (toggle) toggle.setAttribute('aria-expanded', 'false');
        }
      }
    });
  });

  // Mobile Menu Toggle
  const toggle = doc.getElementById('vcMobileToggle');
  const drawer = doc.getElementById('vcMobileDrawer');
  if (toggle && drawer && !toggle.dataset.vcBound) {
    toggle.dataset.vcBound = '1';
    toggle.addEventListener('click', () => {
      const isOpen = drawer.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    });
  }

  // Active nav highlight based on visible section
  const sections = ['overview', 'analyze', 'results', 'about'];
  const navLinks = doc.querySelectorAll('.vc-nav-link[data-nav]');
  if ('IntersectionObserver' in window.parent) {
    const secObserver = new window.parent.IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const id = entry.target.id;
          navLinks.forEach((nl) => {
            nl.classList.toggle('is-active', nl.dataset.nav === id);
          });
        }
      });
    }, { threshold: 0.25 });
    sections.forEach((id) => {
      const el = doc.getElementById(id);
      if (el) secObserver.observe(el);
    });
  }
})();
</script>
"""
