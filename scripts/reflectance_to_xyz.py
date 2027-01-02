#!/usr/bin/env python3
"""
reflectance_to_xyz.py

Convert spectral reflectance data to CIE XYZ tristimulus values using the
colour-science library.

The CSV input has no header. Each non-empty row contains one spectrum as
comma-separated reflectance values with a period as the decimal separator.
All rows must have the same number of values. --range defines the first and
last wavelengths; the step is inferred from the first row. The integration
method is used automatically when the inferred step is not supported by
ASTM E308.

Without --output, the script prints tables for the CIE 1931 and CIE 2015
2-degree standard observers. Use --illuminant to limit the tables to one
illuminant; otherwise all illuminants are included.

JSON output
-----------
Use --output FILE and --ramp CODE to write one UTF-8 JSON file per ramp.
The accepted ramp codes are R (Red), G (Green), B (Blue), Y (Yellow),
M (Magenta), C (Cyan), and W (Greyscale, from black to white).

The file contains one result for every combination of the two observers and
all illuminants in colour.SDS_ILLUMINANTS, using their exact library names.

    {
      "ramp": "Greyscale",
      "sample": [0, 1, 2],
      "wavelengthRangesNm": [[410, 510], [560, 730]],
      "results": [
        {
          "cmf": "CIE 1931 2 Degree Standard Observer",
          "illuminant": "D65",
          "X": [0.2, 4.1, 19.3],
          "Y": [0.3, 4.4, 20.4],
          "Z": [0.4, 4.9, 22.1]
        }
      ]
    }

The wavelengthRangesNm field lists the inclusive first and last sampled
wavelengths of each consecutive run not excluded by --ignore, in nanometers.

Only one observer/illuminant pair is shown here. The sample vector lists
zero-based indices in the order of the input spectra, not digital patch
codes, normalized levels, or bit depth. In each result, X[i], Y[i], and Z[i]
belong to sample[i]. XYZ values are JSON numbers rounded to six decimal
places. If any input spectrum or XYZ result is invalid, the script exits
with an error without creating or overwriting the output file.

Examples
--------
# Single illuminant, print to stdout:
    python reflectance_to_xyz.py data.csv --range 380:730 --illuminant D65

# All illuminants, save the greyscale ramp to JSON:
    python reflectance_to_xyz.py data.csv --range 380:730 --ramp W --output greyscale.json

# With ignored ranges set to zero:
    python reflectance_to_xyz.py data.csv --range 380:730 \\
        --illuminant D50 --ignore 380:400 700:730
"""

import argparse
import csv
import json
import math
import sys

import numpy as np
import colour

CMF_NAMES = (
    "CIE 1931 2 Degree Standard Observer",
    "CIE 2015 2 Degree Standard Observer",
)
RAMP_NAMES = {
    "R": "Red",
    "G": "Green",
    "B": "Blue",
    "Y": "Yellow",
    "M": "Magenta",
    "C": "Cyan",
    "W": "Greyscale",
}

XYZResults = dict[tuple[str, str], list[np.ndarray]]


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_wavelength_range(value: str) -> tuple:
    parts = value.split(":")
    if len(parts) != 2:
        raise argparse.ArgumentTypeError(
            "Expected format START:END (e.g. 380:730)."
        )
    try:
        start, end = (float(part) for part in parts)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "Wavelengths must be numeric (e.g. 380:730)."
        ) from exc
    if not math.isfinite(start) or not math.isfinite(end) or start >= end:
        raise argparse.ArgumentTypeError(
            "START and END must be finite wavelengths, with START less than END."
        )
    return start, end


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert spectral reflectance data to CIE XYZ tristimulus values.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )

    parser.add_argument(
        "input_file",
        help=(
            "Path to a comma-separated CSV with one spectrum per row. "
            "Use a period as the decimal separator."
        ),
    )
    parser.add_argument(
        "--range",
        type=parse_wavelength_range,
        required=True,
        metavar="START:END",
        dest="wavelength_range",
        help=(
            "Wavelength range in nm, e.g. 380:730. Step is inferred from the "
            "number of values per row."
        ),
    )
    parser.add_argument(
        "--illuminant",
        type=str,
        default=None,
        metavar="NAME",
        help=(
            "Limit the terminal tables to one illuminant (e.g. D65 or D50). "
            "Cannot be used with --output."
        ),
    )
    parser.add_argument(
        "--ignore",
        nargs="+",
        metavar="START:END",
        default=None,
        help=(
            "Wavelength ranges to ignore, e.g. --ignore 380:400 700:730. "
            "Values in these ranges are set to 0."
        ),
    )
    parser.add_argument(
        "--ramp",
        choices=RAMP_NAMES,
        help="Measured ramp code (W is Greyscale). Required with --output.",
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        metavar="FILE",
        help="Output JSON file path. If omitted, results are printed as terminal tables.",
    )

    args = parser.parse_args()
    if args.output is not None:
        if args.ramp is None:
            parser.error("--output requires --ramp.")
        if args.illuminant is not None:
            parser.error("--illuminant is only available without --output.")
    return args


