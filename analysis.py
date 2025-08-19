import matplotlib.pyplot as plt

# Email for verification
print("Email: 23f3004293@ds.study.iitm.ac.in")

# Quarterly data
quarters = ["Q1", "Q2", "Q3", "Q4"]
efficiency = [73.35, 73.28, 77.47, 82.07]
average = sum(efficiency)/len(efficiency)
industry_target = 90

print(f"Average Efficiency: {average:.2f}")

# Plot
plt.plot(quarters, efficiency, marker="o", label="Efficiency Rate")
plt.axhline(industry_target, color="r", linestyle="--", label="Industry Target (90)")
plt.title("Equipment Efficiency Rate - 2024")
plt.xlabel("Quarter")
plt.ylabel("Efficiency Rate")
plt.legend()
plt.savefig("efficiency_trend.png")
plt.close()
