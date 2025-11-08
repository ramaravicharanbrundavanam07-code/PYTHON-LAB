import matplotlib.pyplot as plt

# Sample data
x = [1, 2, 3, 4, 5]
y = [5, 4, 3, 2, 1]

# Create scatter plot
plt.scatter(x, y, color='blue', marker='o')

# Add labels and title
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.title('Simple Scatter Plot Example')

# Show plot
plt.show()
# Create line plot
plt.plot(x, y, color='red', marker='x')
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.title('Simple Line Plot Example')
plt.show()