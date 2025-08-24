import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import traceback
import os
IMP_ERR = []

def _imp(module_name):
    try:
        return __import__(module_name)
    except Exception as e:
        IMP_ERR.append(f"Could not import {module_name}: {e}")
        return None

data_generator = _imp("data_generator")
data_cleaning = _imp("data_cleaning") or _imp("data_cleaning")  
database = _imp("database")
analytics = _imp("analytics")
reporting = _imp("reporting")


class SalesGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Product Sales Intelligence System — GUI")
        self.geometry("860x620")

        self.products_df = None
        self.customers_df = None
        self.sales_df = None

        self.cleaned_products_df = None
        self.cleaned_customers_df = None
        self.cleaned_sales_df = None

        self.db_path = tk.StringVar(value=os.path.join("data", "sales.db"))
        self.report_path = tk.StringVar(value=os.path.join(os.getcwd(), "sales_report.xlsx"))
        
        self.n_products = tk.IntVar(value=50)
        self.n_customers = tk.IntVar(value=200)
        self.n_sales = tk.IntVar(value=1000)

        self._build_ui()

        
        if IMP_ERR:
            self.log("Some modules failed to import:\n" + "\n".join(IMP_ERR), "warn")

    #Ui Layout
    def _build_ui(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        #header
        header = ttk.Label(
            self,
            text="Product Sales Intelligence System",
            font=("Segoe UI", 18, "italic", "bold")
        )
        header.grid(row=0, column=0, sticky="w", padx=16, pady=(14, 6))

        sub = ttk.Label(
            self,
            text="GUI for data generation, cleaning, database load, analytics, and Excel report"
        )
        sub.grid(row=1, column=0, sticky="w", padx=16, pady=(0, 10))

        
        container = ttk.Frame(self)
        container.grid(row=2, column=0, sticky="nsew", padx=12, pady=8)
        container.columnconfigure(0, weight=1)
        container.columnconfigure(1, weight=1)

        
        controls = ttk.LabelFrame(container, text="Controls")
        controls.grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=0, ipady=6)
        for i in range(8):
            controls.rowconfigure(i, weight=0)
        controls.columnconfigure(1, weight=1)

        
        ttk.Label(controls, text="Products:").grid(row=0, column=0, sticky="e", padx=8, pady=6)
        ttk.Spinbox(
            controls,
            from_=1,
            to=100000,
            textvariable=self.n_products,
            width=10,
            command=lambda: self.n_products.set(self.n_products.get())
        ).grid(row=0, column=1, sticky="w", padx=8, pady=6)

        ttk.Label(controls, text="Customers:").grid(row=1, column=0, sticky="e", padx=8, pady=6)
        ttk.Spinbox(
            controls,
            from_=1,
            to=100000,
            textvariable=self.n_customers,
            width=10,
            command=lambda: self.n_customers.set(self.n_customers.get())
        ).grid(row=1, column=1, sticky="w", padx=8, pady=6)

        ttk.Label(controls, text="Sales:").grid(row=2, column=0, sticky="e", padx=8, pady=6)
        ttk.Spinbox(
            controls,
            from_=1,
            to=2_000_000,
            textvariable=self.n_sales,
            width=10,
            command=lambda: self.n_sales.set(self.n_sales.get())
        ).grid(row=2, column=1, sticky="w", padx=8, pady=6)

        
        ttk.Label(controls, text="SQLite DB Path:").grid(row=3, column=0, sticky="e", padx=8, pady=6)
        db_row = ttk.Frame(controls)
        db_row.grid(row=3, column=1, sticky="ew", padx=8, pady=6)
        db_row.columnconfigure(0, weight=1)
        ttk.Entry(db_row, textvariable=self.db_path).grid(row=0, column=0, sticky="ew")
        ttk.Button(db_row, text="Browse…", command=self.pick_db_path).grid(row=0, column=1, padx=(6, 0))

       
        ttk.Label(controls, text="Excel Report Path:").grid(row=4, column=0, sticky="e", padx=8, pady=6)
        rpt_row = ttk.Frame(controls)
        rpt_row.grid(row=4, column=1, sticky="ew", padx=8, pady=6)
        rpt_row.columnconfigure(0, weight=1)
        ttk.Entry(rpt_row, textvariable=self.report_path).grid(row=0, column=0, sticky="ew")
        ttk.Button(rpt_row, text="Browse…", command=self.pick_report_path).grid(row=0, column=1, padx=(6, 0))

        
        btns = ttk.Frame(controls)
        btns.grid(row=5, column=0, columnspan=2, sticky="ew", padx=8, pady=(10, 0))
        for i in range(2):
            btns.columnconfigure(i, weight=1)

        ttk.Button(btns, text="1) Generate Mock Data", command=self.on_generate).grid(row=0, column=0, sticky="ew", padx=(0, 6), pady=6,)
        ttk.Button(btns, text="2) Clean Data", command=self.on_clean).grid(row=0, column=1, sticky="ew", padx=(6, 0), pady=6)
        ttk.Button(btns, text="3) Create & Insert DB", command=self.on_db).grid(row=1, column=0, sticky="ew", padx=(0, 6), pady=6)
        ttk.Button(btns, text="4) Run Analytics (optional)", command=self.on_analytics).grid(row=1, column=1, sticky="ew", padx=(6, 0), pady=6)
        ttk.Button(btns, text="5) Generate Excel Report", style="Accent.TButton", command=self.on_report).grid(row=2, column=0, columnspan=2, sticky="ew", pady=(6, 0))

        ttk.Button(controls, text="Exit", command=self.destroy).grid(row=6, column=0, columnspan=2, sticky="ew", padx=8, pady=(14, 10))

        
        log_frame = ttk.LabelFrame(container, text="Activity Log")
        log_frame.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
        log_frame.rowconfigure(0, weight=1)
        log_frame.columnconfigure(0, weight=1)
        self.log_text = tk.Text(log_frame, wrap="word", height=20)
        self.log_text.grid(row=0, column=0, sticky="nsew")
        yscroll = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        yscroll.grid(row=0, column=1, sticky="ns")
        self.log_text["yscrollcommand"] = yscroll.set

        try:
            from tkinter import ttk as _ttk  # noqa
            style = ttk.Style(self)
            if "clam" in style.theme_names():
                style.theme_use("clam")
            style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"))
        except Exception:
            pass

    def log(self, msg: str, level: str = "info"):
        prefix = {"info": "[INFO] ", "ok": "[OK]   ", "warn": "[WARN] ", "err": "[ERR]  "}.get(level, "")
        self.log_text.insert("end", prefix + msg + "\n")
        self.log_text.see("end")
        self.update_idletasks()

    def pick_db_path(self):
        path = filedialog.asksaveasfilename(
            title="Choose SQLite DB path",
            initialfile=os.path.basename(self.db_path.get()),
            defaultextension=".db",
            filetypes=[("SQLite DB", "*.db"), ("All files", "*.*")]
        )
        if path:
            self.db_path.set(path)
            self.log(f"DB path set to: {path}")

    def pick_report_path(self):
        path = filedialog.asksaveasfilename(
            title="Choose Excel report path",
            initialfile=os.path.basename(self.report_path.get()),
            defaultextension=".xlsx",
            filetypes=[("Excel Workbook", "*.xlsx"), ("All files", "*.*")]
        )
        if path:
            self.report_path.set(path)
            self.log(f"Report path set to: {path}")

    def _guard(self, cond, msg):
        if not cond:
            messagebox.showwarning("Missing step", msg)
            self.log(msg, "warn")
            return False
        return True

    
    def on_generate(self):
        if not data_generator:
            self._missing_module("data_generator")
            return
        try:
            n_p = self.n_products.get()
            n_c = self.n_customers.get()
            n_s = self.n_sales.get()

            gp = getattr(data_generator, "generate_products", None)
            gc = getattr(data_generator, "generate_customers", None)
            gs = getattr(data_generator, "generate_sales", None)

            if not all([gp, gc, gs]):
                raise AttributeError("Expected generate_products, generate_customers, generate_sales in data_generator.py")

            self.products_df = gp(n=n_p) if "n" in gp.__code__.co_varnames else gp(n_p)
            self.customers_df = gc(n=n_c) if "n" in gc.__code__.co_varnames else gc(n_c)

            gs_params = gs.__code__.co_varnames
            if {"products_df", "customers_df", "n"} <= set(gs_params):
                self.sales_df = gs(products_df=self.products_df, customers_df=self.customers_df, n=n_s)
            elif {"products_df", "customers_df"} <= set(gs_params):
                self.sales_df = gs(self.products_df, self.customers_df)
            else:

                self.sales_df = gs(n=n_s) if "n" in gs_params else gs()

            
            p_shape = getattr(self.products_df, "shape", None)
            c_shape = getattr(self.customers_df, "shape", None)
            s_shape = getattr(self.sales_df, "shape", None)
            self.log(f"Generated: Products{p_shape}, Customers{c_shape}, Sales{s_shape}", "ok")

        
            self.cleaned_products_df = None
            self.cleaned_customers_df = None
            self.cleaned_sales_df = None

        except Exception as e:
            self._show_error("Data Generation Failed", e)

    def on_clean(self):
        if not data_cleaning:
            self._missing_module("data_cleaning")
            return
        if not self._guard(self.products_df is not None and self.customers_df is not None and self.sales_df is not None,
                           "Please generate data first."):
            return
        try:
            cp = getattr(data_cleaning, "clean_products", None)
            cc = getattr(data_cleaning, "clean_customers", None)
            cs = getattr(data_cleaning, "clean_sales", None)
            if not all([cp, cc, cs]):
                raise AttributeError("Expected clean_products, clean_customers, clean_sales in data_cleaning.py")

            self.cleaned_products_df = cp(self.products_df)
            self.cleaned_customers_df = cc(self.customers_df)
            self.cleaned_sales_df = cs(self.sales_df)

            p_shape = getattr(self.cleaned_products_df, "shape", None)
            c_shape = getattr(self.cleaned_customers_df, "shape", None)
            s_shape = getattr(self.cleaned_sales_df, "shape", None)
            self.log(f"Cleaned: Products{p_shape}, Customers{c_shape}, Sales{s_shape}", "ok")
        except Exception as e:
            self._show_error("Cleaning Failed", e)

    class SalesGUI(tk.Tk):

     def __init__(self):
        super().__init__()
        

    def on_db(self):   
        if not database:
            self._missing_module("database")
            return

        products = self.cleaned_products_df if self.cleaned_products_df is not None else self.products_df
        customers = self.cleaned_customers_df if self.cleaned_customers_df is not None else self.customers_df
        sales = self.cleaned_sales_df if self.cleaned_sales_df is not None else self.sales_df

        if not self._guard(all([products is not None, customers is not None, sales is not None]),
                           "Please generate (and optionally clean) data first."):
            return

        try:
            if os.path.dirname(self.db_path.get()):
                os.makedirs(os.path.dirname(self.db_path.get()), exist_ok=True)

            create_db = getattr(database, "create_and_insert_db", None)
            if not create_db:
                raise AttributeError("Expected create_and_insert_db(products_df, customers_df, sales_df) in database.py")

            create_db(products, customers, sales)

            self.log(f"Database created/updated at: {self.db_path.get()}", "ok")
        except Exception as e:
            self._show_error("DB Creation/Insert Failed", e)



    def on_analytics(self):
        if analytics is None:
            self.log("analytics.py not found; skipping analytics step (optional).", "warn")
            messagebox.showinfo("Analytics", "analytics.py not found; this step is optional.")
            return

        try:
            compute = getattr(analytics, "compute_summaries", None)
            if not compute:
                self.log("compute_summaries() not found in analytics.py; skipping.", "warn")
                messagebox.showinfo("Analytics", "compute_summaries() not found; skipping.")
                return

            db_path = self.db_path.get()
            result = compute(db_path) if "db_path" in compute.__code__.co_varnames else compute()

            keys = list(result.keys()) if isinstance(result, dict) else []
            self.log(f"Analytics computed: {', '.join(keys) if keys else 'OK'}", "ok")
            messagebox.showinfo("Analytics", "Analytics computed successfully.")
        except Exception as e:
            self._show_error("Analytics Failed", e)

    def on_report(self):
        if not reporting:
            self._missing_module("reporting")
            return
        try:
            gen = getattr(reporting, "generate_excel_report", None)
            if not gen:
                raise AttributeError("Expected generate_excel_report(db_path: str, output_path: str) in reporting.py")

            db_path = self.db_path.get()
            out_path = self.report_path.get()
            os.makedirs(os.path.dirname(out_path), exist_ok=True) if os.path.dirname(out_path) else None

            params = gen.__code__.co_varnames
            if {"db_path", "output_path"} <= set(params):
                gen(db_path=db_path, output_path=out_path)
            else:
                gen(db_path, out_path)

            self.log(f"Excel report generated: {out_path}", "ok")
            messagebox.showinfo("Report", f"Excel report created:\n{out_path}")
        except Exception as e:
            self._show_error("Report Generation Failed", e)

    def _missing_module(self, name):
        self.log(f"Missing module: {name}. Make sure {name}.py exists next to gui.py", "err")
        messagebox.showerror("Missing Module", f"Could not import {name}.py\nPlace it next to gui.py and try again.")

    def _show_error(self, title, exc):
        tb = traceback.format_exc(limit=5)
        self.log(f"{title}: {exc}\n{tb}", "err")
        messagebox.showerror(title, f"{exc}\n\nSee Activity Log for details.")


if __name__ == "__main__":
    app = SalesGUI()
    app.mainloop()
