import tkinter as tk
from tkinter import messagebox, ttk
from abc import ABC, abstractmethod

class Categoria:
    def __init__(self, id_categoria: int, nome: str):
        self._id = id_categoria
        self._nome = nome

    def get_id(self):
        return self._id

    def set_id(self, novo_id: int):
        self._id = novo_id

    def get_nome(self):
        return self._nome

    def set_nome(self, novo_nome: str):
        self._nome = novo_nome
        
    def __str__(self):
        return f"{self._nome} (ID: {self._id})"

class Produto(ABC):
    def __init__(self, modelo: str, cor: str, preco: float, categoria: Categoria):
        self.modelo = modelo
        self.cor = cor
        self.preco = preco
        self.categoria = categoria

    def getInformacoes(self):
        return (f"Modelo: {self.modelo}\n"
                f"Cor: {self.cor}\n"
                f"Preço: R$ {self.preco:,.2f}\n"
                f"Categoria: {self.categoria.get_nome()}")

    @abstractmethod
    def cadastrar(self):
        pass

class Desktop(Produto):
    def __init__(self, modelo: str, cor: str, preco: float, categoria: Categoria, potencia_da_fonte: int):
        super().__init__(modelo, cor, preco, categoria)
        self._potenciaDaFonte = potencia_da_fonte

    def get_potencia_da_fonte(self):
        return self._potenciaDaFonte

    def set_potencia_da_fonte(self, nova_potencia: int):
        self._potenciaDaFonte = nova_potencia

    def getInformacoes(self):
        info_base = super().getInformacoes()
        return (f"*** CADASTRO DE DESKTOP ***\n"
                f"{info_base}\n"
                f"Potência da Fonte: {self._potenciaDaFonte}W")

    def cadastrar(self):
        return f"Desktop '{self.modelo}' cadastrado com sucesso!"

class Notebook(Produto):
    def __init__(self, modelo: str, cor: str, preco: float, categoria: Categoria, tempo_de_bateria: float):
        super().__init__(modelo, cor, preco, categoria)
        self.__tempoDeBateria = tempo_de_bateria

    def get_tempo_de_bateria(self):
        return self.__tempoDeBateria

    def set_tempo_de_bateria(self, novo_tempo: float):
        self.__tempoDeBateria = novo_tempo

    def getInformacoes(self):
        info_base = super().getInformacoes()
        return (f"*** CADASTRO DE NOTEBOOK ***\n"
                f"{info_base}\n"
                f"Tempo de Bateria: {self.__tempoDeBateria} horas")

    def cadastrar(self):
        return f"Notebook '{self.modelo}' cadastrado com sucesso!"

