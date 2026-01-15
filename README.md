# 🚗 API Revenda de Veículos

API REST desenvolvida em **FastAPI** para gerenciamento de veículos de uma revendedora de seminovos.  
O projeto utiliza **PostgreSQL** como banco de dados, rodando em **Docker**, seguindo boas práticas de organização e desenvolvimento backend.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.13**
- **FastAPI**
- **SQLAlchemy**
- **PostgreSQL**
- **Docker & Docker Compose**
- **Uvicorn**
- **Pydantic**
- **Git & GitHub**

---

## 📁 Estrutura do Projeto

```text
api-revenda-veiculos/
│
├── app/
│   ├── main.py
│   ├── database/
│   │   └── connection.py
│   ├── models/
│   │   └── vehicle.py
│   ├── schemas/
│   │   └── vehicle.py
│   └── routes/
│       └── vehicles.py
│
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Como Executar o Projeto
### Pré-requisitos

- **Python 3.10+**
- **Docker e Docker Compose**
- **Git**

## 1️⃣ Clonar o repositório
```bash
git clone https://github.com/johnsouto/api-revenda-veiculos.git
cd api-revenda-veiculos
```
## 2️⃣ Criar e ativar o ambiente virtual
```bash
python -m venv venv
```
### Windows:
```bash
venv\Scripts\activate
```
## 3️⃣ Instalar as dependências
```bash
pip install -r requirements.txt
```
## 4️⃣ Subir o banco de dados com Docker
```bash
docker-compose up -d
```
### O PostgreSQL ficará disponível na porta 5432.
## 5️⃣ Executar a API
```bash
uvicorn app.main:app --reload
```
### A API estará disponível em:
http://127.0.0.1:8000/
Swagger: http://127.0.0.1:8000/docs

## 📌 Endpoints Disponíveis
## ➕ Cadastrar Veículo
### POST /vehicles
```json
{
  "marca": "Toyota",
  "modelo": "Corolla",
  "ano": 2022,
  "preco": 98000
}
```
## 📋 Listar Veículos
### GET /vehicles

## 🧠 Conceitos Aplicados

- **Arquitetura REST**
- **Separação por camadas (routes, models, schemas)**
- **ORM com SQLAlchemy**
- **Documentação automática com Swagger**
- **Persistência de dados com PostgreSQL**
- **Conteinerização com Docker**
- **Versionamento com Git**

## 🚀 Próximas Melhorias

- **Paginação e filtros**
- **Autenticação com JWT**
- **Testes automatizados**
- **Deploy em ambiente cloud (AWS)**

## 👤 Autor

Projeto desenvolvido por **João Souto**
📌 Em busca da primeira oportunidade como **Desenvolvedor Backend Júnior**
