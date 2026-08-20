import tkinter as tk
from tkinter import Label
from PIL import Image, ImageTk
import urllib.request
import os

def create_meme_window():
    """Создаёт окно с мемом Роналду"""
    
    # Создаём главное окно
    root = tk.Tk()
    root.title("SUUU MEME")
    root.geometry("800x600")
    root.resizable(False, False)
    
    # Центрируем окно на экране
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    # Загружаем изображение мема
    image_url = "https://i.imgflip.com/1urxqy.jpg"
    image_path = "ronaldo_meme.jpg"
    
    # Скачиваем изображение если его нет
    if not os.path.exists(image_path):
        try:
            urllib.request.urlretrieve(image_url, image_path)
        except:
            # Если не удалось скачать, показываем текст
            label = Label(root, text="СУУУУУУУУУУ! 🎉\n\n(Роналду делает СУUU)\n\n🔥⚽🔥", 
                         font=("Arial", 40, "bold"), fg="red", bg="yellow")
            label.pack(expand=True)
            root.mainloop()
            return
    
    # Открываем изображение
    try:
        img = Image.open(image_path)
        img.thumbnail((800, 600), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        
        # Создаём метку с изображением
        label = Label(root, image=photo, bg="black")
        label.image = photo  # Сохраняем ссылку
        label.pack(expand=True, fill="both")
    except:
        # Если не удалось загрузить, показываем текст
        label = Label(root, text="СУУУУУУУУУУ! 🎉\n\n(Роналду делает СУUU)\n\n🔥⚽🔥", 
                     font=("Arial", 40, "bold"), fg="red", bg="yellow")
        label.pack(expand=True)
    
    # Закрываем при нажатии Escape
    root.bind('<Escape>', lambda e: root.destroy())
    
    root.mainloop()

if __name__ == "__main__":
    create_meme_window()
