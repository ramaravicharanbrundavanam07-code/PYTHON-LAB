import matplotlib.pyplot as plt
import numpy as np
city = ['A', 'B', 'C', 'D']
population = [15, 25, 12, 8]
c_list = ['r', 'b', 'g', 'y']
plt.bar(city, population, color=c_list, width=0.4)
plt.xlabel('cities')
plt.ylabel('population in lakhs')
plt.show()
