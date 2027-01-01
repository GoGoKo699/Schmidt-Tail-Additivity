# Verifying the finite examples

Use Python 3.10 or later with NumPy. Run the following command from the repository root, with assertions enabled.

```sh
python3 verification/check.py
```

Expected output

```text
210 two-sector entropy and majorant tests passed.
```

The test constructs pairs of independent random isometries for input dimensions 3 through 8. It compares the positive majorant and the two-sector entropy bound at five tail masses using spectra of the output matrices. These trials check the bound under coherent recombination. They do not reproduce the external unbounded-gap examples.

[Scientific reading route](../science/README.md) · [Test source](check.py) · [Overview](../README.md)
