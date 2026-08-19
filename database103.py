# data visualization
# this is the process of representing data in a graphical 
# or visual format to help understand patterns, trends, and insights from the data. 
# It involves using various charts, graphs, and plots to communicate information effectively.

import matplotlib.pyplot as plt


# Month=("january","february","march","april","may")

# sales=[10000,20000,30000,40000,50000]

# plt.title("Month Sales")
# plt.xlabel("Month")
# plt.ylabel("Sales")
# plt.plot(Month, sales)


# plt.show()

months = ("January", "February", "March", "April", "May")
sales = [10000, 20000, 30000, 40000, 50000]

plt.title("Month Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.plot(months, sales)
plt.show()