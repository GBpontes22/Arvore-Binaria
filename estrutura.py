import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.widgets import Button, TextBox

# ============================================================
# --------------- LEITURA DO ARQUIVO -------------------------
# ============================================================

def ler_numeros_arquivo(caminho='numeros.txt'):
    try:
        with open(caminho, 'r', encoding='utf-8') as f:
            nums = [int(l.strip()) for l in f if l.strip()]
        return sorted(list(set(nums)))  # ordena e remove duplicados
    except FileNotFoundError:
        print("Arquivo 'numeros.txt' não encontrado!")
        return []
    except:
        print("Erro ao ler o arquivo!")
        return []

lista_atual = ler_numeros_arquivo()

# ============================================================
# --------------- FUNÇÃO DE BUSCA BINÁRIA --------------------
# ============================================================

def busca_binaria(vetor, item, inicio=0, fim=None):
    if fim is None:
        fim = len(vetor) - 1
    if inicio > fim:
        return None
    
    meio = (inicio + fim) // 2

    if vetor[meio] == item:
        return meio
    elif vetor[meio] < item:
        return busca_binaria(vetor, item, meio + 1, fim)
    else:
        return busca_binaria(vetor, item, inicio, meio - 1)

# ============================================================
# --------------- CRIAÇÃO DA ÁRVORE BALANCEADA ---------------
# ============================================================

def criar_arvore_balanceada(lista_ordenada):
    G = nx.DiGraph()
    if not lista_ordenada:
        return G, {}

    def adicionar_nos(sublista, x, y, largura):
        if not sublista:
            return None
        
        meio = len(sublista) // 2
        valor = sublista[meio]

        G.add_node(valor, pos=(x, y))

        esq = adicionar_nos(sublista[:meio], x - largura, y - 1, largura / 2)
        if esq is not None:
            G.add_edge(valor, esq)

        dir = adicionar_nos(sublista[meio+1:], x + largura, y - 1, largura / 2)
        if dir is not None:
            G.add_edge(valor, dir)

        return valor

    adicionar_nos(lista_ordenada, 0, 0, 10)
    pos = nx.get_node_attributes(G, 'pos')
    return G, pos

# ============================================================
# -------------------- INTERFACE GRÁFICA ----------------------
# ============================================================

fig, ax = plt.subplots(figsize=(10, 7))
plt.subplots_adjust(bottom=0.25)
ax.axis('off')

def atualizar_plot(destaque=None):
    lista_atual.sort()

    ax.clear()
    ax.set_title(f"Árvore Binária Balanceada (Arquivo: {len(lista_atual)} números)")
    G, pos = criar_arvore_balanceada(lista_atual)

    if G.number_of_nodes() > 0:
        cores = ["#33FF3A" if n == destaque else "#C70101" for n in G.nodes()]
        nx.draw(G, pos, with_labels=True, ax=ax, node_size=800,
                node_color=cores, font_weight='bold', arrows=True)
    else:
        ax.text(0.5, 0.5, "Árvore Vazia", ha='center', transform=ax.transAxes)

    ax.axis('off')
    plt.draw()

# ============================================================
# ---------------------- EVENTOS ------------------------------
# ============================================================

def evento_refresh(event):
    global lista_atual
    lista_atual = ler_numeros_arquivo()  # ← RELÊ O ARQUIVO
    atualizar_plot()
    print("Lista recarregada do arquivo:", lista_atual)

def evento_inserir(event):
    global lista_atual
    try:
        val = int(text_box_operacao.text)
        if val not in lista_atual:
            lista_atual.append(val)
            atualizar_plot(destaque=val)
            print(f"Inserido: {val}")
        else:
            print("Número já existe.")
    except:
        print("Digite um número válido.")

def evento_encontrar(event):
    try:
        val = int(text_box_operacao.text)
        idx = busca_binaria(lista_atual, val)
        if idx is not None:
            print(f"Encontrado '{val}' no índice {idx}")
            atualizar_plot(destaque=val)
        else:
            print("Não encontrado.")
            atualizar_plot()
    except:
        print("Número inválido.")

def evento_excluir(event):
    global lista_atual
    try:
        val = int(text_box_operacao.text)
        idx = busca_binaria(lista_atual, val)
        if idx is not None:
            lista_atual.pop(idx)
            atualizar_plot()
            print(f"Excluído: {val}")
        else:
            print("Número não existe.")
    except:
        print("Erro.")

# ============================================================
# ---------------------- BOTÕES ------------------------------
# ============================================================

axbox_operacao = plt.axes([0.15, 0.05, 0.2, 0.05])
text_box_operacao = TextBox(axbox_operacao, 'Número:', initial="")

btn_ins = Button(plt.axes([0.4, 0.05, 0.15, 0.05]), 'Inserir')
btn_ins.on_clicked(evento_inserir)

btn_busca = Button(plt.axes([0.56, 0.05, 0.15, 0.05]), 'Buscar')
btn_busca.on_clicked(evento_encontrar)

btn_exc = Button(plt.axes([0.72, 0.05, 0.15, 0.05]), 'Excluir')
btn_exc.on_clicked(evento_excluir)

btn_reload = Button(plt.axes([0.72, 0.15, 0.15, 0.05]), 'Recarregar Arquivo')
btn_reload.on_clicked(evento_refresh)

# Inicializa a árvore
atualizar_plot()

plt.show()

