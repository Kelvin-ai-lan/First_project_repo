import matplotlib.pyplot as plt

tens = [1, 4, 9, 16, 25]
input_values = [1,2,3,4,5]
plt.style.use('bmh')
fig, ax = plt.subplots()

ax.plot(input_values, tens, linewidth = 4)

ax.set_title('Square Numbers', fontsize = 20)
ax.set_xlabel('Values', fontsize = 20)
ax.set_ylabel('Square values', fontsize = 20)
ax.tick_params(axis= 'both', labelsize = 20)

plt.show()
