# FFIX Jump Rope - virtual Xbox 360 controller
# Sends virtual Xbox A presses using vgamepad.
# Timings based on car1bo/FFIXJumpRope (Xbox PC version).
#
# Requirements:
#   py -m pip install vgamepad
# The vgamepad installer may ask to install the ViGEmBus driver.
#
# Before running:
#   - Close reWASD or turn its remapping OFF to avoid multiple virtual pads.
#   - Start FFIX and stand at the jump-rope prompt, ready at "0 times".
#   - Make sure the game detects the virtual Xbox 360 controller.
#
# Press Ctrl+C in this window to stop safely.

import sys
import time

try:
    import vgamepad as vg
except ImportError:
    print("Missing dependency. Run: py -m pip install vgamepad")
    input("Press Enter to close...")
    sys.exit(1)

# Adjust this only if the timing misses on your PC.
FIRST_JUMP_DELAY_MS = 890
PRESS_DURATION_MS = 80
START_COUNTDOWN_SECONDS = 5
TOTAL_JUMPS = 1001  # The source script runs to 1001 to secure the achievement.

def build_intervals():
    """Return delays between successive A presses, for jumps 2..1001."""
    delays = []
    # Jumps 2 through 20
    delays.extend([667] * 19)
    # Jumps 21 through 50
    delays.extend([532] * 30)
    # Jumps 51 through 100
    delays.extend([467] * 50)
    # Jumps 101 through 200
    delays.extend([433] * 100)
    # Jumps 201 through 300: alternate 383 / 384 ms
    for jump in range(201, 301):
        delays.append(383 if jump % 2 == 1 else 384)
    # Jumps 301 through 1001: alternate 400 / 401 ms
    for jump in range(301, TOTAL_JUMPS + 1):
        delays.append(400 if jump % 2 == 1 else 401)
    return delays

def main():
    print("FFIX Jump Rope - virtual Xbox A")
    print("--------------------------------")
    print("A virtual Xbox 360 controller will be created.")
    print("Do not run reWASD remapping at the same time.")
    print()
    input('When FFIX is at "0 times" and Vivi is ready, press ENTER here...')

    pad = None
    try:
        pad = vg.VX360Gamepad()
        print("Virtual Xbox 360 controller created.")
        print(f"Starting in {START_COUNTDOWN_SECONDS} seconds. Switch to FFIX now.")
        for remaining in range(START_COUNTDOWN_SECONDS, 0, -1):
            print(f"{remaining}...")
            time.sleep(1)

        intervals = build_intervals()
        start = time.perf_counter()
        next_deadline = start
        jump = 1

        while True:
            # Press A
            pad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
            pad.update()
            time.sleep(PRESS_DURATION_MS / 1000.0)

            # Release A
            pad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
            pad.update()

            if jump % 25 == 0 or jump == 1:
                print(f"Jump {jump}/{TOTAL_JUMPS}")

            if jump >= TOTAL_JUMPS:
                break

            # Schedule the next press using an absolute clock to limit drift.
            delay_ms = FIRST_JUMP_DELAY_MS if jump == 1 else intervals[jump - 2]
            next_deadline += delay_ms / 1000.0
            remaining = next_deadline - time.perf_counter()
            if remaining > 0:
                time.sleep(remaining)

            jump += 1

        print()
        print(f"Finished: {TOTAL_JUMPS} virtual A presses sent.")
        print("Check FFIX for the achievement/result.")
        input("Press Enter to disconnect the virtual controller and close...")

    except KeyboardInterrupt:
        print("\nStopped by Ctrl+C.")
    finally:
        if pad is not None:
            try:
                pad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
                pad.update()
                pad.reset()
            except Exception:
                pass

if __name__ == "__main__":
    main()
