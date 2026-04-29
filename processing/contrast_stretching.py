import numpy as np

def apply(image_array):
    """
    Menerapkan Contrast Stretching pada citra.
    Menormalkan rentang intensitas piksel ke 0-255.
    
    Args:
        image_array (numpy.ndarray): Citra input (bisa grayscale atau RGB)
        
    Returns:
        numpy.ndarray: Citra hasil contrast stretching
    """
    # Pastikan tipe data float untuk perhitungan
    img_float = image_array.astype(np.float32)
    
    # Jika citra RGB (3 channel)
    if len(img_float.shape) == 3:
        # Terapkan pada setiap channel secara terpisah atau convert ke grayscale (opsional)
        # Di sini kita terapkan ke nilai intensitas global agar warna tidak bergeser aneh
        min_val = np.min(img_float)
        max_val = np.max(img_float)
    else:
        # Citra Grayscale (2 channel)
        min_val = np.min(img_float)
        max_val = np.max(img_float)
        
    # Hindari pembagian dengan nol jika citra warna solid
    if max_val == min_val:
        return image_array
        
    # Rumus Contrast Stretching: (x - min) / (max - min) * 255
    stretched = ((img_float - min_val) / (max_val - min_val)) * 255.0
    
    # Konversi kembali ke integer 8-bit
    return np.clip(stretched, 0, 255).astype(np.uint8)
