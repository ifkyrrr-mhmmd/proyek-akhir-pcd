from . import contrast_stretching
from . import median_filter
from . import thresholding

def process_image(image_array, params):
    """
    Menjalankan pipeline pemrosesan citra dari awal hingga akhir.
    
    Args:
        image_array (numpy.ndarray): Citra asli.
        params (dict): Dictionary parameter.
            - 'median_kernel': int (ukuran kernel untuk median filter)
            - 'thresh_method': str ('otsu' atau 'manual')
            - 'manual_thresh': int (jika thresh_method == 'manual')
            
    Returns:
        dict: Berisi hasil setiap tahap (original, cs, mf, final, dll).
    """
    
    results = {}
    results['original'] = image_array
    
    # Tahap 1: Contrast Stretching
    # Untuk memperbaiki dokumen kusam/pudar
    cs_result = contrast_stretching.apply(image_array)
    results['contrast_stretched'] = cs_result
    
    # Tahap 2: Median Filter
    # Untuk menghilangkan noise bercak noda akibat pemindaian
    kernel_size = params.get('median_kernel', 3)
    mf_result = median_filter.apply(cs_result, kernel_size=kernel_size)
    results['median_filtered'] = mf_result
    
    # Tahap 3: Thresholding (Binerisasi)
    # Untuk menghasilkan teks hitam tajam berlatar putih
    method = params.get('thresh_method', 'otsu')
    manual_th = params.get('manual_thresh', 128)
    
    th_result, used_thresh = thresholding.apply(
        mf_result, 
        method=method, 
        manual_threshold=manual_th
    )
    
    results['thresholded'] = th_result
    results['final'] = th_result
    results['threshold_value'] = used_thresh
    
    return results
