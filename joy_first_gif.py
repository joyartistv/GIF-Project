import imageio.v3 as iio

filenames = ['joy1.png','joy2.png','joy3.png','joy3.png','joy4.png','joy4.png','joy5.png','joy5.png']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('joy_first_gif.gif', images, duration = 500, loop = 1)