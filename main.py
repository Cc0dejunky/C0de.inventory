import customtkinter as ctk
import csv
from tkinter import filedialog

# C0deNe0n colors from your brand information
NEON_PINK = "#ff69b4"
NEON_CYAN = "#00ffff"
NEON_WHITE = "#ffffff"
NEON_GRAY = "#333333"

# Set the appearance mode for CustomTkinter
ctk.set_appearance_mode("Light")  # C0deNe0n is always in light mode
ctk.set_default_color_theme("blue")  # Default theme, we'll customize our own

class CTkMessageBox(ctk.CTkToplevel):
    """
    A custom message box to display alerts and confirmations.
    This replaces `alert()` and `confirm()` for better UI control.
    """
    def __init__(self, master, message, title="Alert"):
        super().__init__(master)
        self.title(title)
        self.geometry("300x150")
        self.resizable(False, False)

        # Center the message box on the screen
        self.update_idletasks()
        x = self.master.winfo_x() + (self.master.winfo_width() - self.winfo_width()) // 2
        y = self.master.winfo_y() + (self.master.winfo_height() - self.winfo_height()) // 2
        self.geometry(f"+{x}+{y}")
        
        self.grab_set()  # Make the window modal

        frame = ctk.CTkFrame(self, fg_color=NEON_WHITE, corner_radius=10)
        frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        label = ctk.CTkLabel(frame, text=message, font=ctk.CTkFont(family="Inter", size=14), text_color=NEON_GRAY, wraplength=280)
        label.pack(padx=10, pady=(10, 5), expand=True)

        ok_button = ctk.CTkButton(frame, text="OK", command=self.destroy,
                                  fg_color=NEON_PINK, hover_color=NEON_CYAN,
                                  font=ctk.CTkFont(family="Inter", size=14, weight="bold"))
        ok_button.pack(padx=10, pady=(5, 10))


