import tkinter as tk
from PIL import ImageTk, Image

class ImageViewerGUI():
    def __init__(self):
        self.root = tk.Tk()
        self.images = ["images/cat1.jpg", "images/cat2.webp", "images/cat3.jpg", "images/jonBonJovi.jpg"]
        self.displayed_image = ""
        self.displayed_image_index = 0

        self._create_widgets()
        self._layout_widgets()
        
    def run(self):
        self.root.mainloop()

    def _create_widgets(self):
        self.image_label = tk.Label(self.root)
        self.button_grid = tk.Frame(self.root)

        if len(self.images) == 0:
            self.image_label.config(text = "No Images yet. Try uploading one!")
        else:
            original_image = Image.open(self.images[self.displayed_image_index])
            resized_image = original_image.resize((200, 200), Image.Resampling.LANCZOS)
            self.displayed_image = ImageTk.PhotoImage(resized_image)
            self.image_label.config(image=self.displayed_image)

        self.left_state = "disabled"
        self.right_state = "normal"
        self.left_button = tk.Button(self.button_grid, text="<<", command=self._scroll_left, state="disabled")
        self.right_button = tk.Button(self.button_grid, text=">>", command=self._scroll_right, state="normal")
        self.exit_button = tk.Button(self.button_grid, text="Exit Program", command=self.root.quit)


    def _layout_widgets(self):
        self._style_root()
        self.image_label.pack()
        self.button_grid.pack()
        self.left_button.grid(row=0, column=0)
        self.right_button.grid(row=0, column=2)
        self.exit_button.grid(row=0, column=1)

    def _style_root(self):
        self.root.title("Image Viewer")
        icon_image = Image.open("images/image_viewer_icon.png")
        self.icon = ImageTk.PhotoImage(icon_image)
        self.root.iconphoto(False, self.icon)
        self._center_window(width=800, height=600)

    def _center_window(self, width, height):
        self.root.update_idletasks()

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)

        self.root.geometry(f"{int(width)}x{int(height)}+{x}+{y}")
    
    def _scroll_left(self):
        self.displayed_image_index-=1

        if self.displayed_image_index == 0:
            self.left_state = "disabled"
            self.left_button.config(state=self.left_state)

        if self.displayed_image_index < len(self.images):
            self.right_state = "normal"
            self.right_button.config(state=self.right_state)

        self.displayed_image = self.images[self.displayed_image_index]
        original_image = Image.open(self.images[self.displayed_image_index])
        resized_image = original_image.resize((200, 200), Image.Resampling.LANCZOS)
        self.displayed_image = ImageTk.PhotoImage(resized_image)
        self.image_label.config(image=self.displayed_image)

    def _scroll_right(self):
        self.displayed_image_index+=1

        if self.displayed_image_index > 0:
            self.left_state = "normal"
            self.left_button.config(state=self.left_state)

        if self.displayed_image_index == len(self.images)-1:
            self.right_state = "disabled"
            self.right_button.config(state=self.right_state)

        self.displayed_image = self.images[self.displayed_image_index]
        original_image = Image.open(self.images[self.displayed_image_index])
        resized_image = original_image.resize((200, 200), Image.Resampling.LANCZOS)
        self.displayed_image = ImageTk.PhotoImage(resized_image)
        self.image_label.config(image=self.displayed_image)
        


if __name__ == "__main__":
    app = ImageViewerGUI()
    app.run()