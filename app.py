from tkinter import (
    Tk, Button, Label, filedialog,
    PhotoImage, Toplevel
)
from withoutbg import WithoutBG
from PIL import Image, ImageTk
import os



def get_output_dir():
    return os.path.join(os.path.expanduser("~"), "Pictures", "bg-remover")


root = Tk()
root.title("Background Remover ")

icon_path = "/home/azmee/Projects/pythonapp/icon.png"
if os.path.exists(icon_path):
    root.iconphoto(True, PhotoImage(file=icon_path))

class App:
    def __init__(self, root):
        self.root = root

        self.label = Label(root, text="Belum ada gambar yang dipilih")
        self.label.pack(pady=10)

        Button(
            root,
            text="Pilih Gambar",
            command=self.select_image
        ).pack(pady=5)

        Button(
            root,
            text="Hapus Background",
            command=self.remove_bg
        ).pack(pady=5)

        Button(
            root,
            text="Lihat Hasil",
            command=self.show_result
        ).pack(pady=5)

        self.image_path = None
        self.output_path = None

   
    def select_image(self):
        self.image_path = filedialog.askopenfilename(
            title="Pilih Gambar",
            filetypes=[("Images", "*.png *.jpg *.jpeg")]
        )

        if self.image_path:
            self.label.config(
                text=f"Selected: {os.path.basename(self.image_path)}"
            )

  
    def remove_bg(self):
        if not self.image_path:
            self.label.config(text="Pilih gambarnya dulu wedus ")
            return

        output_dir = get_output_dir()
        os.makedirs(output_dir, exist_ok=True)

        filename = os.path.splitext(
            os.path.basename(self.image_path)
        )[0]

        self.output_path = os.path.join(
            output_dir,
            f"{filename}_no_bg.png"
        )

        try:
            img = WithoutBG.opensource()
            result = img.remove_background(self.image_path)
            result.save(self.output_path)

            self.label.config(
                text=f"Saved ke: {self.output_path}"
            )

        except Exception as e:
            self.label.config(text=f"Error: {e}")

 
    def show_result(self):
        if not self.output_path or not os.path.exists(self.output_path):
            self.label.config(text="Belum ada hasil untuk ditampilkan")
            return

        win = Toplevel(self.root)
        win.title("Hasil Background Removed")

        img = Image.open(self.output_path)

      
        img.thumbnail((500, 500))

        photo = ImageTk.PhotoImage(img)

        label_img = Label(win, image=photo)
        label_img.image = photo  # WAJIB
        label_img.pack(padx=10, pady=10)



App(root)
root.mainloop()
