# Central Tendency and Measures of Dispersion

## Objective

Calculate mean, median, mode, population and sample variance, and population and sample standard deviation using manual formulas, Python's `statistics` library, NumPy, and SciPy. The script prints results from each approach for comparison and includes commented datasets for edge-case testing.

## Dataset

```python
data = [12, 15, 18, 18, 20, 22, 25, 25, 25, 30]
```

The dataset contains 10 observations.

## Concepts Covered

### 1. Mean
`avg = sum of all obs / no. of obs`

### 2. Median
`median = middle obs (after sort)`  
- for odd --> exact middle val  
- for even --> avg of 2 mid vals  

### 3. Mode
`mode = val(s) that occur most frequently`  
- if all vals occur equally often (e.g. `[1, 2, 3, 4]`) --> all vals returned as modes (matches `statistics.multimode()`)  

### 4. Population Variance
`pop var = sum((x - mean)^2) / N`  
- used when dataset is the entire population  

### 5. Sample Variance
`sample var = sum((x - mean)^2) / (n - 1)`  
- used for a sample (Bessel's correction: divides by `n - 1` instead of `n`)  

### 6. Population Standard Deviation
`pop sd = sqrt(pop var)`  

### 7. Sample Standard Deviation
`sample sd = sqrt(sample var)`  

## Implementation Approaches

Run `Central Tendancy Dispersion.py` to see the four printed result sections:

1. **Math (manual formulas):** loops calculate the sum, frequency counts, and squared deviations. The median is found from a sorted list, and `math.sqrt` converts variance to standard deviation.
2. **Python `statistics`:** uses `mean`, `median`, `multimode`, `pvariance`, `variance`, `pstdev`, and `stdev`.
3. **NumPy:** uses `array`, `mean`, `median`, `unique(..., return_counts=True)`, `var`, and `std`. Using `unique` instead of `bincount` allows support for negative numbers, floats, and multiple modes. The `ddof=0` argument uses the population denominator $n$; `ddof=1` uses the sample denominator $n - 1$.
4. **SciPy:** uses `scipy.stats.tmean`, `mode`, `tvar`, and `tstd` (with `limits=None`) for mean, mode, variance, and standard deviation, and `numpy.median` for the median. `ddof=0` gives the population measures and `ddof=1` gives the sample measures.

The script requires NumPy and SciPy in addition to Python's standard library. The displayed mode format varies: the manual, `statistics`, and NumPy sections print a list of all tied modes, while SciPy's `mode()` returns one mode. When multiple values tie, SciPy returns the smallest; it does not return all tied modes. The NumPy mode implementation uses `numpy.unique(arr, return_counts=True)` so both unique values and their frequencies are returned.

## Results and Comparison

| Statistic | Math (manual) | `statistics` | NumPy | SciPy |
|---|---:|---:|---:|---:|
| Mean | 21.000000 | 21.000000 | 21.000000 | 21.000000 |
| Median | 21.000000 | 21.000000 | 21.000000 | 21.000000 |
| Mode | [25] | [25] | [25] | 25 |
| Population variance | 26.600000 | 26.600000 | 26.600000 | 26.600000 |
| Sample variance | 29.555556 | 29.555556 | 29.555556 | 29.555556 |
| Population standard deviation | 5.157519 | 5.157519 | 5.157519 | 5.157519 |
| Sample standard deviation | 5.436502 | 5.436502 | 5.436502 | 5.436502 |

The sum of squared deviations from the mean is 266. The four approaches produce identical numeric results for this dataset, up to floating-point rounding.

## Edge Case Testing

The script includes commented test datasets for these edge cases:

1. **Empty dataset (`data = []`):**
   - Without a guard check, manual loops raise a `ZeroDivisionError`, `statistics` raises a `StatisticsError`, and NumPy/SciPy return `nan` with runtime warnings.
   - An explicit `if n == 0:` check exits the program gracefully with a clear message.
2. **Negative numbers (`data = [-5, -2, -2, 0, 3]`):**
   - All four approaches agree numerically (`Mean: -1.2`, `Median: -2`, mode `-2`). The manual, `statistics`, and NumPy sections display the mode as a one-item list; SciPy displays a scalar. Using `numpy.unique()` avoids the `ValueError` raised by `numpy.bincount()` on negative inputs.
3. **Multiple modes (`data = [1, 2, 2, 3, 3, 4]`):**
   - The manual, `statistics.multimode()`, and NumPy implementations return all tied modes as a list (`[2, 3]`).
   - `scipy.stats.mode()` returns only the smallest tied mode (`2`), not every mode.
4. **One observation (`data = [10]`):**
   - Mean = 10, median = 10, and mode = 10.
   - Population variance = 0 and population standard deviation = 0 because the only value equals the mean.
   - Sample variance and sample standard deviation are undefined: their formulas divide by `n - 1`, which is zero for `n = 1`. There are no degrees of freedom to estimate sample dispersion from a single observation.
   - In the current script, the manual section prints `nan` for both sample measures, then `statistics.stdev()` raises `StatisticsError` because it requires at least two observations. Consequently, the script stops before printing the remaining `statistics`, NumPy, or SciPy results for this dataset.

## Observations

- The mean and median are both `21` for this dataset.
- `25` is the most frequent value, appearing three times.
- The sum of squared deviations is 266; dividing by 10 gives population variance 26.6, while dividing by 9 gives sample variance approximately 29.555556.
- Sample variance is larger than population variance because it uses the `n - 1` denominator.
- Standard deviation is expressed in the same units as the original data; variance is in squared units.
