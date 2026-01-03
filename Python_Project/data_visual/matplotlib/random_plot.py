import matplotlib.pyplot as plt

from random_walk import Random_walk

# Make a random walk.
# Plot the points in the walk.
while True:
        rw = Random_walk(50_000)
        rw.fill_work()
        point_number = range(rw.num_points)
        plt.style.use('classic')
        fig, ax = plt.subplots()
        ax.scatter(rw.x_value, rw.y_value, c =  point_number, cmap= plt.cm. Blues, edgecolors= 'none',s = 1) # type: ignore

        # Emphasize the first and last points.
        ax.scatter(0,0, c= 'green', edgecolors='none', s = 100 )  # type: ignore
        ax.scatter(rw.x_value[-1], rw.y_value[-1], c = 'red', edgecolors= 'none', s = 100) # type: ignore
        
        ax.get_xaxis().set_visible(True)
        ax.get_yaxis().set_visible(True)
      
        plt.show()

        keep_runnung = input('want more random walk? (y/n)? ')
        if keep_runnung == 'n':
                break

