#!/usr/bin/env python3
"""
Facebook Account Deactivation GUI
---------------------------------
A graphical user interface for the Facebook account deactivation script.
"""

import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import subprocess
import importlib.util
import tempfile
import time
import socket

# Facebook colors
FB_BLUE = "#1877F2"
FB_DARK_BLUE = "#166FE5"
FB_LIGHT_GRAY = "#F0F2F5"
FB_GRAY = "#65676B"
FB_GREEN = "#42B72A"
FB_DARK_GREEN = "#36A420"

class RedirectText:
    """Class for redirecting stdout to a tkinter Text widget."""
    def __init__(self, text_widget):
        self.text_widget = text_widget
        self.buffer = ""

    def write(self, string):
        self.buffer += string
        self.text_widget.configure(state="normal")
        self.text_widget.insert(tk.END, string)
        self.text_widget.see(tk.END)
        self.text_widget.configure(state="disabled")

    def flush(self):
        pass


class FacebookDeactivatorGUI:
    """GUI application for Facebook account deactivation."""
    
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("Facebook")
        # Narrower width for more authentic Facebook look
        self.root.geometry("450x600")
        self.root.resizable(True, True)
        self.root.configure(bg=FB_LIGHT_GRAY)
        
        # Create main frame with Facebook background color
        self.main_frame = tk.Frame(self.root, bg=FB_LIGHT_GRAY, padx=15, pady=15)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create and place widgets
        self._create_widgets()
        
        # Center window
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def _create_widgets(self):
        """Create and place all widgets in the GUI."""
        # Create Facebook header
        header_frame = tk.Frame(self.main_frame, bg=FB_BLUE, height=50)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        header_frame.pack_propagate(False)
        
        # Facebook text logo
        fb_logo = tk.Label(
            header_frame,
            text="facebook",
            font=("Arial", 24, "bold"),
            fg="white",
            bg=FB_BLUE
        )
        fb_logo.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Title
        title_frame = tk.Frame(self.main_frame, bg=FB_LIGHT_GRAY)
        title_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = tk.Label(
            title_frame, 
            text="Account Deactivation", 
            font=("Arial", 18, "bold"),
            bg=FB_LIGHT_GRAY,
            fg="#1C1E21"
        )
        title_label.pack(pady=(0, 5))
        
        subtitle_label = tk.Label(
            title_frame,
            text="Enter your account information below",
            font=("Arial", 12),
            bg=FB_LIGHT_GRAY,
            fg=FB_GRAY
        )
        subtitle_label.pack(pady=(0, 10))
        
        # Form frame
        form_frame = tk.Frame(
            self.main_frame,
            bg="white",
            bd=1,
            relief=tk.SOLID,
            padx=15,
            pady=15
        )
        form_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Email field
        email_label = tk.Label(
            form_frame, 
            text="Email or Phone Number:",
            font=("Arial", 12),
            bg="white",
            anchor=tk.W
        )
        email_label.pack(fill=tk.X, pady=(0, 5))
        
        self.email_var = tk.StringVar()
        email_entry = tk.Entry(
            form_frame, 
            textvariable=self.email_var, 
            font=("Arial", 12),
            bd=1,
            relief=tk.SOLID
        )
        email_entry.pack(fill=tk.X, pady=(0, 10))
        
        # Password field
        password_label = tk.Label(
            form_frame, 
            text="Password:",
            font=("Arial", 12),
            bg="white",
            anchor=tk.W
        )
        password_label.pack(fill=tk.X, pady=(0, 5))
        
        self.password_var = tk.StringVar()
        password_entry = tk.Entry(
            form_frame, 
            textvariable=self.password_var, 
            show="•", 
            font=("Arial", 12),
            bd=1,
            relief=tk.SOLID
        )
        password_entry.pack(fill=tk.X, pady=(0, 5))
        
        # Options frame
        options_frame = tk.Frame(
            self.main_frame,
            bg="white",
            bd=1,
            relief=tk.SOLID,
            padx=15,
            pady=15
        )
        options_frame.pack(fill=tk.X, pady=(0, 10))
        
        options_title = tk.Label(
            options_frame,
            text="Deactivation Options",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#1C1E21",
            anchor=tk.W
        )
        options_title.pack(fill=tk.X, pady=(0, 10))
        
        # Headless mode checkbox
        self.headless_var = tk.BooleanVar(value=True)
        headless_check = tk.Checkbutton(
            options_frame,
            text="Run in headless mode (no browser window)",
            variable=self.headless_var,
            bg="white",
            font=("Arial", 11),
            activebackground="white"
        )
        headless_check.pack(anchor=tk.W, pady=(0, 10))
        
        # Reason selection
        reason_label = tk.Label(
            options_frame,
            text="Deactivation reason:",
            font=("Arial", 11),
            bg="white",
            anchor=tk.W
        )
        reason_label.pack(fill=tk.X, pady=(0, 5))
        
        self.reason_var = tk.StringVar()
        reason_options = [
            "I have a privacy concern",
            "I don't find Facebook useful",
            "I have another Facebook account",
            "I spend too much time using Facebook",
            "I don't feel safe on Facebook",
            "I have a temporary issue",
            "Other"
        ]
        self.reason_var.set(reason_options[0])
        
        reason_combo = ttk.Combobox(
            options_frame,
            textvariable=self.reason_var,
            values=reason_options,
            state="readonly",
            font=("Arial", 11)
        )
        reason_combo.pack(fill=tk.X, pady=(0, 5))
        
        # Buttons frame
        buttons_frame = tk.Frame(self.main_frame, bg=FB_LIGHT_GRAY)
        buttons_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Install requirements button
        self.install_button = tk.Button(
            buttons_frame,
            text="Install Requirements",
            bg=FB_GREEN,
            fg="white",
            activebackground=FB_DARK_GREEN,
            activeforeground="white",
            font=("Arial", 12, "bold"),
            bd=0,
            padx=10,
            pady=8,
            cursor="hand2",
            command=self.install_requirements
        )
        self.install_button.pack(fill=tk.X, pady=(0, 10))
        
        # Deactivate button
        self.deactivate_button = tk.Button(
            buttons_frame,
            text="Deactivate Account",
            bg=FB_BLUE,
            fg="white",
            activebackground=FB_DARK_BLUE,
            activeforeground="white",
            font=("Arial", 12, "bold"),
            bd=0,
            padx=10,
            pady=8,
            cursor="hand2",
            command=self.deactivate_account
        )
        self.deactivate_button.pack(fill=tk.X)
        
        # Console output
        console_frame = tk.Frame(
            self.main_frame,
            bg="white",
            bd=1,
            relief=tk.SOLID
        )
        console_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        console_label = tk.Label(
            console_frame,
            text="Console Output",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#1C1E21",
            anchor=tk.W,
            padx=10,
            pady=5
        )
        console_label.pack(fill=tk.X)
        
        self.console = scrolledtext.ScrolledText(
            console_frame,
            state="disabled",
            bg="white",
            fg=FB_GRAY,
            font=("Consolas", 10),
            padx=10,
            pady=5
        )
        self.console.pack(fill=tk.BOTH, expand=True)
        
        # Redirect stdout to the console
        self.stdout_redirector = RedirectText(self.console)
        sys.stdout = self.stdout_redirector
    
    def install_requirements(self):
        """Install the required packages."""
        self.install_button.config(state=tk.DISABLED)
        print("Installing requirements...")
        
        def run_install():
            try:
                # Check if requirements.txt exists
                if not os.path.exists("requirements.txt"):
                    print("Error: requirements.txt not found.")
                    self.install_button.config(state=tk.NORMAL)
                    return
                
                # Run pip install
                process = subprocess.Popen(
                    [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    universal_newlines=True
                )
                
                # Print output in real-time
                for line in process.stdout:
                    print(line.strip())
                
                process.wait()
                
                if process.returncode == 0:
                    print("Requirements installed successfully!")
                else:
                    print(f"Error installing requirements. Exit code: {process.returncode}")
            except Exception as e:
                print(f"Error: {str(e)}")
            finally:
                self.install_button.config(state=tk.NORMAL)
        
        # Run in a separate thread to avoid freezing the GUI
        threading.Thread(target=run_install, daemon=True).start()
    
    def deactivate_account(self):
        """Run the deactivation script."""
        # Validate inputs
        email = self.email_var.get().strip()
        password = self.password_var.get().strip()
        
        if not email or not password:
            messagebox.showerror("Error", "Email and password are required.")
            return
        
        self.deactivate_button.config(state=tk.DISABLED)
        print("\nStarting deactivation process...")
        
        def run_deactivation():
            try:
                # Check if deactivate_facebook.py exists
                if not os.path.exists("deactivate_facebook.py"):
                    print("Error: deactivate_facebook.py not found.")
                    self.deactivate_button.config(state=tk.NORMAL)
                    return
                
                # Prepare arguments
                args = [
                    sys.executable,
                    "deactivate_facebook.py",
                    "--email", email,
                    "--password", password,
                    "--reason", self.reason_var.get()
                ]
                
                if self.headless_var.get():
                    args.append("--headless")
                
                # Run deactivation script
                process = subprocess.Popen(
                    args,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    universal_newlines=True
                )
                
                # Print output in real-time
                for line in process.stdout:
                    print(line.strip())
                
                process.wait()
                
                if process.returncode == 0:
                    print("Deactivation process completed successfully!")
                else:
                    print(f"Deactivation process failed. Exit code: {process.returncode}")
            except Exception as e:
                print(f"Error: {str(e)}")
            finally:
                self.deactivate_button.config(state=tk.NORMAL)
        
        # Run in a separate thread to avoid freezing the GUI
        threading.Thread(target=run_deactivation, daemon=True).start()


# Global socket for single instance check
_instance_socket = None

def is_already_running():
    """Check if another instance of the application is already running using socket binding."""
    global _instance_socket
    
    # Create a socket and try to bind to a specific port
    _instance_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    _instance_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 0)
    
    try:
        # Try to bind to port 12345
        _instance_socket.bind(('127.0.0.1', 12345))
        _instance_socket.listen(1)
        return False
    except socket.error:
        # Port is already in use, another instance is running
        _instance_socket = None
        return True

def main():
    """Main function to run the GUI application."""
    # Check if another instance is already running
    if is_already_running():
        messagebox.showinfo("Facebook Deactivator", "An instance of Facebook Deactivator is already running.")
        sys.exit(0)
        
    # Check if the deactivation script exists
    if not os.path.exists("deactivate_facebook.py"):
        print("Warning: deactivate_facebook.py not found in the current directory.")
    
    # Create and run the GUI
    root = tk.Tk()
    app = FacebookDeactivatorGUI(root)
    
    # Add a handler to clean up when the application closes
    def on_closing():
        global _instance_socket
        # Close the socket if it exists
        if _instance_socket:
            _instance_socket.close()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()