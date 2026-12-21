from src.qaoa import run_qaoa


if __name__ == "__main__":
    # Triangle graph: exact MaxCut value is 2.
    print(run_qaoa(num_nodes=3, edges=[(0, 1), (1, 2), (0, 2)]))