# ---------------------------------------------------------------------------
# File reading
# ---------------------------------------------------------------------------

def read_reflectance(path: str) -> list[np.ndarray]:
    """
    Read a reflectance file and return a list of 1-D numpy arrays.

    Each non-empty CSV row is parsed separately into a numpy array of floats,
    so a file with multiple rows will produce multiple datasets.
    """
    samples = []
    with open(path, "r", encoding="utf-8") as fh:
        raw_lines = fh.readlines()

    data_lines = [ln.strip() for ln in raw_lines if ln.strip()]

    if not data_lines:
        raise ValueError("Input file contains no data rows.")

    for row_index, line in enumerate(data_lines, start=1):
        try:
            tokens = next(csv.reader([line], strict=True))
        except csv.Error as exc:
            raise ValueError(f"Invalid CSV at data row {row_index}: {exc}") from exc
        floats = []
        for column_index, token in enumerate(tokens, start=1):
            tok = token.strip()
            try:
                value = float(tok)
            except ValueError as exc:
                raise ValueError(
                    f"Invalid numeric value '{tok}' at data row {row_index}, "
                    f"column {column_index}; expected comma-separated values "
                    "with a period as the decimal separator."
                ) from exc
            if not math.isfinite(value):
                raise ValueError(
                    f"Non-finite reflectance '{tok}' at data row {row_index}, "
                    f"column {column_index}."
                )
            floats.append(value)
        samples.append(np.array(floats, dtype=float))

    return samples


# ---------------------------------------------------------------------------
# Ignore-range helpers
# ---------------------------------------------------------------------------

def parse_ignore_ranges(tokens: list) -> list:
    """
    Parse ['380:400', '700:730'] → [(380.0, 400.0), (700.0, 730.0)].
    """
    ranges = []
    for token in tokens:
        parts = token.split(":")
        if len(parts) != 2:
            raise ValueError(
                f"Invalid --ignore value '{token}'. Expected format: START:END (e.g. 380:400)."
            )
        start, end = float(parts[0]), float(parts[1])
        if start >= end:
            raise ValueError(
                f"Ignore range start ({start}) must be less than end ({end})."
            )
        ranges.append((start, end))
    return ranges


def build_valid_mask(wavelengths: np.ndarray, ignore_ranges: list) -> np.ndarray:
    """Return a boolean mask: True = wavelength is NOT in any ignored range."""
    mask = np.ones(len(wavelengths), dtype=bool)
    for start, end in ignore_ranges:
        mask &= ~((wavelengths >= start) & (wavelengths <= end))
    return mask


def retained_wavelength_ranges(
    wavelengths: np.ndarray, valid_mask: np.ndarray
) -> list[tuple[float, float]]:
    """Return the inclusive endpoints of each consecutive retained run."""
    boundaries = np.flatnonzero(np.diff(valid_mask, prepend=False, append=False))
    starts = wavelengths[boundaries[::2]].tolist()
    ends = wavelengths[boundaries[1::2] - 1].tolist()
    return list(zip(starts, ends))


# ---------------------------------------------------------------------------
# Ignore-range processing
# ---------------------------------------------------------------------------

def zero_ignored_ranges(
    values: np.ndarray,
    valid_mask: np.ndarray,
) -> np.ndarray:
    """Set values in ignored wavelength ranges to zero."""
    filled = values.copy()
    filled[~valid_mask] = 0.0
    return filled


# ---------------------------------------------------------------------------
# Illuminant resolution
# ---------------------------------------------------------------------------

def resolve_illuminants(name: str | None) -> list[tuple[str, colour.SpectralDistribution]]:
    """
    Return a list of (name, SpectralDistribution) pairs.
    If name is None, returns all illuminants sorted by name.
    """
    if name is not None:
        if name not in colour.SDS_ILLUMINANTS:
            available = sorted(colour.SDS_ILLUMINANTS.keys())
            raise ValueError(
                f"Unknown illuminant '{name}'.\n"
                f"Available illuminants:\n  " + "\n  ".join(available)
            )
        return [(name, colour.SDS_ILLUMINANTS[name])]
    return [(k, colour.SDS_ILLUMINANTS[k]) for k in sorted(colour.SDS_ILLUMINANTS.keys())]


# ---------------------------------------------------------------------------
# Conversion and output
# ---------------------------------------------------------------------------

def _xyz_conversion_method(step: float) -> str:
    if any(math.isclose(step, interval, rel_tol=1e-9) for interval in (1, 5, 10, 20)):
        return "ASTM E308"
    return "Integration"


def calculate_xyz(
    spectra: list[colour.SpectralDistribution],
    illuminants: list[tuple[str, colour.SpectralDistribution]],
    method: str,
) -> XYZResults:
    results = {}
    for cmf_name in CMF_NAMES:
        cmfs = colour.MSDS_CMFS[cmf_name]
        for ill_name, illuminant in illuminants:
            values = []
            for sample_index, spectrum in enumerate(spectra):
                context = f"Sample {sample_index}, CMF '{cmf_name}', illuminant '{ill_name}'"
                try:
                    xyz = colour.sd_to_XYZ(spectrum, cmfs=cmfs, illuminant=illuminant, method=method)
                except (ArithmeticError, AssertionError, RuntimeError, TypeError, ValueError) as exc:
                    raise ValueError(f"{context}: could not compute XYZ: {exc}") from exc
                if xyz.shape != (3,) or not np.isfinite(xyz).all():
                    raise ValueError(f"{context}: expected three finite XYZ values, got {xyz}.")
                values.append(xyz)
            results[cmf_name, ill_name] = values
    return results