class AppCadastro:
    def __init__(self, master):
        self.master = master
        master.title("Cadastro de Produtos (Desktop/Notebook)")
        
        self.tipo_produto = tk.StringVar(master, value='Desktop')
        
        self.categorias = {
            "Escritório": Categoria(1, "Escritório"),
            "Gamer": Categoria(2, "Gamer"),
            "Desenvolvimento": Categoria(3, "Desenvolvimento")
        }
        self.categoria_selecionada = tk.StringVar(master, value="Escritório")

        self.setup_ui()
        self.produtos_cadastrados = []

    def setup_ui(self):
        main_frame = ttk.Frame(self.master, padding="10")
        main_frame.grid(row=0, column=0, sticky="nsew")

        ttk.Label(main_frame, text="Sistema de Cadastro de Produtos", font=("Helvetica", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

        ttk.Label(main_frame, text="Tipo de Produto:", font=("Helvetica", 10)).grid(row=1, column=0, sticky="w", pady=5)
        
        radio_frame = ttk.Frame(main_frame)
        radio_frame.grid(row=1, column=1, sticky="w", pady=5)
        
        rb_desktop = ttk.Radiobutton(radio_frame, text="Desktop", variable=self.tipo_produto, value="Desktop", command=self.toggle_campos)
        rb_desktop.pack(side="left", padx=10)
        
        rb_notebook = ttk.Radiobutton(radio_frame, text="Notebook", variable=self.tipo_produto, value="Notebook", command=self.toggle_campos)
        rb_notebook.pack(side="left", padx=10)

        self.entries = {}
        campos_comuns = ["Modelo", "Cor", "Preço (R$)", "Categoria"]
        for i, campo in enumerate(campos_comuns):
            row = i + 2
            ttk.Label(main_frame, text=f"{campo}:").grid(row=row, column=0, sticky="w", pady=5)
            
            if campo == "Categoria":
                self.combo_categoria = ttk.Combobox(main_frame, textvariable=self.categoria_selecionada, 
                                                    values=list(self.categorias.keys()), state="readonly")
                self.combo_categoria.grid(row=row, column=1, sticky="ew", padx=5)
            else:
                entry = ttk.Entry(main_frame, width=30)
                entry.grid(row=row, column=1, sticky="ew", padx=5)
                self.entries[campo] = entry
        
        self.label_especifico = ttk.Label(main_frame, text="Potência Fonte (W):")
        self.label_especifico.grid(row=6, column=0, sticky="w", pady=5)
        self.entry_especifico = ttk.Entry(main_frame, width=30)
        self.entry_especifico.grid(row=6, column=1, sticky="ew", padx=5)
        
        ttk.Button(main_frame, text="Cadastrar Produto", command=self.cadastrar_produto).grid(row=7, column=0, columnspan=2, pady=20)
        
        ttk.Label(main_frame, text="Produtos Cadastrados:", font=("Helvetica", 12)).grid(row=8, column=0, columnspan=2, pady=5)
        self.info_text = tk.Text(main_frame, height=10, width=50, state='disabled')
        self.info_text.grid(row=9, column=0, columnspan=2, padx=5, pady=5)
        
        self.toggle_campos()

    def toggle_campos(self):
        tipo = self.tipo_produto.get()
        if tipo == "Desktop":
            self.label_especifico.config(text="Potência Fonte (W):")
        else:
            self.label_especifico.config(text="Tempo Bateria (h):")

    def cadastrar_produto(self):
        try:
            modelo = self.entries["Modelo"].get()
            cor = self.entries["Cor"].get()
            preco = float(self.entries["Preço (R$)"].get().replace(',', '.'))
            categoria = self.categorias[self.categoria_selecionada.get()]
            
            valor_especifico = self.entry_especifico.get()
            
            if not modelo or not cor or not valor_especifico:
                raise ValueError("Todos os campos devem ser preenchidos.")

            tipo = self.tipo_produto.get()
            if tipo == "Desktop":
                potencia = int(valor_especifico)
                novo_produto = Desktop(modelo, cor, preco, categoria, potencia)
            else:
                tempo = float(valor_especifico.replace(',', '.'))
                novo_produto = Notebook(modelo, cor, preco, categoria, tempo)

            resultado_cadastro = novo_produto.cadastrar()
            self.produtos_cadastrados.append(novo_produto)
            
            messagebox.showinfo("Sucesso no Cadastro", resultado_cadastro)
            
            self.atualizar_visualizacao()

        except ValueError as e:
            messagebox.showerror("Erro de Validação", f"Dados inválidos: {e}")
        except Exception as e:
            messagebox.showerror("Erro Desconhecido", f"Ocorreu um erro: {e}")

    def atualizar_visualizacao(self):
        self.info_text.config(state='normal')
        self.info_text.delete(1.0, tk.END)
        
        if self.produtos_cadastrados:
            ultimo = self.produtos_cadastrados[-1]
            info = ultimo.getInformacoes()
            self.info_text.insert(tk.END, info)
        
        self.info_text.config(state='disabled')
        
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.entry_especifico.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = AppCadastro(root)
    root.mainloop()