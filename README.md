# Motor Test Rig

A bench fixture for a small 42 mm BLDC motor, a Python step test that writes a pass or fail report and CSV, and a browser readout of the same analysis.

![Isometric render of the Motor Test Rig: base plate, blue bearing uprights, orange clamp cradle, gold torque arm on a grey load cell, green driver board mount and purple sensor bracket](cad/motor_test_rig.png)

**This is a design and a mock bench run. The fixture has not been built or printed yet, and the mock backend produces synthetic data. No motor was run.**

## What is in the repo

- **Mechanical design:** [`cad/motor_test_rig.scad`](cad/motor_test_rig.scad) with exported STL for the assembly at [`cad/motor_test_rig.stl`](cad/motor_test_rig.stl), separate STL parts under [`cad/stl/`](cad/stl/), and the render above at [`cad/motor_test_rig.png`](cad/motor_test_rig.png).
- **Test program:** [`run_step_test.py`](run_step_test.py) with the analysis in [`motor_test/`](motor_test/) and four unit tests in [`tests/`](tests/).
- **Committed mock outputs:** [`reports/report.txt`](reports/report.txt), [`reports/samples.csv`](reports/samples.csv), [`reports/steps.csv`](reports/steps.csv) and [`reports/report.json`](reports/report.json).
- **Live demo:** [`demo/index.html`](demo/index.html), analysis port [`demo/analysis.js`](demo/analysis.js), frozen mock capture [`demo/sample-data.js`](demo/sample-data.js) and a screenshot at [`demo/screenshot.png`](demo/screenshot.png).

## The fixture

The rig holds a 42 mm BLDC motor in a split clamp sleeve between two bearing uprights. The sleeve pivots on trunnions at the motor axis. A torque arm bolted to the sleeve presses on an 80 mm bar load cell, so the load cell reads reaction torque while the shaft spins a light load or runs free. The base also carries a mount for the driver board and a bracket for an optical tach sensor aimed at a reflective marker on the shaft.

It is meant to be simple enough to print or machine: one base plate, two identical uprights, a cradle, a torque arm, a load cell bracket, a driver board mount and a sensor bracket. Fasteners are M3, M4 and M5 hardware. All printed parts sit flat or on a simple face for printing.

The CAD is a reference layout, not a copy of any existing hardware. It has **not been built or printed yet**, and no fit or load test has been done. See [`cad/README.md`](cad/README.md) for the part list and print notes.

## The step test

```bash
python3 run_step_test.py --backend mock --out reports
```

The test ramps the duty cycle through six steps: 0, 20, 40, 60, 80 and 100 percent. Each step holds for 4 seconds at 10 samples per second. The script samples current, bus voltage, temperature, load cell force and tach pulses. For the last half of each step it computes:

- torque from load cell force and the 80 mm torque arm
- speed from tach pulses, one pulse per revolution
- input power, output power and efficiency
- torque constant Kt from torque divided by current minus the 0.55 A no load current

It then checks step capture, temperature, current, torque constant and efficiency and writes a pass or fail verdict to `report.txt`, `samples.csv`, `steps.csv` and `report.json`.

The sample mock capture passes: mean Kt 0.0403 N m/A, peak efficiency 85.3 percent, max steady current 3.84 A and max steady temperature 47.1 C with no load current 0.55 A. The torque constant and efficiency use the simple plant model behind the mock backend. They are not measurements from a real motor.

Run the unit tests:

```bash
python3 -m unittest discover -s tests -v
```

Plot the mock capture (needs matplotlib). The figure is synthetic mock data,
same as the capture it is drawn from:

```bash
python3 tools/plot_mock_run.py   # writes reports/mock_run.png
```

![Mock bench run plot, synthetic data, no motor was run](reports/mock_run.png)

## What is real and what is simulated

- **Real:** the OpenSCAD source, the exported STL files, the render, the Python analysis and report writer, the CSV outputs, the unit tests and the browser analysis port.
- **Simulated:** the capture. The mock backend produces synthetic data from a small motor model with seeded noise, so the script runs with no hardware attached. The browser demo runs the same analysis on a frozen copy of that capture.
- **Not built yet:** the fixture has not been printed or machined. No load cell, driver, motor or tachometer is wired. The hardware backend is a placeholder and raises `NotImplementedError`.

## Run the demo

![Mock bench readout with current, temperature and torque plots, mean Kt 0.0403 N m/A, peak efficiency 85.3 percent and a PASS verdict](demo/screenshot.png)

Live demo: https://dwijjoshi14.github.io/demos/motor-test-rig/

Or from the repo root:

```bash
python3 -m http.server 8000 --directory demo
```

Open http://localhost:8000, press **Run step test** and watch the step sweep fill the current, temperature and torque plots. The page prints the computed constants, per step table, checks and a pass or fail verdict. **This is a mock bench run of the same analysis the Python script uses.** The capture is synthetic data from the mock backend.

Check that the browser analysis matches Python on the sample capture:

```bash
python3 tools/export_demo_capture.py
node tools/check_demo_analysis.js
```

## What is left

- Print or machine the fixture and check the fits.
- Add the motor, load cell, driver, current and voltage sensing, temperature sensor and tachometer.
- Implement the hardware backend and take a real step test capture.
- Replace the synthetic sample capture with real bench data and record measured results.

Story page: https://dwijjoshi14.github.io/#/work/motor-test-rig
