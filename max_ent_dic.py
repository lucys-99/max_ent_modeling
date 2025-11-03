import numpy as np

# --- Problem Constants ---
OUTCOMES = np.arange(1, 7) # The faces of the die: {1, 2, 3, 4, 5, 6}
TARGET_MEAN = 4.7          # The constraint: E[X] = 4.7

def calculate_stable_sums(lambda_val: float) -> tuple[float, float, float]:
    """
    Calculates the key summations using the Log-Sum-Exp trick for numerical stability.

    Args:
        lambda_val: The current value of the Lagrange multiplier (lambda_1).

    Returns:
        A tuple containing (Sum(e^v_j), Sum(j*e^v_j), Sum(j^2*e^v_j)),
        where v_j = -lambda*j, and all sums are scaled by a factor e^(-max(v)).
    """
    # v is the vector of exponents
    v = -lambda_val * OUTCOMES
    
    # Find the maximum value for re-centering
    max_v = np.max(v)
    
    # Calculate scaled exponentials: e^(v - max(v))
    # This is numerically stable. The largest value is e^0 = 1.
    exps = np.exp(v - max_v)

    # 1. Scaled Partition Function (Term B)
    sum_b = np.sum(exps)
    
    # 2. Scaled Sum(j*e^v_j) (Term A)
    sum_a = np.sum(OUTCOMES * exps)
    
    # 3. Scaled Sum(j^2*e^v_j) (Term C)
    sum_c = np.sum((OUTCOMES ** 2) * exps)
    
    return sum_b, sum_a, sum_c

def maxent_function(sum_b: float, sum_a: float) -> float:
    """
    The MaxEnt objective function g(lambda) = E[X](lambda) - TARGET_MEAN.
    E[X](lambda) = A(lambda) / B(lambda) = sum_a / sum_b (the scaling factors cancel).
    This function is numerically stable and well-behaved.
    """
    # Prevent division by zero, though sum_b should always be > 0
    if abs(sum_b) < 1e-10:
        return 0.0
    
    expected_value = sum_a / sum_b
    return expected_value - TARGET_MEAN

def maxent_derivative(sum_b: float, sum_a: float, sum_c: float) -> float:
    """
    The derivative of the objective function g'(lambda) = E[X]'(lambda).
    g'(lambda) = (A'*B - A*B') / B^2
    g'(lambda) = ((-C)*B - A*(-A)) / B^2
    g'(lambda) = (A^2 - B*C) / B^2
    
    This derivative is guaranteed to be negative and non-zero (by Cauchy-Schwarz).
    The scaling factors cancel out.
    """
    # Prevent division by zero
    if abs(sum_b) < 1e-10:
        return -1.0 # Return a non-zero derivative
        
    numerator = (sum_a * sum_a) - (sum_b * sum_c)
    denominator = sum_b * sum_b
    
    return numerator / denominator

def solve_lambda_newton(
    initial_guess: float = -0.1,
    tolerance: float = 1e-10,
    max_iterations: int = 100
) -> float:
    """
    Uses the Newton-Raphson method to find the lambda that satisfies the E[X] = TARGET_MEAN constraint.
    """
    lambda_old = initial_guess
    print(f"--- Starting Newton-Raphson Solver (Target Mean: {TARGET_MEAN}) ---")

    for i in range(1, max_iterations + 1):
        # 1. Calculate the necessary STABLE sums
        sum_b, sum_a, sum_c = calculate_stable_sums(lambda_old)
        
        # 2. Calculate the function value and its derivative
        f_lambda = maxent_function(sum_b, sum_a)
        f_prime_lambda = maxent_derivative(sum_b, sum_a, sum_c)

        # 3. Check for convergence (f(lambda) should be close to zero)
        if abs(f_lambda) < tolerance:
            print(f"Converged successfully in {i} iterations.")
            return lambda_old

        # Handle near-zero derivative (should not happen with this new function)
        if abs(f_prime_lambda) < 1e-15:
            print(f"Error: Derivative near zero (f'={f_prime_lambda:.2e}). Aborting.")
            return lambda_old

        # 4. Newton-Raphson Update Rule
        lambda_new = lambda_old - (f_lambda / f_prime_lambda)
        
        # print(f"Iteration {i}: lambda={lambda_new:.8f}, f(lambda)={f_lambda:.8e}")
        lambda_old = lambda_new

    print(f"Warning: Did not converge within {max_iterations} iterations.")
    return lambda_old

def calculate_probabilities(lambda_val: float) -> tuple[float, np.ndarray]:
    """
    Calculates the final probabilities and the log partition function
    using the converged lambda and the stable LSE trick.
    """
    v = -lambda_val * OUTCOMES
    max_v = np.max(v)
    
    # Stable exponentials
    exps = np.exp(v - max_v)
    
    # Stable sum
    sum_exps = np.sum(exps)
    
    # Probabilities are just the stable exps divided by their sum
    probabilities = exps / sum_exps
    
    # We can find the true log(Z) if needed for verification
    # Z = Sum(e^v) = Sum(e^(v-max_v) * e^(max_v)) = e^(max_v) * Sum(e^(v-max_v))
    # log(Z) = max_v + log(Sum(e^(v-max_v)))
    log_Z = max_v + np.log(sum_exps)
    
    return log_Z, probabilities

def verify_mean(probabilities: np.ndarray) -> float:
    """
    Verifies that the calculated probabilities yield the target mean.
    """
    return np.sum(OUTCOMES * probabilities)

if __name__ == "__main__":
    # The expected lambda is negative since 4.7 > 3.5 (favoring higher numbers)
    final_lambda = solve_lambda_newton(initial_guess=-0.1) 
    
    # Check if solver produced a valid number
    if np.isfinite(final_lambda):
        log_Z, P = calculate_probabilities(final_lambda)
        calculated_mean = verify_mean(P)

        print("\n--- Final MaxEnt Distribution ---")
        print(f"Final Lambda (λ₁): {final_lambda:.8f}")
        print(f"Log Partition (log Z): {log_Z:.8f}")
        print("-" * 33)
        print(f"{'Outcome':<8} | {'Probability':<12}")
        print("-" * 33)
        
        for i, prob in enumerate(P):
            print(f"{OUTCOMES[i]:<8} | {prob:.8f}")

        print("-" * 33)
        print(f"Probability Sum: {np.sum(P):.8f}")
        print(f"Calculated Mean: {calculated_mean:.8f} (Target: {TARGET_MEAN})")
        print("-" * 33)
    else:
        print("Solver failed to find a finite lambda.")

