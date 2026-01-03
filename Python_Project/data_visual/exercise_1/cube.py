import matplotlib.pyplot as plt

plt.style.use('bmh')
fig, ax = plt.subplots()
x_value = range(1,5001)
y_value = [x**3 for x in x_value]
ax.scatter(x_value, y_value, c= y_value, cmap= plt.cm.Greens, s= 100) # type:ignore


ax.set_title('Cube Numbers', fontsize = 20)
ax.set_ylabel('Cube values', fontsize = 20)
ax.set_xlabel('values', fontsize = 20)
ax.axis = ([0, 7100, 0, 200000000000])  # type:ignore

ax.tick_params(axis='both', which = 'major', labelsize = 10)

plt.show()