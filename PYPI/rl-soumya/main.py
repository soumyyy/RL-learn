"""Executable helpers for the rl-soumya package."""

from __future__ import annotations

import itertools

from rl_soumya.main import train_epsilon_greedy


def demo_bandit_run(steps: int = 200, epsilon: float = 0.1) -> list[float]:
    """Run a demo with three stationary arms and return cumulative rewards."""

    def reward_stream(mean: float) -> itertools.cycle:
        # Simple reward generator that cycles around the mean value.
        noise = [mean - 0.1, mean, mean + 0.1]
        return itertools.cycle(noise)

    arms = [reward_stream(0.2), reward_stream(0.5), reward_stream(0.8)]
    return train_epsilon_greedy(arms, epsilon=epsilon, steps=steps, seed=42)


def total_reward_after_steps(steps: int = 200, epsilon: float = 0.1) -> float:
    """Return the final cumulative reward after the demo run."""
    return demo_bandit_run(steps=steps, epsilon=epsilon)[-1]


if __name__ == "__main__":
    reward = total_reward_after_steps()
    print(f"Total reward after demo run: {reward:.2f}")
