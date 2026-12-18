

1- Bandit Problem
  - The agent's memory is the average reward from one arm
  - Learning rule: new estimate= old estimate + step size x (target - old estimate)
  - e-greedy algorithm
      * With probability e choose a new arm
      * With probability 1-e choose the arm with the largest average reward
  - In this problem, with the action, we just get a reward, and we don't go to a new state
2-Grid world
  - any MDP has states , actions , transitions and rewards and a discount factor
  - Markov process means the current state contains everything needed to predict the future
