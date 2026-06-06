import customtkinter as ctk

# Configurações globais de tema
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.title("Hospital Management System")
janela.geometry("900x550")
janela.resizable(False, False)


# -------------------------
# FUNÇÃO AUXILIAR: LIMPAR JANELA
# -------------------------
def limpar():
    for w in janela.winfo_children():
        w.destroy()


def load_users():
    users = {}
    try:
        with open("users.txt", "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    username, password = line.split(",")
                    users[username] = password
    except FileNotFoundError:
        print("users.txt não encontrado!")
    return users

# -------------------------
# TELA DE LOGIN
# -------------------------
def login_page():
    limpar()

    frame = ctk.CTkFrame(janela, width=360, height=420, corner_radius=16)
    frame.place(relx=0.5, rely=0.5, anchor="center")
    frame.pack_propagate(False)

    ctk.CTkLabel(
        frame, text="🏥 HMS Portal", font=("Segoe UI", 28, "bold")
    ).pack(pady=(40, 5))
    ctk.CTkLabel(
        frame,
        text="Sign in to your account",
        font=("Segoe UI", 13),
        text_color="gray",
    ).pack(pady=(0, 30))

    global user_entry, pass_entry, msg

    user_entry = ctk.CTkEntry(
        frame, placeholder_text="Username", width=260, height=40, corner_radius=8
    )
    user_entry.pack(pady=10)

    pass_entry = ctk.CTkEntry(
        frame,
        placeholder_text="Password",
        show="*",
        width=260,
        height=40,
        corner_radius=8,
    )
    pass_entry.pack(pady=10)

    msg = ctk.CTkLabel(frame, text="", font=("Segoe UI", 12))
    msg.pack(pady=5)

    ctk.CTkButton(
        frame,
        text="Login",
        command=check_login,
        width=260,
        height=40,
        corner_radius=8,
        font=("Segoe UI", 14, "bold"),
    ).pack(pady=(10, 20))


def check_login():
    users = load_users()

    username = user_entry.get()
    password = pass_entry.get()

    if username in users and users[username] == password:
        dashboard_page()
    else:
        msg.configure(text="Invalid username or password.", text_color="#ff4a4a")


# -------------------------
# DASHBOARD PRINCIPAL
# -------------------------
def dashboard_page():
    limpar()

    # SIDEBAR ESQUERDA
    sidebar = ctk.CTkFrame(janela, width=220, corner_radius=0, fg_color=("#ebebeb", "#1e1e1e"))
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    # ÁREA CENTRAL (Onde o conteúdo renderiza)
    main = ctk.CTkFrame(janela, corner_radius=12, fg_color=("#f5f5f5", "#121212"))
    main.pack(side="right", expand=True, fill="both", padx=15, pady=15)

    def clear_main():
        for w in main.winfo_children():
            w.destroy()

    # ---- VIEWS DO DASHBOARD ----
    
    def home():
        clear_main()

        # Cabeçalho da página
        ctk.CTkLabel(main, text="Dashboard Overview", font=("Segoe UI", 26, "bold")).pack(anchor="w", padx=30, pady=(25, 5))
        ctk.CTkLabel(main, text="Welcome back!", font=("Segoe UI", 14), text_color="gray").pack(anchor="w", padx=30, pady=(0, 20))

        # Container dos Cards
        box = ctk.CTkFrame(main, fg_color="transparent")
        box.pack(fill="x", padx=20, pady=10)

        # Configuração de grid nas colunas do container
        box.columnconfigure(0, weight=1)
        box.columnconfigure(1, weight=1)
        box.columnconfigure(2, weight=1)

        # Card 1: Patients
        c1 = ctk.CTkFrame(box, height=130, corner_radius=12, fg_color=("#ffffff", "#1e1e1e"), border_width=1, border_color=("#e0e0e0", "#2e2e2e"))
        c1.grid(row=0, column=0, padx=10, sticky="nsew")
        c1.pack_propagate(False)
        ctk.CTkLabel(c1, text="👥 Total Patients", font=("Segoe UI", 14, "bold"), text_color="gray").pack(pady=(20, 5))
        ctk.CTkLabel(c1, text="124", font=("Segoe UI", 32, "bold")).pack()

        # Card 2: Doctors
        c2 = ctk.CTkFrame(box, height=130, corner_radius=12, fg_color=("#ffffff", "#1e1e1e"), border_width=1, border_color=("#e0e0e0", "#2e2e2e"))
        c2.grid(row=0, column=1, padx=10, sticky="nsew")
        c2.pack_propagate(False)
        ctk.CTkLabel(c2, text="🩺 Active Doctors", font=("Segoe UI", 14, "bold"), text_color="gray").pack(pady=(20, 5))
        ctk.CTkLabel(c2, text="18", font=("Segoe UI", 32, "bold")).pack()

        # Card 3: Appointments
        c3 = ctk.CTkFrame(box, height=130, corner_radius=12, fg_color=("#ffffff", "#1e1e1e"), border_width=1, border_color=("#e0e0e0", "#2e2e2e"))
        c3.grid(row=0, column=2, padx=10, sticky="nsew")
        c3.pack_propagate(False)
        ctk.CTkLabel(c3, text="📅 Appointments", font=("Segoe UI", 14, "bold"), text_color="gray").pack(pady=(20, 5))
        ctk.CTkLabel(c3, text="32", font=("Segoe UI", 32, "bold")).pack()

    def simple_page(title, items_list, icon):
        clear_main()
        ctk.CTkLabel(main, text=f"{icon} {title}", font=("Segoe UI", 26, "bold")).pack(anchor="w", padx=30, pady=(25, 20))
        
        list_frame = ctk.CTkFrame(main, corner_radius=12, fg_color=("#ffffff", "#1e1e1e"), border_width=1, border_color=("#e0e0e0", "#2e2e2e"))
        list_frame.pack(fill="both", expand=True, padx=30, pady=(0, 30))
        
        for item in items_list:
            item_box = ctk.CTkFrame(list_frame, fg_color="transparent", height=45)
            item_box.pack(fill="x", padx=20, pady=5)
            item_box.pack_propagate(False)
            
            ctk.CTkLabel(item_box, text=item, font=("Segoe UI", 14)).pack(side="left", padx=10)
            
            line = ctk.CTkFrame(list_frame, height=1, fg_color=("#f0f0f0", "#2d2d2d"))
            line.pack(fill="x", padx=20)

    def patients():
        simple_page("Patients Registry", ["John Smith (ID: #4012)", "Emma Johnson (ID: #5519)", "Mike Brown (ID: #2104)"], "👥")

    def doctors():
        simple_page("Medical Staff", ["Dr. Smith - Cardiology", "Dr. Brown - Pediatrics", "Dra. Davis - Neurology"], "🩺")

    def appointments():
        simple_page("Today's Schedule", ["09:00 - John Smith (Check-up)", "10:30 - Emma Johnson (Consultation)", "14:00 - Mike Brown (Follow-up)"], "📅")

    def settings():
        clear_main()
        ctk.CTkLabel(main, text="⚙️ System Settings", font=("Segoe UI", 26, "bold")).pack(anchor="w", padx=30, pady=(25, 20))

        info_frame = ctk.CTkFrame(main, corner_radius=12, fg_color=("#ffffff", "#1e1e1e"))
        info_frame.pack(fill="x", padx=30, pady=10)

        ctk.CTkLabel(info_frame, text="Hospital Management System", font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=20, pady=(15, 2))
        ctk.CTkLabel(info_frame, text="Version 1.0 (Production Build)\nHackClub project\nDeveloped by Student", font=("Segoe UI", 13), text_color="gray", justify="left").pack(anchor="w", padx=20, pady=(0, 15))

        theme_frame = ctk.CTkFrame(main, corner_radius=12, fg_color=("#ffffff", "#1e1e1e"))
        theme_frame.pack(fill="x", padx=30, pady=10)
        
        ctk.CTkLabel(theme_frame, text="Interface Theme", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=20, pady=(15, 10))
        
        btn_box = ctk.CTkFrame(theme_frame, fg_color="transparent")
        btn_box.pack(anchor="w", padx=20, pady=(0, 15))

        ctk.CTkButton(btn_box, text="🌙 Dark Mode", width=120, height=35, corner_radius=6, command=lambda: ctk.set_appearance_mode("dark")).pack(side="left", padx=(0, 10))
        ctk.CTkButton(btn_box, text="☀️ Light Mode", width=120, height=35, corner_radius=6, fg_color="#7f8c8d", hover_color="#95a5a6", command=lambda: ctk.set_appearance_mode("light")).pack(side="left")

    def logout():
        login_page()


    # ---- CONSTRUÇÃO DA SIDEBAR ----
    ctk.CTkLabel(sidebar, text="🏥 HMS Pro", font=("Segoe UI", 22, "bold")).pack(pady=(30, 40))

    # Removido o 'padx' daqui para evitar o ValueError
    btn_kwargs = {
        "width": 190,
        "height": 40,
        "corner_radius": 8,
        "font": ("Segoe UI", 13, "bold"),
        "anchor": "w",
        "fg_color": "transparent",
        "text_color": ("#333333", "#cccccc"),
        "hover_color": ("#e0e0e0", "#2d2d2d")
    }

    # Passamos o padx diretamente no .pack() de cada botão do menu
    ctk.CTkButton(sidebar, text="📊  Dashboard", command=home, **btn_kwargs).pack(pady=5, padx=15)
    ctk.CTkButton(sidebar, text="👥  Patients", command=patients, **btn_kwargs).pack(pady=5, padx=15)
    ctk.CTkButton(sidebar, text="🩺  Doctors", command=doctors, **btn_kwargs).pack(pady=5, padx=15)
    ctk.CTkButton(sidebar, text="📅  Appointments", command=appointments, **btn_kwargs).pack(pady=5, padx=15)
    ctk.CTkButton(sidebar, text="⚙️  Settings", command=settings, **btn_kwargs).pack(pady=5, padx=15)

    ctk.CTkButton(
        sidebar,
        text="🚪  Logout",
        fg_color="#e74c3c",
        hover_color="#c0392b",
        text_color="white",
        width=190,
        height=40,
        corner_radius=8,
        font=("Segoe UI", 13, "bold"),
        anchor="w",
        command=logout,
    ).pack(side="bottom", pady=25, padx=15)

    home()


# -------------------------
# INICIALIZAÇÃO
# -------------------------
login_page()
janela.mainloop()
