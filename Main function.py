def run_multi3():
try:
gray = load_image(IMAGE_PATH)
lang, _ = detect_script_and_language(gray)
refined_text = extract_text_for_language(gray, lang)
speak_text_with_piper(refined_text, lang)
except Exception as e:
print(&quot; Error:&quot;, e)