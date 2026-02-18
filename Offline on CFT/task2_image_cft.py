import numpy as np
import matplotlib.pyplot as plt
from imageio import imread

# =====================================================
# Continuous Image Class
# =====================================================
class ContinuousImage:
    """
    Represents an image as a continuous 2D signal.
    """

    def __init__(self, image_path):
        self.image = imread(image_path, mode='L')
        self.image = self.image / np.max(self.image)

        # Define continuous spatial axes
        self.x = np.linspace(-1, 1, self.image.shape[1])
        self.y = np.linspace(-1, 1, self.image.shape[0])

    def show(self, title="Image"):
        plt.imshow(self.image, cmap='gray')
        plt.title(title)
        plt.axis('off')
        plt.show()


# =====================================================
# 2D Continuous Fourier Transform Class
# =====================================================
class CFT2D:
    """
    Computes 2D Continuous Fourier Transform
    using separability and numerical integration.
    """

    def __init__(self, image_obj:ContinuousImage):
        self.I = image_obj.image
        self.x = image_obj.x
        self.y = image_obj.y

    
    def compute_cft(self):
        rows,cols = self.I.shape
        u = np.linspace(-1,1, cols)
        v = np.linspace(-1,1 , rows)
        
        real = np.zeros((rows,cols))
        imaginary = np.zeros((rows,cols))
        if len(self.x) > 1:
            dx = self.x[1] - self.x[0] 
        else:
            dx = 1
        dy = self.y[1] - self.y[0] if len(self.y) > 1 else 1

        # Fubinis Theorem:
        Ex = np.exp(-2j * np.pi * np.outer(u,self.x))
        Ey = np.exp(-2j * np.pi * np.outer(v,self.y))
        F = Ey @ self.I @  Ex.T
        F = F * dx * dy
        real = np.real(F)
        imaginary = np.imag(F)

        # count = 0
        # for i in range(rows):
        #     for j in range(cols):
        #         for y in range(rows):
        #             #cos and sin terms - (for exponent)
        #             # count += 1
        #             # print(f"current count: {count}",end='\r')
        #             cos= np.cos(2 * np.pi * ((u[j] * self.x) + (v[i] * self.y[y])))
        #             sin= np.sin(2 * np.pi * (u[j] * self.x + v[i] * self.y[y]))
        #             real_integrand = self.I[y, :] * cos
        #             imaginary_integrand = self.I[y, :] * sin
        #             real[i, j] += np.trapezoid(real_integrand, self.x) * dy
        #             imaginary[i, j] -= np.trapezoid(imaginary_integrand, self.x) * dy

        self.real = real
        self.imaginary = imaginary
        return real,imaginary
    
    def plot_magnitude(self):
        """
        Plot log-scaled magnitude spectrum.
        """
        real,imaginary = self.real,self.imaginary
        magnitude = np.sqrt(real**2 + imaginary**2)
        #adding 1 to avoid undefined nature of log for log(0)
        log_magnitude = np.log(1 + magnitude)

        plt.imshow(log_magnitude,cmap='inferno')
        plt.title("Log Scaled Magnitude Spectrum")
        plt.axis('off')
        plt.show()

# =====================================================
# Frequency Filtering
# =====================================================
class FrequencyFilter:
    def low_pass(self, real, imag, cutoff):
        rows, cols = real.shape
        cx, cy = rows//2, cols//2

        for i in range(rows):
            for j in range(cols):
                if np.sqrt((i-cx)**2 + (j-cy)**2) > cutoff:
                    real[i,j] = 0
                    imag[i,j] = 0
        return real, imag

# =====================================================
# Inverse 2D Continuous Fourier Transform
# =====================================================
class InverseCFT2D:
    """
    Reconstructs image from 2D frequency spectrum.
    """

    def __init__(self, real, imag, x, y):
        self.real=real 
        self.imag = imag
        self.x = x
        self.y = y

    def reconstruct(self):
        """
        Perform inverse 2D CFT using numerical integration.
        """
        rows, cols = self.real.shape
        u = np.linspace(-1,1,cols)
        v = np.linspace(-1,1,rows)
        I = np.zeros((rows,cols))
        if len(u) > 1:
            du = u[1] - u[0] 
        else:
            du = 1
        dv = v[1] - v[0] if len(v) > 1 else 1

        # Fubinis Theorem
        F = self.real + 1j * self.imag
        Ex = np.exp(2j * np.pi * np.outer(u, self.x))  
        Ey = np.exp(2j * np.pi * np.outer(v, self.y))  
        I = Ey.T @ F @ Ex
        I = np.real(I) * du * dv

        # count = 0
        # for yi in range(rows):
        #     for xi in range(cols):
        #         for vi in range(rows):
        #             # count += 1
        #             # print(f"Current count: {count}",end='\r')
        #             cos = np.cos(2 * np.pi * ((u * self.x[xi]) + (v[vi] * self.y[yi])))
        #             sin = np.sin(2 * np.pi * (u * self.x[xi] + v[vi] * self.y[yi]))
        #             integrand = (self.real[vi, :] * cos - self.imag[vi, :] * sin)
        #             I[yi, xi] += np.trapezoid(integrand, u) * dv


        return I


# =====================================================
# Main Execution (Task 2)
# =====================================================
img = ContinuousImage("Offline on CFT/rahat.jpg")
img.show("Original Image")

print("Calculating 2D Continuous FT.....")
cft2d = CFT2D(img)
real, imag = cft2d.compute_cft()
print("FT completed!!!")
cft2d.plot_magnitude()

filt = FrequencyFilter()
real_f, imag_f = filt.low_pass(real, imag, cutoff=40)

print("Calculating 2D Continuous IFT.....")
icft2d = InverseCFT2D(real_f, imag_f, img.x, img.y)
denoised = icft2d.reconstruct()
print("Reconstruction completed!!!!")

plt.imshow(denoised, cmap='gray')
plt.title("Reconstructed (Denoised) Image")
plt.axis('off')
plt.show()
