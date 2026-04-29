import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

def apply(image_array, kernel_size=3):
    """
    Menerapkan Median Filter untuk menghilangkan noise salt-and-pepper.
    Implementasi cepat menggunakan sliding_window_view dari NumPy.
    
    Args:
        image_array (numpy.ndarray): Citra input (biasanya grayscale)
        kernel_size (int): Ukuran matriks ketetanggaan (contoh: 3 untuk 3x3)
        
    Returns:
        numpy.ndarray: Citra hasil median filter
    """
    # Pastikan kernel ganjil
    if kernel_size % 2 == 0:
        kernel_size += 1
        
    pad_size = kernel_size // 2
    
    # Jika citra RGB
    if len(image_array.shape) == 3:
        # Terapkan filter per channel warna
        channels = []
        for i in range(3):
            chan = image_array[:, :, i]
            # Padding dengan mode 'edge' agar tepi gambar tidak hitam
            padded = np.pad(chan, pad_width=pad_size, mode='edge')
            # Buat sliding window
            windows = sliding_window_view(padded, (kernel_size, kernel_size))
            # Hitung nilai median pada 2 axis terakhir (ukuran kernel x kernel)
            filtered = np.median(windows, axis=(2, 3))
            channels.append(filtered)
            
        # Gabungkan kembali 3 channel
        result = np.stack(channels, axis=2)
    else:
        # Citra Grayscale
        padded = np.pad(image_array, pad_width=pad_size, mode='edge')
        windows = sliding_window_view(padded, (kernel_size, kernel_size))
        result = np.median(windows, axis=(2, 3))
        
    return result.astype(np.uint8)
