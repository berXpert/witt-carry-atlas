"""Hold initial attention blocks, other weights and examples fixed across rotations."""
import torch

from examples.train import data,train


if __name__ == "__main__":
    torch.set_num_threads(1)
    print("width 64, groups 4, identical blocks per seed, CPU",torch.__version__)
    for seed in (35,58,81):
        train_x,x = data(seed,300)
        for mode in ("identity","frozen","learned"):
            print("seed",seed,mode)
            train(train_x,x,seed,4,basis=mode)
