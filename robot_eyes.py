# ==============================================================================
# UNIBOTS VISION SYSTEM - "THE EYE"
# PURPOSE: Open Webcam, Find Yellow Object, Draw Box.
# ==============================================================================

import cv2  # This is OpenCV (The computer vision library)
import numpy as np # Math library for handling number arrays

def start_vision():
    # 1. OPEN THE CAMERA
    # '0' usually means the default laptop webcam.
    cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

    print("👀 LOOKING FOR YELLOW OBJECTS... (Press 'q' to quit)")

    while True:
        # 2. TAKE A PICTURE (FRAME)
        # 'ret' is True if camera works. 'frame' is the actual image.
        ret, frame = cap.read()
        
        if not ret:
            print("❌ Camera failed to capture!")
            break

        # 3. BLUR THE IMAGE SLIGHTLY
        # Why? It removes "noise" (little static dots) so the code doesn't get confused.
        blurred = cv2.GaussianBlur(frame, (11, 11), 0)

        # 4. CONVERT TO HSV COLOR SPACE
        # Humans see RGB (Red Green Blue). Robots find it easier to filter HSV.
        hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)

        # 5. DEFINE "AGGRESSIVE YELLOW"
        # We are widening the range massively.
        # Hue 10-50: Catches everything from "Orangey-Yellow" to "Greenish-Yellow".
        # Saturation 20: Catches very pale, faded, 50-year-old yellow.
        # Value 50: Catches yellow even if it's in a dark shadow.
        lower_yellow = np.array([10, 20, 50])
        upper_yellow = np.array([50, 255, 255])

        # 6. CREATE A MASK
        # This basically says: "Turn everything BLACK except the Yellow stuff."
        mask = cv2.inRange(hsv, lower_yellow, upper_yellow)

        # 7. FIND CONTOURS (SHAPES)
        # "Contours" are just the outlines of the white blobs on the mask.
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        # 8. DRAW THE BOX
        for contour in contours:
            # Calculate the area of the shape.
            area = cv2.contourArea(contour)
            
            # FILTER: Ignore tiny specs of dust. Only care about big yellow things.
            if area > 500:
                # Get the box coordinates (x, y, width, height)
                x, y, w, h = cv2.boundingRect(contour)
                
                # Draw a Green Box around it on the original frame
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                
                # Label it
                cv2.putText(frame, "TARGET ACQUIRED", (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # 9. SHOW THE RESULT
        # Open a window on your screen showing what the robot sees.
        cv2.imshow("Unibots Vision Feed", frame)
        # Also show the "Mask" so you understand how the robot thinks (Black/White view)
        cv2.imshow("Robot Brain View (Mask)", mask)

        # 10. QUIT BUTTON
        # If user presses 'q', stop the loop.
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # CLEANUP
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    start_vision()