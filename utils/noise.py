import time
import random
import numpy as np
import opensimplex
from opensimplex import OpenSimplex
from PIL import Image

def noiseImg():
    # 1. Настройки картинки
    width, height = 512, 512
    scale = .05  # Масштаб шума: чем меньше число, тем крупнее и плавнее пятна

    seed = random.randint(1, 999999999)
    gen = opensimplex.OpenSimplex(seed=seed)

    # 3. Генерируем 2D-массив шума (используем быструю векторную функцию noise2array)
    x = np.arange(width) * scale
    y = np.arange(height) * scale
    noise_map = gen.noise2array(x, y)  # Возвращает значения примерно от -1.0 до 1.0

    # 4. Переводим значения [-1, 1] в яркость пикселей [0, 255]
    pixels = ((noise_map + 1) / 2 * 255).astype(np.uint8)


    # 5. Создаем и сохраняем картинку через Pillow ('L' — черно-белый режим)
    img = Image.fromarray(pixels, mode="L")
    filename = f"noise_{seed}.png"
    img.save(filename)
    return filename

