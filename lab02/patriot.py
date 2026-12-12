# The Patriot clock bug, Dhahran, 25 February 1991
# Source: U.S. GAO report IMTEC-92-26
import math

TICK = 0.1           # the clock counts tenths of a second
BITS = 23            # binary digits the register keeps
SCUD_SPEED = 2000    # metres per second, roughly

# Step 1: what the register really stores for 0.1
stored = math.floor(TICK * 2**BITS) / 2**BITS
error_per_tick = TICK - stored
# TODO: print stored with 12 decimal places, and error_per_tick in e-notation
print(f"Stored value: {stored:.12f}")
print(f"Error per tick: {error_per_tick:.2e}")

# Step 2: let the battery run for 100 hours
hours = 100
ticks = hours * 60 * 60 * 10
# TODO: how many tenths of a second in 100 hours?
drift = ticks * error_per_tick          # TODO: total error after that many ticks
# TODO: print ticks with commas, drift with 4 decimals,
#       and the range-gate shift in metres (drift * SCUD_SPEED)
print(f"Ticks in {hours} hours: {ticks:,}")
print(f"Clock drift: {drift:.4f} seconds")
print(f"Range-gate shift: {drift * SCUD_SPEED:.2f} metres")
# Step 3: check your answer against the GAO's 0.3433 s using math.isclose
print("Matches GAO's 0.3433 s:", math.isclose(drift, 0.3433, rel_tol=1e-4))