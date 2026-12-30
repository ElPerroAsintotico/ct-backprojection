# Where did those streaks come from?

I started with a known object, measured it from different angles and tried to reconstruct it. That gives me something a real scan rarely offers: a reference image against which I can measure every error.

![Four filtered backprojections of the same Shepp–Logan phantom. Streaks fade and small ellipses become clearer as the number of views increases.](views.png)

## Reproduce the comparison

```sh
# Python 3.12, in a fresh virtual environment
python -m pip install -r requirements.txt
python reconstruction.py
```

For each view count, [reconstruction.py](reconstruction.py) samples equally spaced angles over a half turn. The Radon transform turns the image into a sinogram, one column per view. Filtered backprojection applies the same ramp filter in each run and spreads the measurements back across the image.

| Views | Root mean square error |
| ---: | ---: |
| 8 | 0.36832 |
| 32 | 0.12715 |
| 100 | 0.04571 |
| 400 | 0.03069 |

With eight views you can recognise the outline, but every projection leaves a line across it. More angles fill in the missing directions. The remaining error also reflects discretisation and interpolation.

This is a controlled extension of our medical imaging coursework. It uses the [Shepp–Logan phantom in scikit-image](https://scikit-image.org/docs/stable/auto_examples/transform/plot_radon_transform.html) with no added noise. The experiment isolates angular sampling and cannot determine the dose or image quality of a clinical scanner.
