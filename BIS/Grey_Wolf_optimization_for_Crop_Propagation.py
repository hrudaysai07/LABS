import numpy as np


def crop_yield_fitness(position):
    rainfall, temp, moisture, fertilizer = position
    penalty = (
        0.0005 * (rainfall - 600.0) ** 2 +
        0.05   * (temp - 28.0) ** 2 +
        0.02   * (moisture - 60.0) ** 2 +
        0.001  * (fertilizer - 120.0) ** 2
    )
    yield_score = 100.0 - penalty
    return yield_score

def grey_wolf_optimizer(obj_func, lb, ub, dim, num_wolves=30, max_iter=100, seed=42):
    np.random.seed(seed) 
    
    alpha_pos = np.zeros(dim)
    alpha_score = -np.inf  
    
    beta_pos = np.zeros(dim)
    beta_score = -np.inf
    
    delta_pos = np.zeros(dim)
    delta_score = -np.inf
    
    positions = np.random.uniform(0, 1, (num_wolves, dim)) * (ub - lb) + lb
    
    for iteration in range(max_iter):
        for i in range(num_wolves):
            positions[i] = np.clip(positions[i], lb, ub)
            
            fitness = obj_func(positions[i])
            
            if fitness > alpha_score:
                delta_score = beta_score
                delta_pos = beta_pos.copy()
                beta_score = alpha_score
                beta_pos = alpha_pos.copy()
                alpha_score = fitness
                alpha_pos = positions[i].copy()
                
            elif fitness > beta_score:
                delta_score = beta_score
                delta_pos = beta_pos.copy()
                beta_score = fitness
                beta_pos = positions[i].copy()
                
            elif fitness > delta_score:
                delta_score = fitness
                delta_pos = positions[i].copy()
        
        a = 2 - iteration * (2.0 / max_iter)
        
        for i in range(num_wolves):
            for j in range(dim):
                r1, r2 = np.random.rand(), np.random.rand()
                A1 = 2 * a * r1 - a
                C1 = 2 * r2
                D_alpha = abs(C1 * alpha_pos[j] - positions[i, j])
                X1 = alpha_pos[j] - A1 * D_alpha
                
                r1, r2 = np.random.rand(), np.random.rand()
                A2 = 2 * a * r1 - a
                C2 = 2 * r2
                D_beta = abs(C2 * beta_pos[j] - positions[i, j])
                X2 = beta_pos[j] - A2 * D_beta
                
                r1, r2 = np.random.rand(), np.random.rand()
                A3 = 2 * a * r1 - a
                C3 = 2 * r2
                D_delta = abs(C3 * delta_pos[j] - positions[i, j])
                X3 = delta_pos[j] - A3 * D_delta
                
                positions[i, j] = (X1 + X2 + X3) / 3.0
                
    return alpha_pos, alpha_score

if __name__ == "__main__":
    lower_bounds = np.array([200.0, 10.0, 20.0, 50.0])
    upper_bounds = np.array([1200.0, 45.0, 90.0, 250.0])
    dimensions = 4

    best_conditions, best_yield = grey_wolf_optimizer(
        obj_func=crop_yield_fitness,
        lb=lower_bounds,
        ub=upper_bounds,
        dim=dimensions,
        num_wolves=25,
        max_iter=35,
        seed=12
    )
    print("Optimal Crop Conditions")
    print(f"Rainfall: {best_conditions[0]:.2f} mm")
    print(f"Temperature: {best_conditions[1]:.2f} °C")
    print(f"Soil Moisture: {best_conditions[2]:.2f}%")
    print(f"Fertilizer: {best_conditions[3]:.2f} kg/hectare")
    print(f"Crop Yield Score: {best_yield:.2f}")
