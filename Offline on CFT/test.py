from imageio import imread

img = imread("Offline on CFT/noisy_image.png")
print(type(img))         # <class 'numpy.ndarray'>
print(img.shape)         # e.g., (512, 512)
print(img)
