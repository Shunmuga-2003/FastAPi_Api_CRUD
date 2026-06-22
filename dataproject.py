import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Create data
df = pd.DataFrame({
    "x": np.random.randn(100),
    "y": np.random.randn(100),
    "cat": np.random.choice(["A", "B"], 100)
})

# Plot
sns.scatterplot(data=df, x="x", y="y", hue="cat")
plt.title("Scatter Plot"); plt.show()