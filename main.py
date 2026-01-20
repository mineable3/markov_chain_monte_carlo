import random

def is_sample_accepted(distribution, new_sample: float, original_sample: float) -> bool:
    """
    Args:
        distribution (function): The function describing the probability distribution
        new_sample (float): The sample to consider
        original_sample (float): The past sample
    """
    # Accepting more likely samples
    if distribution(new_sample) > distribution(original_sample):
        return True
    # Accepting less likely samples based on how much more less likely they are
    elif distribution(new_sample) / distribution(original_sample) > random.random():
        return True
    # Rejecting the sample
    else:
        return False

def mcmc_sample(distribution, kernel, quantity_of_samples) -> list:
    """
    Args:
        distribution (function): The function describing the probability distribution
        kernel (function): A known probability distribution to sample from
        quantity_of_samples (int): The number of samples to return

    Returns:
        A list of data points sampled randomly from the given distribution
    """
    starting_sample = random.random()

    # Burn in period
    # 10% of the quantity of samples or 10 samples, whichever is greater
    current_sample = starting_sample

    for i in range(max(quantity_of_samples * 0.1, 10)):
        new_sample = kernel(random.random())

        if is_sample_accepted(distribution, new_sample, current_sample):
            current_sample = new_sample
        


