"""
Headless Automated Verification Suite for Computer Vision Tensor Lab
"""
import torch
import pytest
from solution.tensor_ops import extract_patch_embeddings

def test_tensor_indexing_contract():
    """Verify that multi-dimensional tensor slicing preserves dimensional invariants."""
    # Standard batch of 16 RGB images at 224x224 resolution
    batch_features = torch.randn(16, 3, 224, 224)
    patches = extract_patch_embeddings(batch_features, patch_size=16)
    
    # Structural assertion: 16 batches, 196 spatial patches (14x14 grid), 768 feature dimensions (3*16*16)
    expected_shape = (16, 196, 768)
    assert patches.shape == expected_shape, f"Dimension mismatch: expected {expected_shape}, got {patches.shape}"
    assert not torch.isnan(patches).any(), "Extracted tensor embeddings contain NaN values"

def test_single_channel_grayscale():
    """Verify behavior on single-channel grayscale input tensors."""
    single_channel = torch.randn(4, 1, 64, 64)
    patches = extract_patch_embeddings(single_channel, patch_size=8)
    assert patches.shape == (4, 64, 64), f"Unexpected shape for single-channel tensor: {patches.shape}"
