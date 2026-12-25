"""Rig geometry, calibration and acceptance limits."""

# Torque arm length from shaft centre to the load cell contact pad.
ARM_LENGTH_M = 0.080

# One reflective marker on the shaft, one pulse per revolution.
TACH_PULSES_PER_REV = 1

# No load current measured once during a free spin check before the load cell
# is touched. The analysis subtracts it from the step current.
NO_LOAD_CURRENT_A = 0.55

# Step profile: duty cycle, hold time and sample rate.
STEP_DUTIES = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
STEP_SECONDS = 4.0
SAMPLE_HZ = 10

# Acceptance limits for a pass verdict.
MAX_STEADY_TEMP_C = 75.0
MAX_STEADY_CURRENT_A = 8.0
MIN_MEAN_KT = 0.030
MAX_MEAN_KT = 0.050
MIN_PEAK_EFFICIENCY_PCT = 55.0
MIN_CAPTURED_STEPS = 5
