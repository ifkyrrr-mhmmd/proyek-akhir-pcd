import numpy as np

def to_grayscale(image_array):
    """Konversi citra RGB ke Grayscale menggunakan rumus luma standard"""
    if len(image_array.shape) == 3:
        # Rumus luma: Y = 0.299*R + 0.587*G + 0.114*B
        # Asumsi RGB array
        return np.dot(image_array[..., :3], [0.299, 0.587, 0.114]).astype(np.uint8)
    return image_array

def calculate_otsu_threshold(image_array):
    """
    Menghitung threshold optimal menggunakan metode Otsu.
    Mencari nilai threshold yang memaksimalkan varians antar kelas (between-class variance).
    """
    # 1. Hitung histogram (frekuensi kemunculan tiap nilai piksel 0-255)
    hist, _ = np.histogram(image_array.flatten(), bins=256, range=(0, 256))
    
    # Total jumlah piksel
    total_pixels = image_array.size
    
    # Array untuk intensitas piksel [0, 1, ..., 255]
    pixel_values = np.arange(256)
    
    # Variabel untuk melacak nilai maksimum
    max_variance = -1
    optimal_threshold = 0
    
    # 2. Iterasi untuk setiap kemungkinan threshold (0-255)
    # Ini implementasi manual metode Otsu
    weight_background = 0
    sum_background = 0.0
    
    total_sum = np.sum(pixel_values * hist)
    
    for t in range(256):
        # Update weight background
        weight_background += hist[t]
        if weight_background == 0:
            continue
            
        weight_foreground = total_pixels - weight_background
        if weight_foreground == 0:
            break
            
        # Update sum background
        sum_background += float(t * hist[t])
        
        # Hitung mean (rata-rata) untuk background dan foreground
        mean_background = sum_background / weight_background
        mean_foreground = (total_sum - sum_background) / weight_foreground
        
        # Hitung between-class variance
        variance_between = weight_background * weight_foreground * (mean_background - mean_foreground) ** 2
        
        # Jika variance lebih besar dari max_variance sebelumnya, simpan threshold-nya
        if variance_between > max_variance:
            max_variance = variance_between
            optimal_threshold = t
            
    return optimal_threshold

def apply(image_array, method='otsu', manual_threshold=128):
    """
    Menerapkan Binerisasi (Thresholding) pada citra.
    
    Args:
        image_array (numpy.ndarray): Citra input (akan dikonversi ke grayscale otomatis)
        method (str): 'otsu' untuk otomatis, 'manual' untuk nilai dari user
        manual_threshold (int): Nilai threshold jika method='manual'
        
    Returns:
        tuple: (citra_biner, nilai_threshold_yang_digunakan)
    """
    # Konversi ke grayscale wajib untuk thresholding
    gray_image = to_grayscale(image_array)
    
    # Tentukan nilai threshold
    if method.lower() == 'otsu':
        thresh_value = calculate_otsu_threshold(gray_image)
    else:
        thresh_value = manual_threshold
        
    # Terapkan binerisasi (Teks biasanya lebih gelap dari latar belakang)
    # Background -> putih (255), Foreground/Teks -> hitam (0)
    # Namun metode standar adalah: > thresh menjadi 255, <= thresh menjadi 0.
    # Kita asumsikan dokumen standar, kertas cerah teks gelap. 
    binary_result = np.where(gray_image > thresh_value, 255, 0).astype(np.uint8)
    
    return binary_result, thresh_value
