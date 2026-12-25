
import numpy as np
from pathlib import Path


DATA_DIR = Path(__file__).parent.parent / "data" / "raw" / "SMD"


def load_data():
    train = np.loadtxt(DATA_DIR / "train" / "machine-1-1.txt", delimiter=",")
    test = np.loadtxt(DATA_DIR / "test" / "machine-1-1.txt", delimiter=",")
    test_label = np.loadtxt(DATA_DIR / "test_label" / "machine-1-1.txt", delimiter=",")

    return train, test, test_label