class AddProductForm(ctk.CTkToplevel):
    """
    A top-level window (modal dialog) for adding new product details.
    """
    def __init__(self, master, callback):
        super().__init__(master)
        self.master = master
        self.callback = callback # The function to call when saving the product
        self.title("Add New Product")
        self.geometry("600x650")
        self.resizable(False, False)
        
        # Center the window on the screen
        self.update_idletasks()
        x = self.master.winfo_x() + (self.master.winfo_width() - self.winfo_width()) // 2
        y = self.master.winfo_y() + (self.master.winfo_height() - self.winfo_height()) // 2
        self.geometry(f"+{x}+{y}")
        
        # Container frame for the form content
        self.form_frame = ctk.CTkFrame(self, corner_radius=10, fg_color=NEON_WHITE, border_width=3, border_color=NEON_CYAN)
        self.form_frame.pack(fill="both", expand=True, padx=20, pady=20)
        self.form_frame.grid_columnconfigure(0, weight=1)

        # Title and description
        self.form_title = ctk.CTkLabel(self.form_frame, text="Add New Product",
                                       font=ctk.CTkFont(family="Inter", size=24, weight="bold"),
                                       text_color=NEON_GRAY)
        self.form_title.grid(row=0, column=0, padx=20, pady=(20, 5), sticky="w")
        
        self.form_desc = ctk.CTkLabel(self.form_frame, text="Fill in the details for your product. Click save when you're done.",
                                      font=ctk.CTkFont(family="Inter", size=14),
                                      text_color=NEON_GRAY, wraplength=500)
        self.form_desc.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="w")
        
        # --- Form Fields ---
        row_counter = 2
        
        # Product Name
        self.name_label = ctk.CTkLabel(self.form_frame, text="Product Name (Title)", font=ctk.CTkFont(family="Inter", size=16), text_color=NEON_PINK)
        self.name_label.grid(row=row_counter, column=0, padx=20, pady=(10, 0), sticky="w")
        self.name_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Neon-Lit Keyboard", fg_color=NEON_WHITE, corner_radius=8, border_color=NEON_CYAN, border_width=2)
        self.name_entry.grid(row=row_counter + 1, column=0, padx=20, pady=(0, 10), sticky="ew")
        
        row_counter += 2
        
        # Description
        self.desc_label = ctk.CTkLabel(self.form_frame, text="Description", font=ctk.CTkFont(family="Inter", size=16), text_color=NEON_PINK)
        self.desc_label.grid(row=row_counter, column=0, padx=20, pady=(10, 0), sticky="w")
        self.desc_textbox = ctk.CTkTextbox(self.form_frame, height=80, fg_color=NEON_WHITE, corner_radius=8, border_color=NEON_CYAN, border_width=2)
        self.desc_textbox.grid(row=row_counter + 1, column=0, padx=20, pady=(0, 10), sticky="ew")
        
        row_counter += 2
        
        # Price and Quantity in a side-by-side frame
        self.pq_frame = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        self.pq_frame.grid(row=row_counter, column=0, sticky="ew", padx=20, pady=10)
        self.pq_frame.grid_columnconfigure(0, weight=1)
        self.pq_frame.grid_columnconfigure(1, weight=1)
        
        # Price
        self.price_label = ctk.CTkLabel(self.pq_frame, text="Price", font=ctk.CTkFont(family="Inter", size=16), text_color=NEON_PINK)
        self.price_label.grid(row=0, column=0, sticky="w")
        self.price_entry = ctk.CTkEntry(self.pq_frame, placeholder_text="0", fg_color=NEON_WHITE, corner_radius=8, border_color=NEON_CYAN, border_width=2)
        self.price_entry.grid(row=1, column=0, padx=(0, 10), sticky="ew")
        
        # Quantity
        self.qty_label = ctk.CTkLabel(self.pq_frame, text="Quantity", font=ctk.CTkFont(family="Inter", size=16), text_color=NEON_PINK)
        self.qty_label.grid(row=0, column=1, sticky="w")
        self.qty_entry = ctk.CTkEntry(self.pq_frame, placeholder_text="0", fg_color=NEON_WHITE, corner_radius=8, border_color=NEON_CYAN, border_width=2)
        self.qty_entry.grid(row=1, column=1, padx=(10, 0), sticky="ew")

        row_counter += 1
        
        # Image URL
        self.image_url_label = ctk.CTkLabel(self.form_frame, text="Image URL", font=ctk.CTkFont(family="Inter", size=16), text_color=NEON_PINK)
        self.image_url_label.grid(row=row_counter + 1, column=0, padx=20, pady=(10, 0), sticky="w")
        self.image_url_entry = ctk.CTkEntry(self.form_frame, placeholder_text="https://example.com/image.png", fg_color=NEON_WHITE, corner_radius=8, border_color=NEON_CYAN, border_width=2)
        self.image_url_entry.grid(row=row_counter + 2, column=0, padx=20, pady=(0, 10), sticky="ew")
        
        row_counter += 2

        # Tags
        self.tags_label = ctk.CTkLabel(self.form_frame, text="Tags", font=ctk.CTkFont(family="Inter", size=16), text_color=NEON_PINK)
        self.tags_label.grid(row=row_counter + 1, column=0, padx=20, pady=(10, 0), sticky="w")
        self.tags_entry = ctk.CTkEntry(self.form_frame, placeholder_text="comma-separated tags...", fg_color=NEON_WHITE, corner_radius=8, border_color=NEON_CYAN, border_width=2)
        self.tags_entry.grid(row=row_counter + 2, column=0, padx=20, pady=(0, 10), sticky="ew")

        row_counter += 2

        # Product Status
        self.status_label = ctk.CTkLabel(self.form_frame, text="Product Status", font=ctk.CTkFont(family="Inter", size=16), text_color=NEON_PINK)
        self.status_label.grid(row=row_counter + 1, column=0, padx=20, pady=(10, 0), sticky="w")
        self.status_dropdown = ctk.CTkOptionMenu(self.form_frame, 
                                                 values=["active", "draft", "archived"],
                                                 font=ctk.CTkFont(family="Inter", size=14),
                                                 fg_color=NEON_WHITE,
                                                 text_color=NEON_GRAY,
                                                 button_color=NEON_CYAN,
                                                 button_hover_color=NEON_PINK,
                                                 dropdown_fg_color=NEON_WHITE,
                                                 dropdown_hover_color=NEON_CYAN,
                                                 corner_radius=8)
        self.status_dropdown.grid(row=row_counter + 2, column=0, padx=20, pady=(0, 20), sticky="ew")

        row_counter += 2

        # --- Action Buttons ---
        self.button_frame = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        self.button_frame.grid(row=row_counter + 1, column=0, padx=20, pady=(10, 20), sticky="e")
        
        self.cancel_button = ctk.CTkButton(self.button_frame, text="Cancel",
                                           font=ctk.CTkFont(family="Inter", size=16, weight="bold"),
                                           fg_color="transparent",
                                           text_color=NEON_GRAY,
                                           hover_color="#e0e0e0",
                                           border_width=2,
                                           border_color=NEON_GRAY,
                                           command=self.destroy)
        self.cancel_button.pack(side="left", padx=(0, 10))
        
        self.save_button = ctk.CTkButton(self.button_frame, text="Save Product",
                                         font=ctk.CTkFont(family="Inter", size=16, weight="bold"),
                                         fg_color=NEON_PINK,
                                         hover_color=NEON_CYAN,
                                         command=self.save_product)
        self.save_button.pack(side="left")

    def save_product(self):
        """
        Collects data from the form fields and calls the callback function
        to add the product to the main app's list, with a check for duplicates.
        """
        new_tags = [tag.strip() for tag in self.tags_entry.get().split(',') if tag.strip()]
        new_status = self.status_dropdown.get().lower()

        # Check for duplicate tags
        existing_tags = self.master.get_all_tags()
        duplicate_tags = [tag for tag in new_tags if tag in existing_tags]
        if duplicate_tags:
            CTkMessageBox(self, f"The following tags already exist: {', '.join(duplicate_tags)}", "Duplicate Tags")
            return

        # Check for duplicate status (since statuses are limited, this is a simplified check)
        existing_statuses = self.master.get_all_statuses()
        if new_status in existing_statuses:
            # We don't want to add a duplicate status to the list, but we can still save the product.
            # The filter dropdowns will handle not showing duplicates.
            pass

        # If all checks pass, gather the product data and call the callback
        product_data = {
            "name": self.name_entry.get(),
            "description": self.desc_textbox.get("1.0", "end-1c"), # Get all text from textbox
            "price": self.price_entry.get(),
            "quantity": self.qty_entry.get(),
            "image_url": self.image_url_entry.get(),
            "tags": new_tags,
            "status": new_status
        }
        self.callback(product_data)
        self.destroy()

