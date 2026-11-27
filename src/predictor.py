"""Week 4 Module: Constant Velocity & PyTorch LSTM Motion Forecasters."""
import numpy as np
import torch
import torch.nn as nn


def predict_constant_velocity(history_xy: np.ndarray, future_steps: int = 10) -> np.ndarray:
    """Extrapolate linearly from the last two observed points: (H, 2) -> (F, 2)."""
    if len(history_xy) < 2:
        return np.repeat(history_xy[-1:], future_steps, axis=0)
    vel = history_xy[-1] - history_xy[-2]
    steps = np.arange(1, future_steps + 1)[:, None]
    return history_xy[-1] + vel * steps


class MotionPredictionLSTM(nn.Module):
    """Lightweight PyTorch LSTM trajectory predictor trained on nuScenes-mini."""

    def __init__(self, hidden_dim: int = 64, future_steps: int = 12):
        super().__init__()
        self.future_steps = future_steps
        self.encoder = nn.LSTM(2, hidden_dim, num_layers=2, batch_first=True, dropout=0.1)
        self.head = nn.Sequential(
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, future_steps * 2),
        )

    def forward(self, history_xy: torch.Tensor) -> torch.Tensor:
        _, (hn, _) = self.encoder(history_xy)
        return self.head(hn[-1]).view(-1, self.future_steps, 2)
