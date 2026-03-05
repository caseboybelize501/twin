import torch
import torch.nn as nn
import torch.nn.functional as F
from typing import List, Dict

class TransitionModel(nn.Module):
    def __init__(self, state_dim: int = 128, context_dim: int = 32, action_vocab_size: int = 50):
        super().__init__()
        self.state_dim = state_dim
        self.context_dim = context_dim
        self.action_vocab_size = action_vocab_size
        
        # MLP for transition prediction
        self.mlp = nn.Sequential(
            nn.Linear(state_dim + context_dim, 128),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, action_vocab_size)
        )
    
    def forward(self, state: torch.Tensor, context: torch.Tensor) -> torch.Tensor:
        # Concatenate state and context
        combined = torch.cat([state, context], dim=-1)
        logits = self.mlp(combined)
        probabilities = F.softmax(logits, dim=-1)
        return probabilities
    
    def sample_action(self, state: torch.Tensor, context: torch.Tensor) -> int:
        probs = self.forward(state, context)
        action_idx = torch.multinomial(probs, 1).item()
        return action_idx