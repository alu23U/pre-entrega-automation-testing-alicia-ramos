# const res = await fetch(
# "https://reqres.in/api/collections/products/records?project_id=60016",
# { headers: { "x-api-key": "pro_a330f9d2d0ec852d2a97e3b8ac5db328e1998fd07dc013bce1581e790d161dc1" } }
#);
#const data = await res.json(); 
#const data = await res.json();

import requests
from pytest_check import check
 
def test_obtener_usuario():
    url = "https://reqres.in/api/users/2"
    
    header = {
        "x-api-key": "pro_a330f9d2d0ec852d2a97e3b8ac5db328e1998fd07dc013bce1581e790d161dc1" 
    }       
    response = requests.get(url,headers=header)
    
    
    # NIVEL 1: STATUS CODE
    codigo = response.status_code
    assert codigo == 200
    #data = response.json()
    #print(data)
    
    #NIVEL 2: HEADERS
    assert "application/json" in response.headers["Content-Type"]
    
    # NIVEL 3: ESTRUCTURA
    data = response.json()
    
    #print(data)
    assert isinstance (data,dict) # validar que el contenido sea un diccionario
    assert "data" in data 
    assert isinstance(data["data"],dict)
    assert "id" in data["data"]   
    assert "email" in data["data"] 
    assert "first_name" in data["data"] 
    assert "last_name" in data["data"] 
    
    #NIVEL 4: CONTENIDO
    
    assert data["data"]["id"] == 2
    assert data["data"]["email"] == "janet.weaver@reqres.in"
   
    #NIVEL 5: tIEMPO DE RESPUESTA
    assert response.elapsed.total_seconds() < 2
    
def test_crear_usuario():
    url = "https://reqres.in/api/users/"
        
    header = {
            "x-api-key": "pro_a330f9d2d0ec852d2a97e3b8ac5db328e1998fd07dc013bce1581e790d161dc1" 
        }      
    
    usuario = { 
        "email":"jose.montezuma@bue.edu.ar", 
        "first_name":"jose",
        "last_name":"Montezuma",
        "job":"Instructor"     
        
    }
    response = requests.post(url,headers=header,json=usuario)
    print(response.json())
    
    #NIVEL 1
    assert response.status_code ==201
    
    #NIVEL 2
    assert "application/json" in response.headers["Content-Type"]
    
    #NIVEL3
    data= response.json()
    check.is_in("email",data)
    #assert "email" in data
    check.is_in("first_name",data)
    #assert "first_name" in data
    check.is_in("last_name",data)
    #ssert "last_name" in data
    check.is_in("id",data)
    #assert "id" in data
    
    #NIVEL 4
    check.equal(data["email"],usuario["email"] )#assert data["email"]== usuario["email"]
    check.equal(data["first_name"], usuario["first_name"])  #assert data["first_name"]== usuario["first_name"]
    
    #NIVEL 5
    assert response.elapsed.total_seconds() <  2

def test_eliminar_usuario():
    response = requests.delete("https://reqres.in/api/users/2", headers={"x-api-key": "reqres-free-v1"})
    check.equal(response.status_code, 204)
    
""" 
{
    "data":{
    "id":2,
    "email":"jose.montezuma@bue.edu.ar",
    "nombre":"jose",
    "apellido":"Montezuma"
    },
    "support":{}
        
}
"""    