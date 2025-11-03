## This repository is part of a lecture to demonstrate and example for Maximum Entropy Modeling

### The problem: 
How should we assume the probability distribution of a die when multiple tosses yields an average of 4.7? 


### MaxEnt Approach:
- Normalization Constraint: The probabilities must sum to 1.
- Observed Average (Expected Value) Constraint: The average of many tosses is 4.7. This means the expected value of a single roll is 4.7.
- Max Entropy Principle: 
  - We want a probability distribution that maximizes entropy with the given constraints.
  - This distribution makes the least assumptions about the underlying process.
  - We use Lagrange multipliers to solve this constrained optimization problem.


## Detailed explanation: 
