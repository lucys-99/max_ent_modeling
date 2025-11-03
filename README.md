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



### Results
```
--- Starting Newton-Raphson Solver (Target Mean: 4.7) ---
Converged successfully in 5 iterations.

--- Final MaxEnt Distribution ---
Final Lambda (λ₁): -0.46328226
Log Partition (log Z): 3.70775981
---------------------------------
Outcome  | Probability 
---------------------------------
1        | 0.03898893
2        | 0.06196440
3        | 0.09847889
4        | 0.15651072
5        | 0.24873965
6        | 0.39531741
---------------------------------
Probability Sum: 1.00000000
Calculated Mean: 4.70000000 (Target: 4.7)
---------------------------------
```


## Detailed explanation: 