def write_stdout(
    results: XYZResults,
    wavelength_range: tuple[float, float],
    step: float,
    method: str,
) -> None:
    range_start, range_end = wavelength_range
    print(f"Range     : {range_start} – {range_end} nm, step {step} nm")
    print(f"XYZ method: {method}")
    print()
    for (cmf_name, ill_name), values in results.items():
        print(f"CMF: {cmf_name}")
        print(f"Illuminant: {ill_name}")
        print(f"  {'Sample':<8s} {'X':>12} {'Y':>12} {'Z':>12}")
        print("  " + "-" * 46)
        for sample_index, (x, y, z) in enumerate(values):
            print(f"  {sample_index:<8d} {x:12.6f} {y:12.6f} {z:12.6f}")
        print()


def write_json(
    path: str,
    ramp: str,
    sample_count: int,
    wavelength_ranges: list[tuple[float, float]],
    results: XYZResults,
) -> None:
    records = []
    for (cmf_name, ill_name), values in results.items():
        fields = {
            "cmf": cmf_name,
            "illuminant": ill_name,
            **{
                axis: [round(float(value), 6) for value in column]
                for axis, column in zip("XYZ", zip(*values))
            },
        }
        field_lines = ",\n".join(
            f"      {json.dumps(key)}: {json.dumps(value, allow_nan=False)}"
            for key, value in fields.items()
        )
        records.append(f"    {{\n{field_lines}\n    }}")
    result_lines = ",\n".join(records)
    rounded_ranges = [[round(start, 3), round(end, 3)] for start, end in wavelength_ranges]
    document = (
        "{\n"
        f'  "ramp": {json.dumps(ramp)},\n'
        f'  "sample": {json.dumps(list(range(sample_count)))},\n'
        f'  "wavelengthRangesNm": {json.dumps(rounded_ranges, allow_nan=False)},\n'
        f'  "results": [\n{result_lines}\n  ]\n'
        "}\n"
    )
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(document)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    args = parse_args()
    range_start, range_end = args.wavelength_range

    try:
        samples = read_reflectance(args.input_file)
    except (OSError, ValueError) as exc:
        print(f"ERROR reading input file: {exc}", file=sys.stderr)
        sys.exit(1)

    expected_count = len(samples[0])
    if expected_count < 2:
        print(
            "ERROR: Data row 1 must contain at least two reflectance values to infer the wavelength step.",
            file=sys.stderr,
        )
        sys.exit(1)
    for row_index, sample in enumerate(samples, start=1):
        if len(sample) != expected_count:
            print(
                f"ERROR: Data row {row_index} contains {len(sample)} reflectance values; "
                f"expected {expected_count} as in the first row.",
                file=sys.stderr,
            )
            sys.exit(1)

    step = (range_end - range_start) / (expected_count - 1)
    wavelengths = np.linspace(range_start, range_end, expected_count)
    xyz_method = _xyz_conversion_method(step)

    try:
        ignore_ranges = parse_ignore_ranges(args.ignore or [])
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)

    valid_mask = build_valid_mask(wavelengths, ignore_ranges)
    if not valid_mask.any():
        print("ERROR: --ignore excludes all sampled wavelengths.", file=sys.stderr)
        sys.exit(1)
    ignored_wavelengths = wavelengths[~valid_mask].tolist()
    if ignored_wavelengths:
        samples = [zero_ignored_ranges(sample, valid_mask) for sample in samples]
    elif ignore_ranges:
        print(
            "WARNING: --ignore ranges do not overlap with any wavelength in the data. "
            "No wavelengths will be set to zero.",
            file=sys.stderr,
        )

    spectra = [
        colour.SpectralDistribution(dict(zip(wavelengths.tolist(), sample.tolist())))
        for sample in samples
    ]
    try:
        illuminants = resolve_illuminants(args.illuminant)
        results = calculate_xyz(spectra, illuminants, xyz_method)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)

    if ignored_wavelengths:
        wavelengths_text = ", ".join(f"{wavelength:g}" for wavelength in ignored_wavelengths)
        print(f"Ignored wavelengths (nm): {wavelengths_text}")

    if args.output is None:
        write_stdout(results, args.wavelength_range, step, xyz_method)
    else:
        wavelength_ranges = retained_wavelength_ranges(wavelengths, valid_mask)
        try:
            write_json(args.output, RAMP_NAMES[args.ramp], len(samples), wavelength_ranges, results)
        except OSError as exc:
            print(f"ERROR writing output file: {exc}", file=sys.stderr)
            sys.exit(1)
        print(f"XYZ method: {xyz_method}")
        print(f"Results written to: {args.output}")


if __name__ == "__main__":
    main()
