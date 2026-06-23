import importlib

mod = importlib.import_module("2205157_first")


def read_signal_file(filename):
    #relative path wasnt working
    with open("/Users/aburussel/My PC/Repository/signals-and-linear-system/Offline_Convolution/input_signal.txt", "r") as f:
        t0, t1 = map(int, f.readline().split())
        values = list(map(float, f.readline().split()))

        INF = max(abs(t0), abs(t1))
        signal = mod.Signal(INF)

        t = t0
        for v in values:
            signal.set_value_at_time(t, v)
            t += 1
    return signal

def moving_average_filter_5():
        h = mod.Signal(2)  
        for t in range(-2, 3):
            h.set_value_at_time(t, 1/5)
        return h

def main():
    noisy = read_signal_file("input_signal.txt")
    noisy.plot("Noisy Input Signal")
    # shifted = noisy.shift(4)
    # shifted.plot("Shifted Signal")
    
    h = moving_average_filter_5()
    system = mod.LTISystem(h)


    smoothed_sig = system.output(noisy)
    smoothed_sig.plot("Smoothed Output Signal")

if __name__ == "__main__":
    main()

