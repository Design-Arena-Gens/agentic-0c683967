import tkinter as tk
from tkinter import ttk, filedialog, colorchooser, messagebox, font as tkfont
from PIL import Image, ImageTk, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os
import json

class YouTubeThumbnailCreator:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Thumbnail Creator Pro")
        self.root.geometry("1400x900")
        self.root.configure(bg='#1a1a1a')

        # Canvas size untuk thumbnail YouTube (1280x720 optimal)
        self.canvas_width = 1280
        self.canvas_height = 720
        self.display_scale = 0.5  # Scale untuk display

        # Initialize variables
        self.background_image = None
        self.background_photo = None
        self.text_elements = []
        self.image_elements = []
        self.shapes = []
        self.current_text_id = None
        self.drag_data = {"x": 0, "y": 0, "item": None}

        # Settings
        self.settings = {
            'font_family': 'Arial',
            'font_size': 80,
            'font_bold': True,
            'font_italic': False,
            'text_color': '#FFFFFF',
            'outline_color': '#000000',
            'outline_width': 4,
            'shadow': True,
            'shadow_offset': 5,
            'bg_color': '#FF0000'
        }

        self.setup_ui()
        self.create_new_canvas()

    def setup_ui(self):
        # Main container
        main_container = tk.Frame(self.root, bg='#1a1a1a')
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Left panel - Tools
        left_panel = tk.Frame(main_container, bg='#2b2b2b', width=300)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10))
        left_panel.pack_propagate(False)

        # Center panel - Canvas
        center_panel = tk.Frame(main_container, bg='#1a1a1a')
        center_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # Right panel - Properties
        right_panel = tk.Frame(main_container, bg='#2b2b2b', width=300)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH)
        right_panel.pack_propagate(False)

        self.setup_left_panel(left_panel)
        self.setup_center_panel(center_panel)
        self.setup_right_panel(right_panel)

    def setup_left_panel(self, panel):
        title = tk.Label(panel, text="🎨 TOOLS", font=('Arial', 16, 'bold'),
                        bg='#2b2b2b', fg='#ffffff')
        title.pack(pady=10)

        # Background section
        bg_frame = tk.LabelFrame(panel, text="Background", font=('Arial', 10, 'bold'),
                                bg='#2b2b2b', fg='#ffffff', bd=2)
        bg_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(bg_frame, text="📁 Upload Image", command=self.upload_background,
                 bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=5)

        tk.Button(bg_frame, text="🎨 Solid Color", command=self.set_solid_background,
                 bg='#2196F3', fg='white', font=('Arial', 10, 'bold'),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=5)

        tk.Button(bg_frame, text="🌈 Gradient", command=self.create_gradient_background,
                 bg='#9C27B0', fg='white', font=('Arial', 10, 'bold'),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=5)

        # Text section
        text_frame = tk.LabelFrame(panel, text="Text", font=('Arial', 10, 'bold'),
                                  bg='#2b2b2b', fg='#ffffff', bd=2)
        text_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(text_frame, text="✏️ Add Text", command=self.add_text,
                 bg='#FF5722', fg='white', font=('Arial', 10, 'bold'),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=5)

        # Image section
        img_frame = tk.LabelFrame(panel, text="Images", font=('Arial', 10, 'bold'),
                                 bg='#2b2b2b', fg='#ffffff', bd=2)
        img_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(img_frame, text="🖼️ Add Image/Logo", command=self.add_image,
                 bg='#FF9800', fg='white', font=('Arial', 10, 'bold'),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=5)

        # Shapes section
        shape_frame = tk.LabelFrame(panel, text="Shapes", font=('Arial', 10, 'bold'),
                                   bg='#2b2b2b', fg='#ffffff', bd=2)
        shape_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(shape_frame, text="⬛ Rectangle", command=lambda: self.add_shape('rectangle'),
                 bg='#607D8B', fg='white', font=('Arial', 10),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=2)

        tk.Button(shape_frame, text="⚫ Circle", command=lambda: self.add_shape('circle'),
                 bg='#607D8B', fg='white', font=('Arial', 10),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=2)

        tk.Button(shape_frame, text="⬆️ Arrow", command=lambda: self.add_shape('arrow'),
                 bg='#607D8B', fg='white', font=('Arial', 10),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=2)

        # Effects section
        effect_frame = tk.LabelFrame(panel, text="Effects", font=('Arial', 10, 'bold'),
                                     bg='#2b2b2b', fg='#ffffff', bd=2)
        effect_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(effect_frame, text="✨ Blur Background", command=self.blur_background,
                 bg='#3F51B5', fg='white', font=('Arial', 10),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=2)

        tk.Button(effect_frame, text="🔆 Brightness", command=self.adjust_brightness,
                 bg='#3F51B5', fg='white', font=('Arial', 10),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=2)

        tk.Button(effect_frame, text="🎭 Contrast", command=self.adjust_contrast,
                 bg='#3F51B5', fg='white', font=('Arial', 10),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=2)

        # File operations
        file_frame = tk.LabelFrame(panel, text="File", font=('Arial', 10, 'bold'),
                                  bg='#2b2b2b', fg='#ffffff', bd=2)
        file_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(file_frame, text="💾 Save Thumbnail", command=self.save_thumbnail,
                 bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=2)

        tk.Button(file_frame, text="📋 Load Template", command=self.load_template,
                 bg='#2196F3', fg='white', font=('Arial', 10),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=2)

        tk.Button(file_frame, text="💾 Save Template", command=self.save_template,
                 bg='#2196F3', fg='white', font=('Arial', 10),
                 cursor='hand2').pack(fill=tk.X, padx=5, pady=2)

    def setup_center_panel(self, panel):
        title = tk.Label(panel, text="🎬 CANVAS (1280 x 720)", font=('Arial', 14, 'bold'),
                        bg='#1a1a1a', fg='#ffffff')
        title.pack(pady=5)

        # Canvas container
        canvas_container = tk.Frame(panel, bg='#000000', bd=2, relief=tk.SOLID)
        canvas_container.pack(expand=True)

        self.canvas = tk.Canvas(canvas_container,
                               width=int(self.canvas_width * self.display_scale),
                               height=int(self.canvas_height * self.display_scale),
                               bg='#ffffff', highlightthickness=0)
        self.canvas.pack()

        # Bind events
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Double-Button-1>", self.on_double_click)

    def setup_right_panel(self, panel):
        title = tk.Label(panel, text="⚙️ PROPERTIES", font=('Arial', 16, 'bold'),
                        bg='#2b2b2b', fg='#ffffff')
        title.pack(pady=10)

        # Scrollable frame
        canvas = tk.Canvas(panel, bg='#2b2b2b', highlightthickness=0)
        scrollbar = ttk.Scrollbar(panel, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#2b2b2b')

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Text properties
        text_props = tk.LabelFrame(scrollable_frame, text="Text Properties",
                                   font=('Arial', 10, 'bold'), bg='#2b2b2b',
                                   fg='#ffffff', bd=2)
        text_props.pack(fill=tk.X, padx=10, pady=5)

        # Font family
        tk.Label(text_props, text="Font:", bg='#2b2b2b', fg='#ffffff').pack(anchor=tk.W, padx=5)
        self.font_var = tk.StringVar(value='Arial')
        font_combo = ttk.Combobox(text_props, textvariable=self.font_var,
                                  values=['Arial', 'Impact', 'Comic Sans MS', 'Times New Roman',
                                         'Helvetica', 'Verdana', 'Georgia', 'Courier New'])
        font_combo.pack(fill=tk.X, padx=5, pady=2)
        font_combo.bind('<<ComboboxSelected>>', self.update_text_properties)

        # Font size
        tk.Label(text_props, text="Size:", bg='#2b2b2b', fg='#ffffff').pack(anchor=tk.W, padx=5)
        self.size_var = tk.IntVar(value=80)
        size_scale = tk.Scale(text_props, from_=20, to=200, orient=tk.HORIZONTAL,
                             variable=self.size_var, bg='#2b2b2b', fg='#ffffff',
                             highlightthickness=0, command=self.update_text_properties)
        size_scale.pack(fill=tk.X, padx=5, pady=2)

        # Font style
        style_frame = tk.Frame(text_props, bg='#2b2b2b')
        style_frame.pack(fill=tk.X, padx=5, pady=5)

        self.bold_var = tk.BooleanVar(value=True)
        tk.Checkbutton(style_frame, text="Bold", variable=self.bold_var,
                      bg='#2b2b2b', fg='#ffffff', selectcolor='#1a1a1a',
                      command=self.update_text_properties).pack(side=tk.LEFT)

        self.italic_var = tk.BooleanVar(value=False)
        tk.Checkbutton(style_frame, text="Italic", variable=self.italic_var,
                      bg='#2b2b2b', fg='#ffffff', selectcolor='#1a1a1a',
                      command=self.update_text_properties).pack(side=tk.LEFT)

        # Text color
        color_frame = tk.Frame(text_props, bg='#2b2b2b')
        color_frame.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(color_frame, text="Text Color:", bg='#2b2b2b', fg='#ffffff').pack(side=tk.LEFT)
        self.text_color_btn = tk.Button(color_frame, text="  ", width=3,
                                       bg='#FFFFFF', command=self.choose_text_color)
        self.text_color_btn.pack(side=tk.LEFT, padx=5)

        # Outline
        tk.Label(text_props, text="Outline Width:", bg='#2b2b2b', fg='#ffffff').pack(anchor=tk.W, padx=5)
        self.outline_var = tk.IntVar(value=4)
        outline_scale = tk.Scale(text_props, from_=0, to=20, orient=tk.HORIZONTAL,
                                variable=self.outline_var, bg='#2b2b2b', fg='#ffffff',
                                highlightthickness=0, command=self.update_text_properties)
        outline_scale.pack(fill=tk.X, padx=5, pady=2)

        outline_color_frame = tk.Frame(text_props, bg='#2b2b2b')
        outline_color_frame.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(outline_color_frame, text="Outline Color:", bg='#2b2b2b', fg='#ffffff').pack(side=tk.LEFT)
        self.outline_color_btn = tk.Button(outline_color_frame, text="  ", width=3,
                                          bg='#000000', command=self.choose_outline_color)
        self.outline_color_btn.pack(side=tk.LEFT, padx=5)

        # Shadow
        self.shadow_var = tk.BooleanVar(value=True)
        tk.Checkbutton(text_props, text="Shadow Effect", variable=self.shadow_var,
                      bg='#2b2b2b', fg='#ffffff', selectcolor='#1a1a1a',
                      command=self.update_text_properties).pack(anchor=tk.W, padx=5)

        # Layer management
        layer_frame = tk.LabelFrame(scrollable_frame, text="Layers",
                                   font=('Arial', 10, 'bold'), bg='#2b2b2b',
                                   fg='#ffffff', bd=2)
        layer_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(layer_frame, text="⬆️ Bring Forward", command=self.bring_forward,
                 bg='#546E7A', fg='white').pack(fill=tk.X, padx=5, pady=2)

        tk.Button(layer_frame, text="⬇️ Send Backward", command=self.send_backward,
                 bg='#546E7A', fg='white').pack(fill=tk.X, padx=5, pady=2)

        tk.Button(layer_frame, text="🗑️ Delete Selected", command=self.delete_selected,
                 bg='#F44336', fg='white').pack(fill=tk.X, padx=5, pady=2)

        # Tips section
        tips_frame = tk.LabelFrame(scrollable_frame, text="💡 Tips",
                                  font=('Arial', 10, 'bold'), bg='#2b2b2b',
                                  fg='#ffffff', bd=2)
        tips_frame.pack(fill=tk.X, padx=10, pady=5)

        tips_text = """
• Use bold, large text (80-120px)
• High contrast colors (white text + dark outline)
• Keep it simple - 3-7 words max
• Bright, eye-catching colors
• Add human faces for emotion
• Use arrows to guide attention
• Include brand colors/logo
• Test readability at small size
        """
        tk.Label(tips_frame, text=tips_text, bg='#2b2b2b', fg='#aaaaaa',
                justify=tk.LEFT, font=('Arial', 8)).pack(padx=5, pady=5)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_new_canvas(self):
        # Create blank white canvas
        self.working_image = Image.new('RGB', (self.canvas_width, self.canvas_height), 'white')
        self.update_canvas_display()

    def update_canvas_display(self):
        # Render everything to working image
        display_img = self.working_image.copy()
        draw = ImageDraw.Draw(display_img)

        # Draw shapes
        for shape in self.shapes:
            self.draw_shape(draw, shape)

        # Draw images
        for img_elem in self.image_elements:
            display_img.paste(img_elem['image'], (img_elem['x'], img_elem['y']),
                            img_elem['image'] if img_elem['image'].mode == 'RGBA' else None)

        # Draw text elements
        for text_elem in self.text_elements:
            self.draw_text(draw, text_elem)

        # Scale for display
        display_img = display_img.resize((int(self.canvas_width * self.display_scale),
                                         int(self.canvas_height * self.display_scale)),
                                        Image.LANCZOS)

        self.display_photo = ImageTk.PhotoImage(display_img)
        self.canvas.delete("all")
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.display_photo)

        # Draw selection boxes
        for text_elem in self.text_elements:
            if text_elem.get('selected'):
                x, y = text_elem['x'], text_elem['y']
                bbox = text_elem.get('bbox', (x, y, x+100, y+50))
                self.canvas.create_rectangle(
                    bbox[0] * self.display_scale, bbox[1] * self.display_scale,
                    bbox[2] * self.display_scale, bbox[3] * self.display_scale,
                    outline='#00ff00', width=2, dash=(5, 5)
                )

    def draw_text(self, draw, text_elem):
        text = text_elem['text']
        x, y = text_elem['x'], text_elem['y']
        font_family = text_elem.get('font_family', 'Arial')
        font_size = text_elem.get('font_size', 80)
        color = text_elem.get('color', '#FFFFFF')
        outline_color = text_elem.get('outline_color', '#000000')
        outline_width = text_elem.get('outline_width', 4)
        bold = text_elem.get('bold', True)
        italic = text_elem.get('italic', False)
        shadow = text_elem.get('shadow', True)

        # Load font
        try:
            font_path = self.get_font_path(font_family, bold, italic)
            font = ImageFont.truetype(font_path, font_size)
        except:
            font = ImageFont.load_default()

        # Draw shadow
        if shadow:
            shadow_offset = 5
            for offset_x in range(-shadow_offset, shadow_offset+1):
                for offset_y in range(-shadow_offset, shadow_offset+1):
                    if offset_x != 0 or offset_y != 0:
                        draw.text((x + offset_x, y + offset_y), text,
                                font=font, fill='#00000080')

        # Draw outline
        if outline_width > 0:
            for offset_x in range(-outline_width, outline_width+1):
                for offset_y in range(-outline_width, outline_width+1):
                    draw.text((x + offset_x, y + offset_y), text,
                            font=font, fill=outline_color)

        # Draw main text
        draw.text((x, y), text, font=font, fill=color)

        # Store bounding box
        bbox = draw.textbbox((x, y), text, font=font)
        text_elem['bbox'] = bbox

    def draw_shape(self, draw, shape):
        shape_type = shape['type']
        x, y = shape['x'], shape['y']
        width, height = shape.get('width', 200), shape.get('height', 100)
        color = shape.get('color', '#FF0000')
        alpha = shape.get('alpha', 128)

        if shape_type == 'rectangle':
            draw.rectangle([x, y, x+width, y+height], fill=color + f'{alpha:02x}')
        elif shape_type == 'circle':
            draw.ellipse([x, y, x+width, y+height], fill=color + f'{alpha:02x}')
        elif shape_type == 'arrow':
            # Simple arrow shape
            points = [
                (x, y + height//2),
                (x + width*0.6, y + height//2),
                (x + width*0.6, y),
                (x + width, y + height//2),
                (x + width*0.6, y + height),
                (x + width*0.6, y + height//2)
            ]
            draw.polygon(points, fill=color + f'{alpha:02x}')

    def get_font_path(self, family, bold, italic):
        # Try to find system fonts
        font_map = {
            'Arial': 'arial',
            'Impact': 'impact',
            'Comic Sans MS': 'comic',
            'Times New Roman': 'times',
            'Helvetica': 'arial',  # Fallback
            'Verdana': 'verdana',
            'Georgia': 'georgia',
            'Courier New': 'cour'
        }

        base = font_map.get(family, 'arial')
        suffix = ''
        if bold and italic:
            suffix = 'bi'
        elif bold:
            suffix = 'bd'
        elif italic:
            suffix = 'i'

        # Windows fonts
        paths = [
            f"C:/Windows/Fonts/{base}{suffix}.ttf",
            f"/usr/share/fonts/truetype/liberation/{family.replace(' ', '')}-{suffix or 'Regular'}.ttf",
            f"/System/Library/Fonts/{family}.ttc",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        ]

        for path in paths:
            if os.path.exists(path):
                return path

        return "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

    def upload_background(self):
        file_path = filedialog.askopenfilename(
            title="Select Background Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif")]
        )
        if file_path:
            img = Image.open(file_path)
            img = img.resize((self.canvas_width, self.canvas_height), Image.LANCZOS)
            self.working_image = img.convert('RGB')
            self.update_canvas_display()

    def set_solid_background(self):
        color = colorchooser.askcolor(title="Choose Background Color")[1]
        if color:
            self.working_image = Image.new('RGB', (self.canvas_width, self.canvas_height), color)
            self.update_canvas_display()

    def create_gradient_background(self):
        # Create gradient from top to bottom
        color1 = colorchooser.askcolor(title="Choose Start Color")[1]
        if not color1:
            return
        color2 = colorchooser.askcolor(title="Choose End Color")[1]
        if not color2:
            return

        img = Image.new('RGB', (self.canvas_width, self.canvas_height))
        draw = ImageDraw.Draw(img)

        r1, g1, b1 = int(color1[1:3], 16), int(color1[3:5], 16), int(color1[5:7], 16)
        r2, g2, b2 = int(color2[1:3], 16), int(color2[3:5], 16), int(color2[5:7], 16)

        for y in range(self.canvas_height):
            ratio = y / self.canvas_height
            r = int(r1 + (r2 - r1) * ratio)
            g = int(g1 + (g2 - g1) * ratio)
            b = int(b1 + (b2 - b1) * ratio)
            draw.line([(0, y), (self.canvas_width, y)], fill=(r, g, b))

        self.working_image = img
        self.update_canvas_display()

    def add_text(self):
        text = tk.simpledialog.askstring("Add Text", "Enter text:")
        if text:
            text_elem = {
                'text': text,
                'x': self.canvas_width // 2 - 200,
                'y': self.canvas_height // 2 - 50,
                'font_family': self.font_var.get(),
                'font_size': self.size_var.get(),
                'color': self.settings['text_color'],
                'outline_color': self.settings['outline_color'],
                'outline_width': self.outline_var.get(),
                'bold': self.bold_var.get(),
                'italic': self.italic_var.get(),
                'shadow': self.shadow_var.get(),
                'selected': False
            }
            self.text_elements.append(text_elem)
            self.update_canvas_display()

    def add_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif")]
        )
        if file_path:
            img = Image.open(file_path)

            # Ask for size
            scale = tk.simpledialog.askfloat("Image Size", "Enter scale (0.1 - 2.0):",
                                            initialvalue=0.5, minvalue=0.1, maxvalue=2.0)
            if scale:
                new_size = (int(img.width * scale), int(img.height * scale))
                img = img.resize(new_size, Image.LANCZOS)

                if img.mode != 'RGBA':
                    img = img.convert('RGBA')

                img_elem = {
                    'image': img,
                    'x': self.canvas_width // 2 - img.width // 2,
                    'y': self.canvas_height // 2 - img.height // 2,
                    'selected': False
                }
                self.image_elements.append(img_elem)
                self.update_canvas_display()

    def add_shape(self, shape_type):
        color = colorchooser.askcolor(title="Choose Shape Color")[1]
        if color:
            shape = {
                'type': shape_type,
                'x': self.canvas_width // 2 - 100,
                'y': self.canvas_height // 2 - 50,
                'width': 200,
                'height': 100,
                'color': color,
                'alpha': 180,
                'selected': False
            }
            self.shapes.append(shape)
            self.update_canvas_display()

    def blur_background(self):
        self.working_image = self.working_image.filter(ImageFilter.GaussianBlur(radius=5))
        self.update_canvas_display()

    def adjust_brightness(self):
        factor = tk.simpledialog.askfloat("Brightness", "Enter factor (0.5 - 2.0):",
                                         initialvalue=1.2, minvalue=0.5, maxvalue=2.0)
        if factor:
            enhancer = ImageEnhance.Brightness(self.working_image)
            self.working_image = enhancer.enhance(factor)
            self.update_canvas_display()

    def adjust_contrast(self):
        factor = tk.simpledialog.askfloat("Contrast", "Enter factor (0.5 - 2.0):",
                                         initialvalue=1.3, minvalue=0.5, maxvalue=2.0)
        if factor:
            enhancer = ImageEnhance.Contrast(self.working_image)
            self.working_image = enhancer.enhance(factor)
            self.update_canvas_display()

    def choose_text_color(self):
        color = colorchooser.askcolor(title="Choose Text Color")[1]
        if color:
            self.settings['text_color'] = color
            self.text_color_btn.configure(bg=color)
            self.update_selected_text_property('color', color)

    def choose_outline_color(self):
        color = colorchooser.askcolor(title="Choose Outline Color")[1]
        if color:
            self.settings['outline_color'] = color
            self.outline_color_btn.configure(bg=color)
            self.update_selected_text_property('outline_color', color)

    def update_text_properties(self, event=None):
        for text_elem in self.text_elements:
            if text_elem.get('selected'):
                text_elem['font_family'] = self.font_var.get()
                text_elem['font_size'] = self.size_var.get()
                text_elem['bold'] = self.bold_var.get()
                text_elem['italic'] = self.italic_var.get()
                text_elem['outline_width'] = self.outline_var.get()
                text_elem['shadow'] = self.shadow_var.get()
        self.update_canvas_display()

    def update_selected_text_property(self, prop, value):
        for text_elem in self.text_elements:
            if text_elem.get('selected'):
                text_elem[prop] = value
        self.update_canvas_display()

    def on_press(self, event):
        # Deselect all first
        for elem in self.text_elements:
            elem['selected'] = False

        # Convert display coordinates to actual coordinates
        actual_x = event.x / self.display_scale
        actual_y = event.y / self.display_scale

        # Check if clicked on text
        for text_elem in reversed(self.text_elements):
            bbox = text_elem.get('bbox')
            if bbox:
                if bbox[0] <= actual_x <= bbox[2] and bbox[1] <= actual_y <= bbox[3]:
                    text_elem['selected'] = True
                    self.drag_data["item"] = text_elem
                    self.drag_data["x"] = actual_x
                    self.drag_data["y"] = actual_y

                    # Update property panel
                    self.font_var.set(text_elem.get('font_family', 'Arial'))
                    self.size_var.set(text_elem.get('font_size', 80))
                    self.bold_var.set(text_elem.get('bold', True))
                    self.italic_var.set(text_elem.get('italic', False))
                    self.outline_var.set(text_elem.get('outline_width', 4))
                    self.shadow_var.set(text_elem.get('shadow', True))

                    break

        self.update_canvas_display()

    def on_drag(self, event):
        if self.drag_data["item"]:
            actual_x = event.x / self.display_scale
            actual_y = event.y / self.display_scale

            delta_x = actual_x - self.drag_data["x"]
            delta_y = actual_y - self.drag_data["y"]

            self.drag_data["item"]['x'] += delta_x
            self.drag_data["item"]['y'] += delta_y

            self.drag_data["x"] = actual_x
            self.drag_data["y"] = actual_y

            self.update_canvas_display()

    def on_release(self, event):
        self.drag_data["item"] = None

    def on_double_click(self, event):
        actual_x = event.x / self.display_scale
        actual_y = event.y / self.display_scale

        for text_elem in self.text_elements:
            bbox = text_elem.get('bbox')
            if bbox and bbox[0] <= actual_x <= bbox[2] and bbox[1] <= actual_y <= bbox[3]:
                new_text = tk.simpledialog.askstring("Edit Text", "Enter new text:",
                                                    initialvalue=text_elem['text'])
                if new_text:
                    text_elem['text'] = new_text
                    self.update_canvas_display()
                break

    def bring_forward(self):
        for i, elem in enumerate(self.text_elements):
            if elem.get('selected') and i < len(self.text_elements) - 1:
                self.text_elements[i], self.text_elements[i+1] = self.text_elements[i+1], self.text_elements[i]
                break
        self.update_canvas_display()

    def send_backward(self):
        for i, elem in enumerate(self.text_elements):
            if elem.get('selected') and i > 0:
                self.text_elements[i], self.text_elements[i-1] = self.text_elements[i-1], self.text_elements[i]
                break
        self.update_canvas_display()

    def delete_selected(self):
        self.text_elements = [e for e in self.text_elements if not e.get('selected')]
        self.image_elements = [e for e in self.image_elements if not e.get('selected')]
        self.shapes = [s for s in self.shapes if not s.get('selected')]
        self.update_canvas_display()

    def save_thumbnail(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")]
        )
        if file_path:
            # Render final image at full resolution
            final_img = self.working_image.copy()
            draw = ImageDraw.Draw(final_img)

            for shape in self.shapes:
                self.draw_shape(draw, shape)

            for img_elem in self.image_elements:
                final_img.paste(img_elem['image'], (img_elem['x'], img_elem['y']),
                              img_elem['image'] if img_elem['image'].mode == 'RGBA' else None)

            for text_elem in self.text_elements:
                self.draw_text(draw, text_elem)

            final_img.save(file_path, quality=95, optimize=True)
            messagebox.showinfo("Success", f"Thumbnail saved to:\n{file_path}")

    def save_template(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")]
        )
        if file_path:
            template = {
                'text_elements': self.text_elements,
                'shapes': self.shapes,
                'background': None
            }

            with open(file_path, 'w') as f:
                json.dump(template, f, indent=2)
            messagebox.showinfo("Success", "Template saved!")

    def load_template(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json")]
        )
        if file_path:
            with open(file_path, 'r') as f:
                template = json.load(f)

            self.text_elements = template.get('text_elements', [])
            self.shapes = template.get('shapes', [])
            self.update_canvas_display()
            messagebox.showinfo("Success", "Template loaded!")

if __name__ == "__main__":
    root = tk.Tk()
    app = YouTubeThumbnailCreator(root)
    root.mainloop()
