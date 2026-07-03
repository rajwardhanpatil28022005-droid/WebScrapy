import tkinter as tk
from tkinter import ttk, messagebox
import threading


BG_DARK = "#1e1e2e"
BG_CARD = "#282a3a"
ACCENT = "#7c5cff"
ACCENT_HOVER = "#9377ff"
TEXT_LIGHT = "#f2f2f7"
TEXT_MUTED = "#a0a0b2"
SUCCESS = "#4ade80"
ERROR = "#f87171"
FIELD_BG = "#32344a"


class ScraperApp(tk.Tk):
    def __init__(self, process_callback):
        super().__init__()
        self.process_callback = process_callback

        self.title("AI Smart Web Scraper")
        self.geometry("700x640")
        self.minsize(600, 560)
        self.configure(bg=BG_DARK)

        self._setup_styles()
        self._build_ui()


    def _setup_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure("TFrame", background=BG_DARK)
        style.configure("Card.TFrame", background=BG_CARD)

        style.configure(
            "Header.TLabel",
            background=BG_DARK,
            foreground=TEXT_LIGHT,
            font=("Segoe UI", 18, "bold"),
        )
        style.configure(
            "Sub.TLabel",
            background=BG_DARK,
            foreground=TEXT_MUTED,
            font=("Segoe UI", 10),
        )
        style.configure(
            "FieldLabel.TLabel",
            background=BG_CARD,
            foreground=TEXT_LIGHT,
            font=("Segoe UI", 10, "bold"),
        )
        style.configure(
            "Status.TLabel",
            background=BG_DARK,
            foreground=TEXT_MUTED,
            font=("Segoe UI", 9),
        )

        style.configure(
            "TEntry",
            fieldbackground=FIELD_BG,
            background=FIELD_BG,
            foreground=TEXT_LIGHT,
            insertcolor=TEXT_LIGHT,
            bordercolor=FIELD_BG,
            lightcolor=FIELD_BG,
            darkcolor=FIELD_BG,
            padding=8,
            relief="flat",
        )
        style.map("TEntry", bordercolor=[("focus", ACCENT)])

        style.configure(
            "Accent.TButton",
            background=ACCENT,
            foreground="white",
            font=("Segoe UI", 11, "bold"),
            padding=(14, 10),
            borderwidth=0,
            relief="flat",
        )
        style.map(
            "Accent.TButton",
            background=[("active", ACCENT_HOVER), ("disabled", "#555770")],
        )

        style.configure(
            "Secondary.TButton",
            background=FIELD_BG,
            foreground=TEXT_LIGHT,
            font=("Segoe UI", 9),
            padding=(10, 6),
            borderwidth=0,
        )
        style.map("Secondary.TButton", background=[("active", "#3d3f58")])

        style.configure(
            "TProgressbar",
            troughcolor=BG_CARD,
            background=ACCENT,
            bordercolor=BG_CARD,
            lightcolor=ACCENT,
            darkcolor=ACCENT,
            thickness=6,
        )


    def _build_ui(self):

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", padx=24, pady=(20, 10))

        ttk.Label(header, text="🕸️ AI Smart Web Scraper", style="Header.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="Extract exactly what you need from any page, filtered semantically by AI.",
            style="Sub.TLabel",
        ).pack(anchor="w", pady=(2, 0))


        card = ttk.Frame(self, style="Card.TFrame")
        card.pack(fill="x", padx=24, pady=10)
        card_inner = ttk.Frame(card, style="Card.TFrame")
        card_inner.pack(fill="x", padx=18, pady=18)


        ttk.Label(card_inner, text="Target URL", style="FieldLabel.TLabel").pack(anchor="w")
        self.entry_url = ttk.Entry(card_inner, font=("Segoe UI", 10))
        self.entry_url.pack(fill="x", pady=(6, 14), ipady=3)
        self._add_placeholder(self.entry_url, "https://example.com/page-to-scrape")


        ttk.Label(
            card_inner, text="Semantic Filter / Target Data", style="FieldLabel.TLabel"
        ).pack(anchor="w")
        self.entry_query = ttk.Entry(card_inner, font=("Segoe UI", 10))
        self.entry_query.pack(fill="x", pady=(6, 4), ipady=3)
        self._add_placeholder(self.entry_query, "e.g. 'Sales figures for 2022'")


        action_row = ttk.Frame(self, style="TFrame")
        action_row.pack(fill="x", padx=24, pady=(6, 4))

        self.btn_run = ttk.Button(
            action_row,
            text="⚡ Scrape & Filter with AI",
            style="Accent.TButton",
            command=self._on_submit,
        )
        self.btn_run.pack(side="left")

        self.btn_clear = ttk.Button(
            action_row,
            text="Clear",
            style="Secondary.TButton",
            command=self._on_clear,
        )
        self.btn_clear.pack(side="left", padx=(10, 0))

        self.btn_copy = ttk.Button(
            action_row,
            text="📋 Copy Results",
            style="Secondary.TButton",
            command=self._on_copy,
        )
        self.btn_copy.pack(side="right")


        self.progress = ttk.Progressbar(self, mode="indeterminate", style="TProgressbar")


        output_label_row = ttk.Frame(self, style="TFrame")
        output_label_row.pack(fill="x", padx=24, pady=(16, 4))
        ttk.Label(output_label_row, text="Extracted Results", style="FieldLabel.TLabel",
                  background=BG_DARK).pack(side="left")

        output_frame = tk.Frame(self, bg=FIELD_BG, bd=0)
        output_frame.pack(fill="both", expand=True, padx=24, pady=(0, 10))

        self.txt_output = tk.Text(
            output_frame,
            wrap="word",
            bg=FIELD_BG,
            fg=TEXT_LIGHT,
            insertbackground=TEXT_LIGHT,
            font=("Consolas", 10),
            relief="flat",
            padx=12,
            pady=12,
            borderwidth=0,
        )
        scrollbar = ttk.Scrollbar(output_frame, orient="vertical", command=self.txt_output.yview)
        self.txt_output.configure(yscrollcommand=scrollbar.set)
        self.txt_output.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self._set_output_placeholder()


        status_bar = ttk.Frame(self, style="TFrame")
        status_bar.pack(fill="x", padx=24, pady=(0, 14))
        self.status_label = ttk.Label(status_bar, text="● Ready", style="Status.TLabel")
        self.status_label.pack(side="left")


    def _add_placeholder(self, entry, text):
        entry.insert(0, text)
        entry.configure(foreground=TEXT_MUTED)
        entry._placeholder = text
        entry._has_placeholder = True

        def on_focus_in(_):
            if entry._has_placeholder:
                entry.delete(0, tk.END)
                entry.configure(foreground=TEXT_LIGHT)
                entry._has_placeholder = False

        def on_focus_out(_):
            if not entry.get().strip():
                entry.insert(0, entry._placeholder)
                entry.configure(foreground=TEXT_MUTED)
                entry._has_placeholder = True

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

    def _get_real_value(self, entry):
        return "" if getattr(entry, "_has_placeholder", False) else entry.get().strip()

    def _set_output_placeholder(self):
        self.txt_output.delete("1.0", tk.END)
        self.txt_output.insert(tk.END, "Results will appear here once scraping completes...")
        self.txt_output.configure(fg=TEXT_MUTED)


    def _on_clear(self):
        self.entry_url.delete(0, tk.END)
        self._add_placeholder(self.entry_url, "https://example.com/page-to-scrape")
        self.entry_query.delete(0, tk.END)
        self._add_placeholder(self.entry_query, "e.g. 'Sales figures for 2022'")
        self._set_output_placeholder()
        self.status_label.configure(text="● Ready", foreground=TEXT_MUTED)

    def _on_copy(self):
        content = self.txt_output.get("1.0", tk.END).strip()
        if not content:
            return
        self.clipboard_clear()
        self.clipboard_append(content)
        self.status_label.configure(text="✓ Copied to clipboard", foreground=SUCCESS)

    def _on_submit(self):
        url = self._get_real_value(self.entry_url)
        query = self._get_real_value(self.entry_query)

        if not url or not query:
            messagebox.showwarning(
                "Missing Fields", "Please supply both a valid target URL and extraction target."
            )
            return

        self.btn_run.config(state="disabled", text="Scraping...")
        self.txt_output.configure(fg=TEXT_LIGHT)
        self.txt_output.delete("1.0", tk.END)
        self.txt_output.insert(
            tk.END, "Processing... this might take a few moments depending on local engine performance.\n"
        )

        self.progress.pack(fill="x", padx=24, pady=(0, 4))
        self.progress.start(12)
        self.status_label.configure(text="● Running...", foreground=ACCENT)
        self.update_idletasks()

        # Run the (potentially slow) callback off the UI thread so the window stays responsive
        thread = threading.Thread(target=self._run_callback, args=(url, query), daemon=True)
        thread.start()

    def _run_callback(self, url, query):
        try:
            self.process_callback(url, query)
            self.after(0, self._on_success)
        except Exception as exc:
            self.after(0, self._on_error, str(exc))

    def _on_success(self):
        self.progress.stop()
        self.progress.pack_forget()
        self.btn_run.config(state="normal", text="⚡ Scrape & Filter with AI")
        self.status_label.configure(text="✓ Done", foreground=SUCCESS)

    def _on_error(self, message):
        self.progress.stop()
        self.progress.pack_forget()
        self.btn_run.config(state="normal", text="⚡ Scrape & Filter with AI")
        self.status_label.configure(text="✕ Error", foreground=ERROR)
        messagebox.showerror("Scrape Failed", message)

    def display_results(self, result_text):
        self.txt_output.configure(fg=TEXT_LIGHT)
        self.txt_output.delete("1.0", tk.END)
        self.txt_output.insert(tk.END, result_text)


if __name__ == "__main__":
    def mock_process(url, query):
        import time

        time.sleep(1.5)
        app.display_results(
            f"Mock results for:\nURL: {url}\nQuery: {query}\n\n"
            "(Replace `process_callback` with your real scraping/AI logic.)"
        )

    app = ScraperApp(mock_process)
    app.mainloop()