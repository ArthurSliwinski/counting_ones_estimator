import math
import random
from typing import Iterable, Tuple

DOLLAR = '$'
def compute_sample_size(n, t, epsilon):

    s = (9.0 * math.log(n)) / (t * (epsilon ** 2))
    return max(0.0, min(float(n), s))

def mapper(rec: Tuple[int, int], sample_prob: float, seed: int = 2026) -> Tuple[Tuple[str, int], bool]:
    idx, bit = rec
    rng = random.Random(f"{seed}:{idx}")
    sampled = rng.random() < sample_prob
    return ((DOLLAR, int(bit) if sampled else 0), sampled)


def reducer(pair: Tuple[str, Iterable[int]]) -> Tuple[str, int]:
    key, values = pair
    return (key, sum(values))


def estimate_ones(rdd, n: int, t: float, epsilon: float, seed: int =2026):
    if n <= 0:
        return {
            "estimate": 0.0,
            "sample_size": 0,
            "sample_prob": 0.0,
            "sampled_ones": 0,
            "sampled_count": 0,
        }

    s = compute_sample_size(n, t, epsilon)
    sample_prob = float(s/float(n))

    round_1 = (rdd.map(lambda p: mapper(p, sample_prob=sample_prob, seed=seed))
                .filter(lambda rec: rec[1])
                .map(lambda rec: rec[0])
                .groupByKey()
                .map(reducer)
    )

    [(DOLLAR, sampled_ones)] = round_1.collect()
    estimate = sampled_ones * (n/s)

    return {
        "estimate": estimate,
        "n": n,
        "t": t,
        "epsilon": epsilon,
        "sample_size": s,
        "sample_prob": sample_prob,
        "sampled_ones": sampled_ones,
    }


def estimate_ones_custom_sample_size(rdd, n: int, t: float, epsilon: float, s: float, seed: int =2026):
    if n <= 0:
        return {
            "estimate": 0.0,
            "sample_size": 0,
            "sample_prob": 0.0,
            "sampled_ones": 0,
            "sampled_count": 0,
        }

    sample_prob = float(s/float(n))

    round_1 = (rdd.map(lambda p: mapper(p, sample_prob=sample_prob, seed=seed))
                .filter(lambda rec: rec[1])
                .map(lambda rec: rec[0])
                .groupByKey()
                .map(reducer)
    )

    [(DOLLAR, sampled_ones)] = round_1.collect()
    estimate = sampled_ones * (n/s)

    return {
        "estimate": estimate,
        "n": n,
        "t": t,
        "epsilon": epsilon,
        "sample_size": s,
        "sample_prob": sample_prob,
        "sampled_ones": sampled_ones,
    }



