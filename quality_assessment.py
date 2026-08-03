import cv2
import numpy as np


# ==========================================================
# Blur Detection
# ==========================================================
def check_blur(image_bgr, threshold=10.0):
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()

    return {
        "blur_score": round(float(blur_score), 2),
        "is_blurry": bool(blur_score < threshold)
    }


# ==========================================================
# Brightness Detection
# ==========================================================
def check_brightness(image_bgr,
                     min_threshold=60,
                     max_threshold=200):

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    brightness = np.mean(gray)

    return {
        "brightness_score": round(float(brightness), 2),
        "is_too_dark": bool(brightness < min_threshold),
        "is_too_bright": bool(brightness > max_threshold)
    }


# ==========================================================
# Glare Detection
# ==========================================================
def check_glare(image_bgr,
                glare_threshold=240,
                max_glare_percentage=5):

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    glare_pixels = np.sum(gray >= glare_threshold)

    total_pixels = gray.size

    glare_percentage = (glare_pixels / total_pixels) * 100

    return {
        "glare_percentage": round(float(glare_percentage), 2),
        "has_glare": bool(glare_percentage > max_glare_percentage)
    }
    
# ==========================================================
# ROI (Region of Interest) Detection
# ==========================================================
def check_roi(image_bgr, coverage_threshold=30):

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    # Otsu Thresholding
    _, binary = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    finger_pixels = np.count_nonzero(binary)

    total_pixels = binary.size

    coverage = (finger_pixels / total_pixels) * 100

    return {
        "finger_coverage": round(float(coverage), 2),
        "roi_valid": bool(coverage >= coverage_threshold)
    }


# ==========================================================
# Ridge Clarity Detection
# ==========================================================
def check_ridge_clarity(image_bgr, clarity_threshold=20):

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    # Gabor Filter
    kernel = cv2.getGaborKernel(
        (21, 21),
        sigma=5,
        theta=0,
        lambd=10,
        gamma=0.5,
        psi=0,
        ktype=cv2.CV_32F
    )

    filtered = cv2.filter2D(gray, cv2.CV_8UC3, kernel)

    ridge_score = np.std(filtered)

    return {
        "ridge_score": round(float(ridge_score), 2),
        "ridge_clear": bool(ridge_score >= clarity_threshold)
    }
    
    
# ==========================================================
# Composite Quality Score
# ==========================================================
def calculate_composite_score(results):

    score = 100

    # Blur
    if results["blur"]["is_blurry"]:
        score -= 25

    # Brightness
    if results["brightness"]["is_too_dark"]:
        score -= 15

    if results["brightness"]["is_too_bright"]:
        score -= 15

    # Glare
    if results["glare"]["has_glare"]:
        score -= 15

    # ROI
    if not results["roi"]["roi_valid"]:
        score -= 20

    # Ridge
    if not results["ridge"]["ridge_clear"]:
        score -= 25

    return max(0, round(score, 2))


# ==========================================================
# Overall Quality Assessment
# ==========================================================
def quality_gate(image_bgr):

    results = {
        "blur": check_blur(image_bgr),
        "brightness": check_brightness(image_bgr),
        "glare": check_glare(image_bgr),
        "roi": check_roi(image_bgr),
        "ridge": check_ridge_clarity(image_bgr)
    }

    score = calculate_composite_score(results)

    guidance = []

    if results["blur"]["is_blurry"]:
        guidance.append("Image is blurry. Hold the camera steady.")

    if results["brightness"]["is_too_dark"]:
        guidance.append("Increase the lighting.")

    if results["brightness"]["is_too_bright"]:
        guidance.append("Reduce excessive lighting.")

    if results["glare"]["has_glare"]:
        guidance.append("Avoid reflections or glare.")

    if not results["roi"]["roi_valid"]:
        guidance.append("Place the finger completely inside the frame.")

    if not results["ridge"]["ridge_clear"]:
        guidance.append("Move closer and improve focus.")

    if not guidance:
        guidance.append("Good quality fingerprint image.")

    results["composite_score"] = score
    results["passed"] = score >= 70
    results["guidance"] = guidance

    return results


