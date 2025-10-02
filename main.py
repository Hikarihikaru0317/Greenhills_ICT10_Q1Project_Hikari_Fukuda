import matplotlib.pyplot as plt
import numpy as np

# Sample data
categories = ['Category A', 'Category B', 'Category C', 'Category D']
values = [25, 40, 15, 30]

# Create the bar chart
plt.bar(categories, values)

# Add labels and title (optional but recommended)
plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('My First Bar Chart')

# Display the chart
plt.show()