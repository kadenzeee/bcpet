# macro to generate a dataset of simulated acqusitions with randomised tumour parameters.
# single threaded for now.
# tumour rotation not implemented in main simulation code for the moment.

import subprocess, os, glob
import numpy as np

subprocess.run(["cd" ])

def get_git_root():
    
    # Run git rev-parse to get the repository root
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()  # Returns the root directory path


def random_tumour():
    '''
    Generates random 3-tuples that define the position and size of an ellipsoidal tumour within the breast phantom of the bcpet simulation.
    '''
    ts = np.random.uniform(size=(3,), low = 1.0, high = 15.0)
    
    print(ts)
    
    # currently hardcoded to be within the bounds of the breast phantom
    tx = np.random.uniform(low = ts[0] - 60, high = 60 - ts[0]) 
    ty = np.random.uniform(low = ts[1] - 50, high = 50 - ts[1])
    tz = np.random.uniform(low = ts[2] - 40, high = 40 - ts[2])
    
    tr = (tx, ty, tz)
    return ts, tr

def generate_dataset(name:str, 
    num_acquisitions:int = 10,
    mean_num_samples:int = 5e5,
    std_num_samples:int = 1e4,
    ):
    
    subprocess.run(["cd", get_git_root()])
    
    repo_dir = os.getcwd()
    
    print(repo_dir)
    dataset_dir = os.path.join(repo_dir, "data", name)
    subprocess.run(["mkdir", "-p", dataset_dir])
    
    simulation_dir = os.path.join(repo_dir, "build")
    
    ts, tr = random_tumour()
    
    for i in range(num_acquisitions):
        subprocess.run(["mkdir", "-p", os.path.join(dataset_dir, f"acquisition_{i}")])
        
        num_samples = int(np.random.normal(loc=mean_num_samples, scale=std_num_samples))
        
        simulation_str = "bcpet -n {} -tr {},{},{} -ts {},{},{} --output {} --detector-radius 1000".format(
            num_samples,
            tr[0], tr[1], tr[2],
            ts[0], ts[1], ts[2],
            os.path.join(dataset_dir, f"acquisition_{i}", "output.root")
        )
        
        
        # run the bcpet simulation with the randomised parameters
        subprocess.run([os.path.join(simulation_dir, simulation_str)], shell=True)
        
        truth = {"tumour_size": ts, "tumour_position": tr}
        
        # save the truth data to a npy file
        np.save(os.path.join(dataset_dir, f"acquisition_{i}", "truth.npy"), truth)
    
    return 0


if __name__ == "__main__":
    generate_dataset("test_dataset", num_acquisitions=10, mean_num_samples=5e5, std_num_samples=1e4)



