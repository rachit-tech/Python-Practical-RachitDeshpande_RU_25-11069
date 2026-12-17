# Name: Rachit | Roll No: <YourRollNo> | Unit: 4 | Question: 4.3
# NumPy Numerical Sales Matrix Analyzer (30 days x 4 stores)
import numpy as np

rng = np.random.default_rng(42)
flat = rng.uniform(100, 1000, 120).round(1)       # 1D array of 120 values
data = flat.reshape(30, 4)                        # (days, stores)
weekly = data.reshape(3, 10, 4)                   # 3 blocks of 10 days
np.set_printoptions(precision=2, suppress=True)

# inject invalid readings to demonstrate cleaning
data[5, 2] = -1
data[12, 0] = -1
data[20, 3] = -1

print("Shape:", data.shape, "| Weekly view:", data.reshape(3, 10, 4).shape)

valid = np.ma.masked_less(data, 0)                # mask invalid values
print("\nColumn-wise (per store):")
print(" sum   :", valid.sum(axis=0))
print(" mean  :", valid.mean(axis=0))
print(" std   :", valid.std(axis=0))
print(" argmax (best day):", valid.argmax(axis=0))
print("Row-wise (first 5 days):")
print(" sum   :", valid.sum(axis=1)[:5])
print(" mean  :", valid.mean(axis=1)[:5])

print("\nSlices:")
print(" Days 1-5, all stores:\n", data[:5])
print(" Store 2 (all days), first 10:", data[:10, 1])
print(" Block 2, store 3:", weekly[1, :, 2])

p90 = np.percentile(valid.compressed(), 90)
outliers = data[data > p90]
print(f"\n90th percentile: {p90:.2f}")
print("Outliers above P90:", outliers)

medians = np.asarray(np.ma.median(valid, axis=0))
clean = np.where(data < 0, medians, data)         # broadcasting (4,) over (30,4)
print("\nColumn medians used for replacement:", medians)
print("Replaced values:", clean[5, 2], clean[12, 0], clean[20, 3])

share = clean / clean.sum(axis=1, keepdims=True) * 100
print("\nPercentage share (day 1):", share[0], "-> sums to", share[0].sum().round(2))
with_tax = clean * 1.18
print("With 18% tax (day 1):", with_tax[0])
norm = (clean - clean.mean(axis=0)) / clean.std(axis=0)
print("Normalized column means ~0:", norm.mean(axis=0).round(6))
