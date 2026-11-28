from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Banco de dados simulado em memória expandido com novas categorias e tecidos
ROUPAS = [
    {
        "id": 1,
        "nome": "Jaqueta Oversized Denim",
        "categoria": "Jaquetas",
        "modelo": "Oversized / Streetwear",
        "tecido": "100% Algodão Denim (Jeans pesado)",
        "cor": "Azul Vintage Desbotado",
        "fabricacao": "15/08/2025",
        "marca": "Urban Threads",
        "preco": "R$ 349,90",
        "imagem": "https://images.unsplash.com/photo-1543076447-215ad9ba6923?auto=format&fit=crop&w=600&q=80",
    },
    {
        "id": 2,
        "nome": "Camisa de Linho Minimalista",
        "categoria": "Camisas",
        "modelo": "Slim Fit Casual",
        "tecido": "70% Linho, 30% Algodão",
        "cor": "Azul Claro",
        "fabricacao": "10/01/2026",
        "marca": "Aura Basics",
        "preco": "R$ 189,90",
        "imagem": "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?auto=format&fit=crop&w=600&q=80",
    },
    {
        "id": 3,
        "nome": "Calça Alfaiataria Pleated",
        "categoria": "Calças",
        "modelo": "Wide Leg com Pregas",
        "tecido": "Crepe de Alfaiataria (Poliéster e Elastano)",
        "cor": "Rosa Salmão",
        "fabricacao": "02/11/2025",
        "marca": "Nômade Atelier",
        "preco": "R$ 279,90",
        "imagem": "https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?auto=format&fit=crop&w=600&q=80",
    },
    {
        "id": 4,
        "nome": "Tricô Conforto Essencial",
        "categoria": "Malhas",
        "modelo": "Regular Fit Careca",
        "tecido": "Fio Acrílico Premium e Lã",
        "cor": "Branco",
        "fabricacao": "20/03/2026",
        "marca": "Knit & Co.",
        "preco": "R$ 229,90",
        "imagem": "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?auto=format&fit=crop&w=600&q=80",
    },
    {
        "id": 5,
        "nome": "Blazer Estruturado Elegance",
        "categoria": "Alfaiataria",
        "modelo": "Single-Breasted / Boyfriend",
        "tecido": "Sarja Alfaiatada com Viscose",
        "cor": "Marrom",
        "fabricacao": "05/02/2026",
        "marca": "Nômade Atelier",
        "preco": "R$ 459,90",
        "imagem": "https://plus.unsplash.com/premium_photo-1673757121315-e7f427f1d378?q=80&w=687&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",
    },
    {
        "id": 6,
        "nome": "Sobretudo Clássico Inverno",
        "categoria": "Inverno",
        "modelo": "Long Trench Coat",
        "tecido": "Casimira de Lã Batida (Mix Poliéster/Lã)",
        "cor": "Marrom Acinzentado",
        "fabricacao": "12/04/2026",
        "marca": "Nordic Wear",
        "preco": "R$ 690,00",
        "imagem": "https://images.unsplash.com/photo-1740418538581-c1f4c0c8b6af?q=80&w=687&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",
    },
    {
        "id": 7,
        "nome": "Conjunto Moletom Heavyweight",
        "categoria": "Streetwear",
        "modelo": "Hoodie & Sweatpants Minimalista",
        "tecido": "Moletom Felpado 3 Cabos (100% Algodão Orgânico)",
        "cor": "Vermelho",
        "fabricacao": "18/02/2026",
        "marca": "Urban Threads",
        "preco": "R$ 399,90",
        "imagem": "https://images.unsplash.com/photo-1779675790062-382b04e784b5?q=80&w=687&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",
    },
    {
        "id": 8,
        "nome": "Vestido Midi Fluido com Renda",
        "categoria": "Vestidos",
        "modelo": "Slip Dress Com Alças Rendadas",
        "tecido": "Seda Sintética (Satin Charmeuse) e Algodão",
        "cor": "Verde Esmeralda",
        "fabricacao": "25/03/2026",
        "marca": "Aura Basics",
        "preco": "R$ 319,90",
        "imagem": "https://plus.unsplash.com/premium_photo-1740017729287-b677d8f8b9bb?q=80&w=735&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",
    }
]


# READ: Exibir portfólio público
@app.route("/")
def index():
    return render_template("index.html", roupas=ROUPAS)


# READ: Painel de Administração do CRUD
@app.route("/admin")
def admin():
    return render_template("admin.html", roupas=ROUPAS)


# CREATE: Formulário e adição de nova roupa
@app.route("/admin/novo", methods=["GET", "POST"])
def criar_roupa():
    if request.method == "POST":
        novo_id = max([r["id"] for r in ROUPAS], default=0) + 1
        nova_roupa = {
            "id": novo_id,
            "nome": request.form["nome"],
            "categoria": request.form["categoria"],
            "modelo": request.form["modelo"],
            "tecido": request.form["tecido"],
            "cor": request.form["cor"],
            "fabricacao": request.form["fabricacao"],
            "marca": request.form["marca"],
            "preco": request.form["preco"],
            "imagem": request.form["imagem"],
        }
        ROUPAS.append(nova_roupa)
        return redirect(url_for("admin"))
    return render_template("form.html", acao="Criar Nova Roupa", roupa=None)


# UPDATE: Formulário e edição de roupa existente
@app.route("/admin/editar/<int:id>", methods=["GET", "POST"])
def editar_roupa(id):
    roupa = next((r for r in ROUPAS if r["id"] == id), None)
    if not roupa:
        return redirect(url_for("admin"))

    if request.method == "POST":
        roupa["nome"] = request.form["nome"]
        roupa["categoria"] = request.form["categoria"]
        roupa["modelo"] = request.form["modelo"]
        roupa["tecido"] = request.form["tecido"]
        roupa["cor"] = request.form["cor"]
        roupa["fabricacao"] = request.form["fabricacao"]
        roupa["marca"] = request.form["marca"]
        roupa["preco"] = request.form["preco"]
        roupa["imagem"] = request.form["imagem"]
        return redirect(url_for("admin"))

    return render_template("form.html", acao="Editar Roupa", roupa=roupa)


# DELETE: Remover roupa
@app.route("/admin/deletar/<int:id>", methods=["POST"])
def deletar_roupa(id):
    global ROUPAS
    ROUPAS = [r for r in ROUPAS if r["id"] != id]
    return redirect(url_for("admin"))


if __name__ == "__main__":
    app.run(debug=True)