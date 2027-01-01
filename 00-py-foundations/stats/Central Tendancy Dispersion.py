import math
import statistics
import numpy
import scipy.stats

'''
FORMULAS USED:

1. Mean = (Sum of all values) / n
2. Median = Middle value of sorted list (if n is even, average of two middle values)
3. Mode = Value(s) that appear most frequently.
       Note: If all values occur equally often (e.g., [1, 2, 3, 4]), all values
       are returned as modes, matching Python's statistics.multimode() behavior.

4. Population Variance (pvar) = Sum((x - mean)^2) / n
5. Population Standard Deviation (psd) = sqrt(pvar)

6. Sample Variance (svar) = Sum((x - mean)^2) / (n - 1)
7. Sample Standard Deviation (ssd) = sqrt(svar)

LIBRARIES & METHODS:

1. math: Used for basic math operations (powers, square roots, trigonometry).
   Methods used: math.sqrt()

2. statistics: Built-in Python library for basic descriptive statistics on small lists.
   Methods used: mean(), median(), multimode(), pstdev(), pvariance(), stdev(), variance()

3. numpy: Used for fast numerical computing, large arrays, and matrix math.
   Methods used: array(), mean(), median(), unique(), max(), std(), var()

4. scipy (scipy.stats): Used for advanced scientific math, probability, and hypothesis testing.
   Methods used: scipy.stats.tmean(), scipy.stats.mode(), scipy.stats.tvar(), scipy.stats.tstd()
'''

# Test datasets:
data = [12, 15, 18, 18, 20, 22, 25, 25, 25, 30]
# data = [-5, -2, -2, 0, 3]       # Negative numbers test
# data = [1, 2, 2, 3, 3, 4]       # Multiple modes test
# data = [1, 2, 3, 4]             # Equal frequency (no unique mode) test
# data = []                       # Empty dataset test

n = len(data)

# IF DATASET IS EMPTY, EXIT PROGRAM
if n == 0:
    print("Dataset is empty. Cannot compute central tendency or dispersion.")
    exit()

# ==== MATH ====
# MEAN
tot = 0
for i in data:
    tot += i
m_mean = tot / n

# MEDIAN
s = sorted(data)
mid = n // 2
if n % 2 == 0:
    m_median = (s[mid - 1] + s[mid]) / 2
else:
    m_median = s[mid]

# MODE
freq = {}
for i in data:
    freq[i] = freq.get(i, 0) + 1

max_freq = max(freq.values())
m_mode = []
for k, v in freq.items():
    if v == max_freq:
        m_mode.append(k)

# VARIANCE & STANDARD DEVIATION
sq_diff = 0
for i in data:
    sq_diff += (i - m_mean) ** 2

m_pvar = sq_diff / n
m_psd = math.sqrt(m_pvar)

if n > 1:
    m_svar = sq_diff / (n - 1)
    m_ssd = math.sqrt(m_svar)
else:
    m_svar = float("nan")
    m_ssd = float("nan")

print("==== MATH ====")
print("Mean:", m_mean)
print("Median:", m_median)
print("Mode:", m_mode)
print("Population SD:", m_psd)
print("Population Var:", m_pvar)
print("Sample SD:", m_ssd)
print("Sample Var:", m_svar)
print()

# ==== STATISTICS ====
# MEAN
s_mean = statistics.mean(data)

# MEDIAN
s_median = statistics.median(data)

# MODE
s_mode = statistics.multimode(data)

# VARIANCE & STANDARD DEVIATION
s_psd = statistics.pstdev(data)
s_pvar = statistics.pvariance(data)
s_ssd = statistics.stdev(data)
s_svar = statistics.variance(data)

print("==== STATISTICS ====")
print("Mean:", s_mean)
print("Median:", s_median)
print("Mode:", s_mode)
print("Population SD:", s_psd)
print("Population Var:", s_pvar)
print("Sample SD:", s_ssd)
print("Sample Var:", s_svar)
print()

# ==== NUMPY ====
arr = numpy.array(data)

# MEAN
n_mean = numpy.mean(arr)

# MEDIAN
n_median = numpy.median(arr)

# MODE (Supports negative numbers, floats, and multiple modes)
vals, counts = numpy.unique(arr, return_counts=True)
max_c = numpy.max(counts)
n_mode = []
for i in range(len(vals)):
    if counts[i] == max_c:
        n_mode.append(vals[i].item())

# VARIANCE & STANDARD DEVIATION
n_psd = numpy.std(arr, ddof=0)
n_pvar = numpy.var(arr, ddof=0)
n_ssd = numpy.std(arr, ddof=1)
n_svar = numpy.var(arr, ddof=1)

print("==== NUMPY ====")
print("Mean:", n_mean)
print("Median:", n_median)
print("Mode:", n_mode)
print("Population SD:", n_psd)
print("Population Var:", n_pvar)
print("Sample SD:", n_ssd)
print("Sample Var:", n_svar)
print()

# ==== SCIPY ====
# MEAN & MEDIAN (Focused on SciPy's statistical functions)
sc_mean = scipy.stats.tmean(data)
sc_median = numpy.median(data)

# MODE (Returns single smallest mode by default)
sc_mode = scipy.stats.mode(data).mode.item()

# VARIANCE & STANDARD DEVIATION
sc_psd = scipy.stats.tstd(data, limits=None, ddof=0)
sc_pvar = scipy.stats.tvar(data, limits=None, ddof=0)
sc_ssd = scipy.stats.tstd(data, limits=None, ddof=1)
sc_svar = scipy.stats.tvar(data, limits=None, ddof=1)

print("==== SCIPY ====")
print("Mean:", sc_mean)
print("Median:", sc_median)
print("Mode:", sc_mode)
print("Population SD:", sc_psd)
print("Population Var:", sc_pvar)
print("Sample SD:", sc_ssd)
print("Sample Var:", sc_svar)
