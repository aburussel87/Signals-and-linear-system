import numpy as np

class DiscreteSignal:
    """
    Represents a discrete-time signal.
    """
    def __init__(self, data):
        # Ensure data is a numpy array, potentially complex
        self.data = np.array(data, dtype=np.complex128)

    def __len__(self):
        return len(self.data)
        
    def pad(self, new_length):
        """
        Zero-pad or truncate signal to new_length.
        Returns a new DiscreteSignal object.
        """
        # TODO: Implement padding logic
        # Placeholder return to prevent crash

        if new_length >= len(self.data): 
            padded_data = np.zeros(new_length,dtype=np.complex128)
            padded_data[:len(self.data)] = self.data   
            return DiscreteSignal(padded_data)
        
        # if new length is smaller
        return DiscreteSignal(self.data[:new_length])

    def interpolate(self, new_length):
        """
        Resample signal to new_length using linear interpolation.
        Required for Task 4 (Drawing App).
        """
        c_len = len(self.data)
        n_len = new_length

        c_indices = np.linspace(0,1,c_len)
        n_indices = np.linspace(0,1,n_len)

        r_values = np.interp(n_indices,c_indices,self.data.real)
        i_values = np.interp(n_indices,c_indices,self.data.imag)
        
        n_data = r_values + 1j * i_values

        return DiscreteSignal(n_data)


class DFTAnalyzer:
    """
    Performs Discrete Fourier Transform using O(N^2) method.
    """
    def compute_dft(self, signal: DiscreteSignal):
        """
        Compute DFT using naive summation.
        Returns: numpy array of complex frequency coefficients.
        """
        N = len(signal)
        # TODO: Implement Naive DFT equation
        # Placeholder: Return zeros so UI doesn't crash

        x = signal.data
        X = np.zeros(N,dtype=np.complex128) #frequency coefficients array

        for k in range (N):
            for n in range (N):
                co_eff = np.exp(-2j* np.pi * k * n/N)
                X[k] += x[n] * co_eff
        return X

    def compute_idft(self, spectrum):
        """
        Compute Inverse DFT using naive summation.
        Returns: numpy array (time-domain samples).
        """
        x = np.zeros(len(spectrum),dtype=np.complex128)
        N = len(spectrum)
        for n in range(N):
            for k in range(N):
                co_eff = np.exp(2j* np.pi * k * n / N)
                x[n] += spectrum[k] * co_eff
            #this could have been done inside the loop
            x[n] = x[n] / N
        return x



class FFTAnalyzer(DFTAnalyzer):
    def _recursive_fft_(self, x):
        N = len(x)

        if N == 1:
            return x.copy()
        
        even = self._recursive_fft_(x[0::2])  
        odd  = self._recursive_fft_(x[1::2])  

        k = np.arange(N // 2)
        twiddle = np.exp(-2j * np.pi * k / N)

    
        X = np.empty(N, dtype=np.complex128)
        X[:N // 2] = even + twiddle * odd
        X[N // 2:] = even - twiddle * odd

        return X

    def _recursive_ifft_(self, X):
        N = len(X)
        x = np.conj(self._recursive_fft_(np.conj(X))) / N
        return x

    def compute_dft(self, signal: DiscreteSignal):
        x = signal.data
        N = len(x)
        return self._recursive_fft_(x)

    def compute_idft(self, spectrum):
        N = len(spectrum)
        return self._recursive_ifft_(spectrum)
