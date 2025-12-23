# ==============================================================================
# UNIBOTS NAVIGATION BRAIN - VERSION 1.0 (MOCK MODE)
# AUTHOR: Moheet (The Architect) & Gemini (The Engineer)
# PURPOSE: This is the "Decision Engine". It decides WHAT to do, not HOW to do it.
# ==============================================================================

# 1. IMPORTS
# We need 'time' to track the 180-second match clock.
import time
# We need 'random' to PRETEND we are seeing things (since we don't have sensors yet).
import random

# ==============================================================================
# CLASS: MOCK SENSORS
# REASONING: We don't have the real LiDAR or Camera connected yet.
# So, we build a "Fake" sensor class that gives us random data.
# This allows us to test our LOGIC before the hardware is even built.
# ==============================================================================
class MockSensors:
    def __init__(self):
        # We start a timer when the robot wakes up so we know when 180s is up.
        self.start_time = time.time()

    # FUNCTION: Get Time Left
    # Checks the system clock to see how many seconds remain in the match.
    def get_time_left(self):
        # Current time minus start time gives us "Time Elapsed".
        elapsed = time.time() - self.start_time
        # The game is 180 seconds long.
        remaining = 180 - elapsed
        return remaining

    # FUNCTION: Can See Yellow Ball?
    # This simulates the Camera. It returns True or False.
    def can_see_yellow_ball(self):
        # LOGIC: roll a dice. 10% chance we see a ball. 90% chance we see nothing.
        # This simulates the robot spinning around looking for targets.
        possible_outcomes = [True, False, False, False, False, False, False, False, False, False]
        return random.choice(possible_outcomes)

    # FUNCTION: Has Cargo?
    # This simulates a switch in the scoop. Is it full?
    def has_cargo(self):
        # LOGIC: 25% chance the scoop is full.
        return random.choice([True, False, False, False])

# ==============================================================================
# MAIN EXECUTION LOOP (THE BRAIN)
# This is where the actual thinking happens.
# ==============================================================================
def run_brain():
    # STEP 1: Wake up the sensors
    # We create an instance of our "Fake" sensors to start getting data.
    sensors = MockSensors()

    # STEP 2: Set the initial State
    # The robot always starts doing NOTHING (Idle) or SEARCHING.
    # We will call it "SEARCH" for now.
    current_state = "SEARCH"

    print("🤖 SYSTEM ONLINE. UNIBOTS NAVIGATION STACK ACTIVATED.")
    print("🥊 FIGHT MODE: ON")
    time.sleep(1) # Pause for dramatic effect

    # STEP 3: The Infinite Loop
    # The robot's brain must never stop. It loops thousands of times a second.
    while True:
        # --- PHASE A: GATHER DATA (PERCEPTION) ---
        # Before we decide anything, we need to know the facts.
        
        # Fact 1: How much time do we have?
        time_left = sensors.get_time_left()
        
        # Fact 2: Do I see a target (Yellow Ball)?
        see_ball = sensors.can_see_yellow_ball()
        
        # Fact 3: Is my scoop full?
        is_full = sensors.has_cargo()

        # --- PHASE B: THE DECISION TREE (THE STRATEGY) ---
        # This is the "Hierarchy of Needs". We check the most important things first.

        # PRIORITY 1: TIME IS RUNNING OUT (Panic Mode)
        # If we have less than 15 seconds, forget everything and go home.
        if time_left < 15:
            current_state = "PANIC_RETURN"
            print(f"🚨 [TIME: {int(time_left)}s] PANIC! RETURNING TO BASE!")

        # PRIORITY 2: SCOOP IS FULL (Bank the points)
        # If we have balls, we need to deposit them. We can't carry infinite balls.
        elif is_full:
            current_state = "DEPOSIT"
            print(f"💰 [TIME: {int(time_left)}s] SCOOP FULL! Driving to Goal to score points.")

        # PRIORITY 3: TARGET IN SIGHT (The Hunter)
        # If we aren't full, and we see a yellow ball, GO GET IT.
        elif see_ball:
            current_state = "CHASE"
            print(f"👀 [TIME: {int(time_left)}s] YELLOW BALL SPOTTED! Locking on and driving forward!")

        # PRIORITY 4: NO TARGETS (The Explorer)
        # If we see nothing, we must spin or drive randomly to find something.
        else:
            current_state = "SEARCH"
            print(f"🕵️ [TIME: {int(time_left)}s] Scanning area... No targets found.")

        # --- PHASE C: WAIT ---
        # Real robots run fast, but for this demo, we sleep 1 second
        # so you can actually read the text scrolling on your screen.
        time.sleep(1)

        # CHECK: If time is up, kill the robot.
        if time_left <= 0:
            print("🛑 GAME OVER. SHUTTING DOWN.")
            break

# ==============================================================================
# ENTRY POINT
# This standard Python line just means: "If you run this file, start the brain."
# ==============================================================================
if __name__ == "__main__":
    run_brain()
    