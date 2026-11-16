"""
Reference Solution Implementation: Computer Vision Tensor Patch Extraction
"""
import torch

def extract_patch_embeddings(images: torch.Tensor, patch_size: int = 16) -> torch.Tensor:
    """
    Extracts non-overlapping image patches and flattens them into feature vectors.
    
    Args:
        images: Tensor of shape (batch, channels, height, width)
        patch_size: Square dimension of each extracted patch
        
    Returns:
        Tensor of shape (batch, num_patches, patch_dim)
    """
    B, C, H, W = images.shape
    assert H % patch_size == 0 and W % patch_size == 0, "Dimensions must be divisible by patch size"
    
    num_patches_h = H // patch_size
    num_patches_w = W // patch_size
    num_patches = num_patches_h * num_patches_w
    patch_dim = C * patch_size * patch_size
    
    # Modern tensor reshaping avoiding deprecated indexing syntax
    patches = images.unfold(2, patch_size, patch_size).unfold(3, patch_size, patch_size)
    patches = patches.permute(0, 2, 3, 1, 4, 5).contiguous()
    patches = patches.view(B, num_patches, patch_dim)
    
    return patches
