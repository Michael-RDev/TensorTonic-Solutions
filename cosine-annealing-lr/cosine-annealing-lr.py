import math

def cosine_annealing_schedule(base_lr: float, min_lr: float, total_steps: int, current_step: int) -> float:
        cos_decay = 0.5 * (1 + math.cos(math.pi * current_step / total_steps)) * (base_lr - min_lr)
        return float(min_lr + cos_decay)