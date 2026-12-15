"""
RL Course - Day 1 project: meet the environment (CartPole)

Install once:
    pip install gymnasium numpy matplotlib

Run:
    python day01_cartpole.py

There are three tasks. Task A is complete. Tasks B and C have TODO lines
for you to fill in. Read Section 5 of the Day 1 lesson before you start.
"""

import gymnasium as gym
import numpy as np
import matplotlib.pyplot as plt


# ---------------------------------------------------------------
# A tool we use in every task: run many episodes with one policy
# ---------------------------------------------------------------
def run_episodes(policy, n_episodes=100, render=False):
    """Run n_episodes with the given policy.
    policy is a function: it takes the state (observation) and returns an action.
    Returns a list with the total reward of each episode."""
    env = gym.make("CartPole-v1", render_mode="human" if render else None)
    total_rewards = []
    for episode in range(n_episodes):
        state, info = env.reset(seed=episode)   # start a new episode
        episode_reward = 0.0
        done = False
        while not done:
            action = policy(state)                                   # agent chooses
            state, reward, terminated, truncated, info = env.step(action)  # environment answers
            episode_reward += reward
            done = terminated or truncated
        total_rewards.append(episode_reward)
    env.close()
    return total_rewards


# ---------------------------------------------------------------
# Task A: a random agent (complete, just run it)
# ---------------------------------------------------------------
action_space = gym.make("CartPole-v1").action_space

def random_policy(state):
    return action_space.sample()     # 0 = push left, 1 = push right, chosen at random


# ---------------------------------------------------------------
# Task B: a simple rule written by you
# Rule: push the cart in the direction the pole is leaning.
# ---------------------------------------------------------------
def angle_policy(state):
    x, x_dot, theta, theta_dot = state     # position, velocity, angle, angular velocity
    if theta>0:
    	return 1
    if theta<=0:
    	return 0
    # TODO: return 1 (push right) if the pole leans to the right (theta > 0),
    #       otherwise return 0 (push left).
   # return 0   # <- replace this line


# ---------------------------------------------------------------
# Task C: a better rule that also uses the angular velocity
# Rule: push right if  theta + k * theta_dot > 0, else push left.
# ---------------------------------------------------------------
k = 1000   # TODO: try several values of k and see which one works best

def angle_velocity_policy(state):
    x, x_dot, theta, theta_dot = state
    k=1000

    polic=theta+k*theta_dot
    if polic>0:
    	return 1
    if polic<=0:
    	return 0
    # TODO: write the rule above
    return 0   # <- replace this line


# ---------------------------------------------------------------
# Run all three and compare
# ---------------------------------------------------------------
if __name__ == "__main__":
    results = {
        "A: random": run_episodes(random_policy),
        "B: angle rule": run_episodes(angle_policy),
        "C: angle + velocity rule": run_episodes(angle_velocity_policy),
    }

    for name, rewards in results.items():
        print(f"{name:28s} average total reward = {np.mean(rewards):7.1f}")

    plt.figure(figsize=(8, 4))
    for name, rewards in results.items():
        plt.plot(rewards, label=name)
    plt.xlabel("Episode")
    plt.ylabel("Total reward in the episode")
    plt.title("CartPole: three hand-written policies")
    plt.legend()
    plt.tight_layout()
    plt.savefig("day01_results.png", dpi=120)
    plt.show()

    # To watch one episode in a window, uncomment the next line:
    # run_episodes(angle_velocity_policy, n_episodes=1, render=True)
