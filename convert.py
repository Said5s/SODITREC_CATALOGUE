import os
from PIL import Image

# أسماء المجلدات التي تحتوي على الصور
folders = ['plomberie', 'echelle', 'fixations','nouveautes']
quality_level = 80  # جودة ممتازة مع حجم صغير جداً

for folder in folders:
    if not os.path.exists(folder):
        print(f"المجلد {folder} غير موجود، تم تجاوزه.")
        continue
    
    print(f"--- جاري معالجة مجلد: {folder} ---")
    for filename in os.listdir(folder):
        # البحث عن الصور القديمة بصيغها المختلفة
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            img_path = os.path.join(folder, filename)
            base_name = os.path.splitext(filename)[0]
            webp_path = os.path.join(folder, f"{base_name}.webp")
            
            try:
                # فتح الصورة وتحويلها وحفظها بصيغة webp
                with Image.open(img_path) as img:
                    img.save(webp_path, 'WEBP', quality=quality_level)
                
                # حذف الصورة القديمة بعد النجاح في حفظ الجديدة
                os.remove(img_path)
                print(f"تم بنجاح: {filename} ➡️ تحويل وحذف القديمة")
                
            except Exception as e:
                print(f"خطأ في معالجة الملف {filename}: {e}")

print("\n✨ اكتملت عملية تحويل وحذف الصور القديمة بنجاح!")