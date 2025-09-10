import matplotlib.pyplot as plt

fig, ax = plt.subplots()

fruits = ['rats', 'bats', 'Avg food']
counts = [0.44, 32.08, 2.45]
bar_labels = ['Average rat arrivals', 'Average bat landings', 'Average food']
bar_colors = ['tab:red', 'tab:blue', 'tab:green']

ax.bar(fruits, counts, label=bar_labels, color=bar_colors)

ax.set_ylabel('Average appereance')
ax.set_title('Total observation periods (30 minutes each): 2123')
ax.legend(title='Average Number per period')

plt.show()