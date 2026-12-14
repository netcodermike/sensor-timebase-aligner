# Sensor Timebase Aligner

Map timestamps between two clocks using two synchronization anchors and estimate their rate difference.

![Sample run from Sensor Timebase Aligner](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Give two increasing [source milliseconds, reference milliseconds] pairs. The mapping is linear and can extrapolate. Use anchors bracketing the measurements for an interpolated estimate.

Samples equal to either anchor return its exact reference timestamp. The report gives zero-based indices for samples that require extrapolation, in addition to their count.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.
