import torch
import torch.nn as nn

def create_embedding_layer(vocab_size: int, d_model: int) -> nn.Embedding:
    """
    Returns an embedding layer with the requested dimensions.
    """
    embedding = nn.Embedding(vocab_size,d_model)
    return embedding 
    pass

def embed_tokens(embedding: nn.Embedding, tokens: torch.Tensor, d_model: int) -> torch.Tensor:
    """
    Returns scaled token embeddings.
    """
    embeddings= embedding(tokens)
    scaled_embeddings=embeddings * math.sqrt(d_model)
    return scaled_embeddings
    pass