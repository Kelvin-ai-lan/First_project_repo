import matplotlib.pyplot as plt

plt.style.use('bmh')
fig, ax = plt.subplots()
x_value = range(1,1001)
y_value = [x**2 for x in x_value]

# ax.scatter(x_value, y_value, c = (0, 1, 1), s = 10)
ax.scatter(x_value,y_value, c = y_value, cmap= plt.cm.Reds, s =10)# type:ignore


# Set chart title and label axes.
ax.set_title('Square numbers', fontsize = 20)
ax.set_ylabel('Square values', fontsize = 20)
ax.set_xlabel('Values', fontsize = 20)
ax.axis([0, 1100, 0, 1100000])# type:ignore


# Set size of tick labels.
ax.tick_params(axis = 'both', which = 'major', labelsize = 10)



plt.show()
# plt.savefig('my_work.png')
