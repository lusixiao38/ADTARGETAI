import os
import cv2
import numpy as np

def remove_watermark_from_image(image_path):
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return False
    
    height, width = img.shape[:2]
    
    roi_height = int(height * 0.15)
    roi_width = int(width * 0.3)
    
    roi = img[0:roi_height, 0:roi_width]
    
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    
    _, threshold = cv2.threshold(gray, 220, 255, cv2.THRESH_BINARY)
    
    kernel = np.ones((3, 3), np.uint8)
    threshold = cv2.dilate(threshold, kernel, iterations=2)
    threshold = cv2.morphologyEx(threshold, cv2.MORPH_CLOSE, kernel, iterations=2)
    
    contours, _ = cv2.findContours(threshold, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    if len(contours) == 0:
        print(f"No watermark found in {image_path}")
        return False
    
    mask = np.zeros((height, width), dtype=np.uint8)
    
    for contour in contours:
        area = cv2.contourArea(contour)
        if area > 100:
            x, y, w, h = cv2.boundingRect(contour)
            cv2.rectangle(mask, (x, y), (x + w, y + h), 255, -1)
    
    kernel_dilate = np.ones((5, 5), np.uint8)
    mask = cv2.dilate(mask, kernel_dilate, iterations=3)
    
    result = cv2.inpaint(img, mask, 3, cv2.INPAINT_TELEA)
    
    cv2.imwrite(image_path, result)
    print(f"Watermark removed from: {image_path}")
    return True

def main():
    picture_dir = "static/picture"
    image_files = []
    
    for root, dirs, files in os.walk(picture_dir):
        for file in files:
            ext = file.lower()
            if ext.endswith('.png') or ext.endswith('.jpg') or ext.endswith('.jpeg'):
                image_files.append(os.path.join(root, file))
    
    print(f"Found {len(image_files)} image files")
    
    success_count = 0
    for image_file in image_files:
        if remove_watermark_from_image(image_file):
            success_count += 1
    
    print(f"Done! Processed {success_count}/{len(image_files)} files")

if __name__ == '__main__':
    main()