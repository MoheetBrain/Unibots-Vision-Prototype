import cv2
import numpy as np

def detect_circles():
    cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION) # Use '1' if '0' fails

    print("🔵 LOOKING FOR CIRCLES... (Press 'q' to quit)")

    while True:
        ret, frame = cap.read()
        if not ret: break

        # 1. Turn to Grayscale (Color doesn't matter anymore)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # 2. Blur it (removes noise/carpet texture)
        gray = cv2.medianBlur(gray, 9)

        # 3. HOUGH CIRCLE TRANSFORM (The Magic)
        # This function scans the image for curve patterns.
        # 3. HOUGH CIRCLE TRANSFORM (Adjusted for "Strict Mode")
        circles = cv2.HoughCircles(
            gray, 
            cv2.HOUGH_GRADIENT, 
            dp=1.2,
            minDist=200,     # Don't let circles overlap!
            param1=100,      # High threshold for "Edge Detection" (Ignores soft textures)
            param2=75,       # High threshold for "Circle Shape" (Must be VERY round)
            minRadius=20,    
            maxRadius=150    # Allow slightly bigger objects for testing
        )

        # 4. DRAW & CALCULATE COORDINATES
        if circles is not None:
            # Get the circle coordinates
            circles = np.round(circles[0, :]).astype("int")
            
            # SORT: We only care about the Biggest Circle (The closest ball)
            # This line sorts them by Radius (r) so the biggest is first.
            circles = sorted(circles, key=lambda x: x[2], reverse=True)
            
            # Get the Winner (Closest Ball)
            (x, y, r) = circles[0]

            # --- THE MATH (Output for Navigation) ---
            # 1. Calculate Error (Is the ball Left or Right?)
            # Frame width is usually 1280 or 1920. We find the center.
            screen_center_x = frame.shape[1] // 2
            offset_x = x - screen_center_x
            
            # 2. Estimate Distance (Bigger Circle = Closer)
            # This is a rough formula: Distance = Constant / Radius
            # You can tune '2000' later with a measuring tape.
            if r > 0:
                distance_cm = 2000 / r 
            else:
                distance_cm = 0

            # --- DRAWING ---
            # Draw the outer circle (Green)
            cv2.circle(frame, (x, y), r, (0, 255, 0), 4)
            # Draw the center dot (Red)
            cv2.circle(frame, (x, y), 3, (0, 0, 255), 3)
            
            # Display the Math on Screen
            label = f"Turn: {offset_x}px | Dist: {int(distance_cm)}cm"
            cv2.putText(frame, label, (x-50, y-20), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            # --- PRINT TO TERMINAL (This is what the Nav team needs) ---
            print(f"🎯 TARGET DATA: Offset={offset_x} (Neg=Left/Pos=Right) | Dist={int(distance_cm)}cm")

        # 5. SHOW THE RESULT
        cv2.imshow("Circle Hunter", frame)

        # 6. QUIT BUTTON
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # CLEANUP
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    detect_circles()