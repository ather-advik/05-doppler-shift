# doppler-shift

Compute classical and relativistic radial-velocity wavelength shifts with explicit sign convention.

Run tests with `python -m unittest -v test_doppler_shift.py`. This is experimental software; outputs depend on supplied inputs and do not imply scientific or security certification. AI assistance was used in implementation; users should review the code before relying on it.

From the repository root in PowerShell, run:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```

Import the project-specific `solve` function from the package named in its source folder. The test file contains the verified reference input and expected result.
