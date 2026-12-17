import random

class Dataset:
    """
        Dataset class with attributes
            bin:    a list of n integers in {0,1}
            n:      the total number of integers in bin
            k:      the number of 1s in bin
            label:  the type of Dataset (e.g. just random, uniform, or some respect to t)
    """
    def __init__(self, bin, n, k, label):
        self.bin = bin
        self.n = n 
        self.k = k 
        self.labels = label 


def generate_synthetic_data(n, k, label='syntehtic_random', seed=2026):
        k = max(0, min(n,k))
        bin = [1] * k + [0] * (n-k)
        rnd = random.Random(seed)
        rnd.shuffle(bin)
        return Dataset(bin=bin, n=n,k= k, label=label)

def generate_scenario_data(n, t, setting):
    if setting == "uniform":
     k = int(0.5*n)
    elif setting == "approx_t":
     k = int(0.95 * n)
    elif setting == "conservative":
     k = int(0.1*n)
    elif setting == "below_t":
     k = int(0.5*t*n)
    elif setting == "t":
     k= int(t*n)
    elif setting == "above_t":
     k= int(2.0*t*n)
     
    return generate_synthetic_data(n,k, label=setting)