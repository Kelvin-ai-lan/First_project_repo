import matplotlib.pyplot as plt

from random_walk import Random_walk

# Make a random walk.

# Plot the points in the walk.
while True:
        rw = Random_walk(5000)
        rw.fill_work()
        point_number = range(rw.num_points)
        plt.style.use('classic')
        fig, ax = plt.subplots()
        ax.plot(rw.x_value, rw.y_value, linewidth = 1)
    

     
        ax.get_xaxis().set_visible(False)
        ax.get_yaxis().set_visible(False)
      
        plt.show()

        keep_runnung = input('want more random walk? (y/n)? ')
        if keep_runnung == 'n':
                break
        




