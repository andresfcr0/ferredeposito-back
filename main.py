from fastapi import FastAPI
from database import init_db
import crud
import schemas
from fastapi.staticfiles import StaticFiles


app = FastAPI()


# inicializar DB
init_db()

# ========================
# PRODUCTOS
# ========================

@app.post("/products")
def create_product(product: schemas.ProductCreate):
    crud.create_product(product)
    return {"success": True, "message": "Producto creado"}

@app.get("/products")
def list_products(search: str = ""):
    if search:
        return crud.get_product(search=search)
    return crud.list_products()

@app.delete("/products")
def delete_product(product: schemas.ProductDelete):
    return crud.delete_product(search=product.id)


@app.post("/clients")
def create_client(client: schemas.ClientCreate):
    crud.create_client(client)
    return {"success": True, "message": "Cliente creado"}

@app.get("/clients")
def list_clients(search: str = "", id: int | None = None):
    if search:
        return crud.get_client_by_name(search=search)
    if id is not None:
        return crud.get_client_by_document_number(id=id)
    return crud.list_clients()

# ========================
# VENTAS
# ========================

@app.post("/sales")
def create_sale(sale: schemas.SaleCreate):
    crud.create_sale(sale)
    return {"success": True, "message": "Venta realizada correctamente"}



@app.get("/analitics")
def dashboard():
    return crud.analitics()