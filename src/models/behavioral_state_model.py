import torch
import torch.nn as nn
import numpy as np
from typing import Tuple

class BehavioralStateModel(nn.Module):
    def __init__(self, input_dim: int = 128, hidden_dim: int = 64):
        super().__init__()
        self.encoder = nn.LSTM(input_dim, hidden_dim, batch_first=True)
        self.state_projection = nn.Linear(hidden_dim, 128)
        
    def forward(self, sequence: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        # sequence shape: (batch_size, seq_len, input_dim)
        encoded, (hidden, cell) = self.encoder(sequence)
        state_vector = self.state_projection(hidden[-1])
        return state_vector, encoded
    
    def update_state(self, new_features: np.ndarray, current_state: torch.Tensor) -> torch.Tensor:
        # Update the state with new features
        with torch.no_grad():
            new_state = self.forward(torch.tensor([new_features], dtype=torch.float32))[0]
            return new_state