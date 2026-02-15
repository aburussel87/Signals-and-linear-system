import numpy as np
import matplotlib.pyplot as plt
from imageio import imread


# =====================================================
# Continuous Image Class
# =====================================================
class ContinuousImage:
    def __init__(self, image_path):
        self.image = imread(image_path, mode='L')
        self.image = self.image / np.max(self.image)

        self.rows, self.cols = self.image.shape

        self.x = np.linspace(-1, 1, self.cols)
        self.y = np.linspace(-1, 1, self.rows)

    def show(self, title="Image"):
        plt.imshow(self.image, cmap='gray')
        plt.title(title)
        plt.axis('off')
        plt.show()


# =====================================================
# 2D Continuous Fourier Transform (FASTER VERSION)
# Using Fubini + Matrix Multiplication
# =====================================================
class CFT2D:
    def __init__(self, image_obj: ContinuousImage):
        self.I = image_obj.image
        self.x = image_obj.x
        self.y = image_obj.y
        self.rows, self.cols = self.I.shape

    def compute_cft(self):

        # Frequency grids
        u = np.linspace(-1, 1, self.cols)
        v = np.linspace(-1, 1, self.rows)

        dx = self.x[1] - self.x[0]
        dy = self.y[1] - self.y[0]

        # Precompute exponent matrices
        Ex = np.exp(-2j * np.pi * np.outer(u, self.x))   
        Ey = np.exp(-2j * np.pi * np.outer(v, self.y))   

        # Apply Fubini: Ey * I * Ex^T
        F = Ey @ self.I @ Ex.T

        # Scale for numerical integration
        F = F * dx * dy

        self.real = np.real(F)
        self.imag = np.imag(F)

        return self.real, self.imag


    def plot_magnitude(self):
        magnitude = np.sqrt(self.real**2 + self.imag**2)
        log_magnitude = np.log(1 + magnitude)

        plt.imshow(log_magnitude, cmap='inferno')
        plt.title("Log Magnitude Spectrum")
        plt.axis('off')
        plt.show()


# =====================================================
# Frequency Filtering
# =====================================================
class FrequencyFilter:
    def low_pass(self, real, imag, cutoff):
        rows, cols = real.shape
        cx, cy = rows // 2, cols // 2

        for i in range(rows):
            for j in range(cols):
                if np.sqrt((i - cx)**2 + (j - cy)**2) > cutoff:
                    real[i, j] = 0
                    imag[i, j] = 0

        return real, imag


# =====================================================
# Inverse Continuous Fourier Transform (FASTER)
# =====================================================
class InverseCFT2D:
    def __init__(self, real, imag, x, y):
        self.F = real + 1j * imag
        self.x = x
        self.y = y
        self.rows, self.cols = real.shape

    def reconstruct(self):

        u = np.linspace(-1, 1, self.cols)
        v = np.linspace(-1, 1, self.rows)

        du = u[1] - u[0]
        dv = v[1] - v[0]

        Ex = np.exp(2j * np.pi * np.outer(self.x, u))    # (cols × cols)
        Ey = np.exp(2j * np.pi * np.outer(self.y, v))    # (rows × rows)

        # Apply inverse separable form
        I_rec = Ey @ self.F @ Ex.T

        I_rec = I_rec * du * dv

        return np.real(I_rec)


# =====================================================
# Main Execution
# =====================================================
img = ContinuousImage("Offline on CFT/noisy_image.png")
img.show("Original Image")

cft2d = CFT2D(img)
real, imag = cft2d.compute_cft()
cft2d.plot_magnitude()

filt = FrequencyFilter()
real_f, imag_f = filt.low_pass(real, imag, cutoff=40)

icft2d = InverseCFT2D(real_f, imag_f, img.x, img.y)
denoised = icft2d.reconstruct()

plt.imshow(denoised, cmap='gray')
plt.title("Reconstructed (Denoised) Image")
plt.axis('off')
plt.show()
