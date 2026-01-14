import time
import cv2
def main():
picam = Picamera2()
# Configure preview
preview_config = picam.create_preview_configuration(main={&quot;size&quot;: (640, 480)})
picam.configure(preview_config)
picam.start_preview(Preview.QTGL)
picam.start()
print(&quot; Camera preview started.&quot;)
print(&quot;Press &#39;c&#39; + Enter to capture an image, &#39;q&#39; + Enter to quit.&quot;)
while True:
key = input(&quot;Enter command: &quot;)
if key.lower() == &#39;c&#39;:
# Capture image using Picamera2
frame = picam.capture_array()

vi
filename = &quot;captured_image.jpg&quot;
cv2.imwrite(filename, frame)
print(f&quot; Image captured and saved as &#39;{filename}&#39;&quot;)
# ===== Run multi3.py logic after capture =====
run_multi3() # Call the function defined below
elif key.lower() == &#39;q&#39;:
break
picam.stop_preview()
picam.stop()
print(&quot;Camera stopped.&quot;)
if __name__ == &quot;__main__&quot;:
main()