class App(ctk.CTk):
    """
    The main application window for the C0de.Inventory app.
    This version includes a dynamic product table and the form to add products.
    """
    def __init__(self):
        super().__init__()

        # Configure the main window
        self.title("C0de.Inventory - C0dejunky")
        self.geometry("1200x800")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # --- Product Data ---
        # This list will hold all of our products.
        self.products = []

        # Main frame to hold all other widgets
        self.main_frame = ctk.CTkFrame(self, fg_color="#f0f0f0", corner_radius=10)
        self.main_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        self.main_frame.grid_columnconfigure(0, weight=1)

        # Header frame for the title and main action buttons
        self.header_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 10))
        self.header_frame.grid_columnconfigure(0, weight=1)
        self.header_frame.grid_columnconfigure(1, weight=1)

        # Header label with C0deNe0n styling
        self.header_label = ctk.CTkLabel(self.header_frame, text="C0de.Inventory",
                                          font=ctk.CTkFont(family="Inter", size=36, weight="bold"),
                                          text_color=NEON_GRAY)
        self.header_label.grid(row=0, column=0, sticky="w")
        
        # Main action buttons frame
        self.action_buttons_frame = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        self.action_buttons_frame.grid(row=0, column=1, sticky="e")

        # Add Product button
        self.add_product_button = ctk.CTkButton(self.action_buttons_frame, text="+ Add Product",
                                                font=ctk.CTkFont(family="Inter", size=18, weight="bold"),
                                                text_color=NEON_WHITE,
                                                fg_color=NEON_CYAN,
                                                hover_color=NEON_PINK,
                                                border_width=2,
                                                border_color=NEON_CYAN,
                                                corner_radius=8,
                                                compound="left",
                                                command=self.add_product)
        self.add_product_button.pack(side="left", padx=(10, 0))
        
        # Export and Import CSV buttons (placeholders for now)
        self.export_button = ctk.CTkButton(self.action_buttons_frame, text="↓ Export",
                                           font=ctk.CTkFont(family="Inter", size=18, weight="bold"),
                                           fg_color=NEON_CYAN, hover_color=NEON_PINK, border_width=2,
                                           border_color=NEON_CYAN, corner_radius=8,
                                           command=self.export_to_csv)
        self.export_button.pack(side="left", padx=(10, 0))

        self.import_button = ctk.CTkButton(self.action_buttons_frame, text="↑ Import CSV",
                                           font=ctk.CTkFont(family="Inter", size=18, weight="bold"),
                                           fg_color=NEON_CYAN, hover_color=NEON_PINK, border_width=2,
                                           border_color=NEON_CYAN, corner_radius=8,
                                           command=self.import_from_csv)
        self.import_button.pack(side="left", padx=(10, 0))

        # --- Filters & Search UI ---
        self.filter_frame = ctk.CTkFrame(self.main_frame, corner_radius=10, border_width=3, border_color=NEON_CYAN, fg_color=NEON_WHITE)
        self.filter_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=10)
        self.filter_frame.grid_columnconfigure(0, weight=1)
        self.filter_frame.grid_columnconfigure(1, weight=1)
        self.filter_frame.grid_columnconfigure(2, weight=1)
        
        self.filter_label = ctk.CTkLabel(self.filter_frame, text="∇ Filters & Search",
                                         font=ctk.CTkFont(family="Inter", size=20, weight="bold"),
                                         text_color=NEON_GRAY)
        self.filter_label.grid(row=0, column=0, columnspan=3, padx=20, pady=(10, 5), sticky="w")
        
        self.search_entry = ctk.CTkEntry(self.filter_frame, placeholder_text="Search by name or description...",
                                         font=ctk.CTkFont(family="Inter", size=14),
                                         fg_color="#f0f0f0", corner_radius=8, border_color=NEON_GRAY, border_width=1)
        self.search_entry.grid(row=1, column=0, padx=(20, 10), pady=(0, 10), sticky="ew")

        # Status filter with label above
        status_frame = ctk.CTkFrame(self.filter_frame, fg_color="transparent")
        status_frame.grid(row=1, column=1, padx=(10, 10), pady=(0, 10), sticky="ew")
        status_frame.grid_columnconfigure(0, weight=1)
        
        self.status_filter_label = ctk.CTkLabel(status_frame, text="Filter by Status", text_color=NEON_GRAY, font=ctk.CTkFont(family="Inter", size=12))
        self.status_filter_label.grid(row=0, column=0, sticky="w")
        
        self.status_filter_dropdown = ctk.CTkOptionMenu(status_frame, values=["All", "active", "draft", "archived"],
                                                        font=ctk.CTkFont(family="Inter", size=14),
                                                        fg_color=NEON_WHITE,
                                                        text_color=NEON_GRAY,
                                                        button_color=NEON_CYAN,
                                                        button_hover_color=NEON_PINK,
                                                        dropdown_fg_color=NEON_WHITE,
                                                        dropdown_hover_color=NEON_CYAN,
                                                        corner_radius=8)
        self.status_filter_dropdown.grid(row=1, column=0, sticky="ew")

        # Tags filter with label above
        tags_frame = ctk.CTkFrame(self.filter_frame, fg_color="transparent")
        tags_frame.grid(row=1, column=2, padx=(10, 20), pady=(0, 10), sticky="ew")
        tags_frame.grid_columnconfigure(0, weight=1)

        self.tags_filter_label = ctk.CTkLabel(tags_frame, text="Filter by Tags", text_color=NEON_GRAY, font=ctk.CTkFont(family="Inter", size=12))
        self.tags_filter_label.grid(row=0, column=0, sticky="w")
        
        self.tags_filter_dropdown = ctk.CTkOptionMenu(tags_frame, values=["All"],
                                                      font=ctk.CTkFont(family="Inter", size=14),
                                                      fg_color=NEON_WHITE,
                                                      text_color=NEON_GRAY,
                                                      button_color=NEON_CYAN,
                                                      button_hover_color=NEON_PINK,
                                                      dropdown_fg_color=NEON_WHITE,
                                                      dropdown_hover_color=NEON_CYAN,
                                                      corner_radius=8)
        self.tags_filter_dropdown.grid(row=1, column=0, sticky="ew")

        # --- Product Table ---
        self.table_frame = ctk.CTkFrame(self.main_frame, corner_radius=10, border_width=3, border_color=NEON_PINK)
        self.table_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=10)
        self.table_frame.grid_columnconfigure(0, weight=1)
        self.table_frame.grid_rowconfigure(1, weight=1) # Allow the scrollable frame to expand

        # Table headers
        self.headers_frame = ctk.CTkFrame(self.table_frame, fg_color="transparent")
        self.headers_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 0))
        # Setting up column weights for proportional spacing
        self.headers_frame.grid_columnconfigure(0, weight=1) # Image
        self.headers_frame.grid_columnconfigure(1, weight=3) # Name
        self.headers_frame.grid_columnconfigure(2, weight=1) # Status
        self.headers_frame.grid_columnconfigure(3, weight=3) # Tags
        self.headers_frame.grid_columnconfigure(4, weight=1) # Price
        self.headers_frame.grid_columnconfigure(5, weight=1) # Quantity
        self.headers_frame.grid_columnconfigure(6, weight=1) # Actions

        headers = ["Image", "Name", "Status", "Tags", "Price", "Quantity", "Actions"]
        for i, header in enumerate(headers):
            ctk.CTkLabel(self.headers_frame, text=header, font=ctk.CTkFont(family="Inter", size=14, weight="bold"), text_color=NEON_GRAY).grid(row=0, column=i, padx=5, pady=5, sticky="w")
        
        # Scrollable frame for product rows
        self.product_rows_frame = ctk.CTkScrollableFrame(self.table_frame, fg_color="transparent")
        self.product_rows_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        # Match column weights to headers
        for i in range(7):
            self.product_rows_frame.grid_columnconfigure(i, weight=self.headers_frame.grid_columnconfigure(i)['weight'])

        # Pre-populate with some example products
        self.products.append({
            "name": "Neon-Lit Keyboard",
            "status": "active",
            "tags": ["gaming", "office", "shopify"],
            "price": "$129.99",
            "quantity": 42,
            "image_url": "https://placehold.co/50x50/ff69b4/00ffff?text=IMG"
        })
        self.products.append({
            "name": "Cyberpunk Mouse",
            "status": "active",
            "tags": ["gaming", "insta"],
            "price": "$79.99",
            "quantity": 13,
            "image_url": "https://placehold.co/50x50/ff69b4/00ffff?text=IMG"
        })
        self.products.append({
            "name": "Holographic Desk Mat",
            "status": "draft",
            "tags": ["office", "tiktok", "google"],
            "price": "$34.99",
            "quantity": 150,
            "image_url": "https://placehold.co/50x50/ff69b4/00ffff?text=IMG"
        })

        self.update_product_table()

    def get_all_tags(self):
        """Returns a set of all unique tags from the current product list."""
        all_tags = set()
        for p in self.products:
            for tag in p["tags"]:
                all_tags.add(tag)
        return all_tags

    def get_all_statuses(self):
        """Returns a set of all unique statuses from the current product list."""
        return set(p["status"] for p in self.products)

    def add_product_to_list(self, product_data):
        """Adds a new product dictionary to the products list and updates the table."""
        self.products.append(product_data)
        self.update_product_table()

    def update_product_table(self):
        """
        Refreshes the product table with the current list of products and updates filter dropdowns.
        """
        # Clear existing rows first
        for widget in self.product_rows_frame.winfo_children():
            widget.destroy()

        # Update the filter dropdowns with unique values from the product list
        self.update_filter_dropdowns()
        
        # Create new product rows
        for row_index, product in enumerate(self.products):
            # Create a row frame for each product
            row_frame = ctk.CTkFrame(self.product_rows_frame, fg_color="transparent", corner_radius=0, border_width=1, border_color=NEON_PINK)
            row_frame.grid(row=row_index, column=0, sticky="ew", padx=5, pady=5)
            row_frame.grid_columnconfigure(0, weight=1)
            row_frame.grid_columnconfigure(1, weight=3)
            row_frame.grid_columnconfigure(2, weight=1)
            row_frame.grid_columnconfigure(3, weight=3)
            row_frame.grid_columnconfigure(4, weight=1)
            row_frame.grid_columnconfigure(5, weight=1)
            row_frame.grid_columnconfigure(6, weight=1)

            # Product details
            # For a real app, you would load an image from the URL. Here we use a placeholder.
            ctk.CTkLabel(row_frame, text="[IMG]", text_color=NEON_GRAY, font=ctk.CTkFont(family="Inter", size=14)).grid(row=0, column=0, padx=5, pady=5, sticky="w")
            ctk.CTkLabel(row_frame, text=product["name"], text_color=NEON_GRAY, font=ctk.CTkFont(family="Inter", size=14)).grid(row=0, column=1, padx=5, pady=5, sticky="w")

            status_color = "#28a745" if product["status"] == "active" else "#ffc107"
            status_tag = ctk.CTkButton(row_frame, text=product["status"].upper(), text_color=NEON_WHITE, fg_color=status_color, hover=False, corner_radius=10, font=ctk.CTkFont(family="Inter", size=12, weight="bold"))
            status_tag.grid(row=0, column=2, padx=5, pady=5, sticky="w")

            tags_text = ", ".join(product["tags"])
            ctk.CTkLabel(row_frame, text=tags_text, text_color=NEON_GRAY, font=ctk.CTkFont(family="Inter", size=14)).grid(row=0, column=3, padx=5, pady=5, sticky="w")
            
            ctk.CTkLabel(row_frame, text=product["price"], text_color=NEON_GRAY, font=ctk.CTkFont(family="Inter", size=14)).grid(row=0, column=4, padx=5, pady=5, sticky="w")
            ctk.CTkLabel(row_frame, text=product["quantity"], text_color=NEON_GRAY, font=ctk.CTkFont(family="Inter", size=14)).grid(row=0, column=5, padx=5, pady=5, sticky="w")

            # Actions button
            ctk.CTkButton(row_frame, text="...", font=ctk.CTkFont(family="Inter", size=16), width=30, height=30, fg_color="transparent", text_color=NEON_GRAY, hover_color="#e0e0e0").grid(row=0, column=6, padx=5, pady=5, sticky="e")

    def update_filter_dropdowns(self):
        """
        Dynamically updates the filter dropdowns with unique statuses and tags
        from the current product list.
        """
        # Get unique statuses
        unique_statuses = sorted(list(self.get_all_statuses()))
        self.status_filter_dropdown.configure(values=["All"] + unique_statuses)

        # Get unique tags
        unique_tags = sorted(list(self.get_all_tags()))
        self.tags_filter_dropdown.configure(values=["All"] + unique_tags)

    def add_product(self):
        """
        Creates and displays the AddProductForm window.
        The callback is passed to the form to handle saving.
        """
        product_form = AddProductForm(self, callback=self.add_product_to_list)

    def export_to_csv(self):
        """Exports the current product data to a CSV file."""
        if not self.products:
            CTkMessageBox(self, "No products to export!", "Export Error")
            return

        # Open a file dialog to get a file path from the user
        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            title="Export Inventory to CSV"
        )
        
        if not filepath:
            return  # User canceled the dialog

        # The first product's keys will be our headers
        headers = list(self.products[0].keys())

        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=headers)
                writer.writeheader()
                for product in self.products:
                    writer.writerow(product)
            CTkMessageBox(self, f"Successfully exported to {filepath}", "Export Successful")
        except Exception as e:
            CTkMessageBox(self, f"An error occurred: {e}", "Export Failed")

    def import_from_csv(self):
        """Imports product data from a CSV file."""
        filepath = filedialog.askopenfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            title="Import Inventory from CSV"
        )

        if not filepath:
            return # User canceled the dialog

        try:
            with open(filepath, 'r', newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                new_products = []
                for row in reader:
                    # Clean up the data types from the CSV file
                    # Tags will come in as a string, so we split them
                    if 'tags' in row and isinstance(row['tags'], str):
                        row['tags'] = [tag.strip() for tag in row['tags'].split(',')]
                    new_products.append(row)
                
                self.products = new_products
                self.update_product_table()
            CTkMessageBox(self, f"Successfully imported from {filepath}", "Import Successful")
        except Exception as e:
            CTkMessageBox(self, f"An error occurred: {e}", "Import Failed")

if __name__ == "__main__":
    app = App()
    app.mainloop()

