import matplotlib.pyplot as plt

ages = [22, 25, 22, 30, 41, 35, 29, 23, 22, 40, 39, 28, 26, 30, 31, 34, 27, 24, 43, 36, 37, 22, 21, 26, 29]
genders = ['Male', 'Female', 'Non-binary', 'Prefer not to say']
counts = [120, 140, 20, 10]

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].hist(ages, bins=6, color='#4c72b0', edgecolor='black')
axes[0].set_title('Age Distribution')
axes[0].set_xlabel('Age')
axes[0].set_ylabel('Frequency')

axes[1].bar(genders, counts, color=['#4c72b0', '#dd8452', '#55a868', '#c44e52'])
axes[1].set_title('Gender Distribution')
axes[1].set_xlabel('Gender')
axes[1].set_ylabel('Count')

plt.tight_layout()
plt.show()
