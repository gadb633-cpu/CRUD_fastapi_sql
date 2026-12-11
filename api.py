from DAL import sql_query,select_query
from typing import Union,Literal
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field,PositiveInt,NonNegativeInt
import json

app = FastAPI()

class Product(BaseModel):
    name:str = Field(min_length=2)
    description:str =Field(min_length=1)
    price:PositiveInt
    quantity:NonNegativeInt
    category:str=Field(min_length=1)

class Put(BaseModel):
    type_field: Literal["name", "price", "description", "stock"]
    value: Union[int,str]
    
@app.get("/products")
def get_products():
    products= select_query("SELECT * FROM products;",commit=False)
    return products

@app.get("/products{id}")
def get_product_by_id(id:int):
    product = select_query("SELECT * FROM products WHERE id=%s;",(id,),commit=False)
    return product

@app.post("/products")
def add_product(product:Product):
    new_product=sql_query("INSERT INTO products (name,description,price,quantity,category) VALUES(%s,%s,%s,%s,%s);",(product.name,product.description,product.price,product.quantity,product.category))
    return (f"Added successfully !!!, id: {new_product}")

@app.put("/products/{id}")
def update_product(id:int,items:Put):
    update_p=sql_query(f"UPDATE products SET {items.type_field} = %s WHERE id=%s;",(items.value,id))
    return (f"Update successfully !!!, id: {update_p}")

@app.delete("/products/{id}")
def delete_product(id:int):
    delete_p = sql_query("DELETE FROM products WHERE id=%s;",(id,))
    return (f"delete successfully !!!, id: {delete_p}")