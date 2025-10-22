# -*- coding: utf-8 -*-
"""
Created on Wed Oct 15 12:03:33 2025

@author:Alyamama 
"""
from fastapi import FastAPI ,HTTPException
application=FastAPI()
@application.post("/Add/")
def add(a,b):
    if not isinstance(a,(int, float)) or not isinstance(b,(int, float)):
     raise HTTPException(status_code=400, detail="Error :you should enter numbers'")   
    return a+b
@application.post("/subtract/")
def subtract(a,b):
    if not isinstance(a,(int, float)) or not isinstance(b,(int, float)):
     raise HTTPException(status_code=400, detail="Error :you should enter numbers'")
    return a-b 
@application.post("/multiply/")
def multiply(a,b):
    if not isinstance(a,(int, float)) or not isinstance(b,(int, float)):
     raise HTTPException(status_code=400, detail="Error :you should enter numbers'")
    return a*b
@application.post("/divide/")
def divide(a,b):
    if not isinstance(a,(int, float)) or not isinstance(b,(int, float)):
     raise HTTPException(status_code=400, detail="Error :you should enter numbers'")
    if b ==0:
      raise HTTPException(status_code=400,detail='Error : devision by zero')
    return a/b 
@application.get("/help/")
def help():
    return {"message": "Available routes: /add, /subtract, /multiply, /divide"}