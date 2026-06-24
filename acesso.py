from selenium import webdriver
from selenium.webdriver.common.by import By
import pyautogui as gui
import time

driver = webdriver.Chrome()#liga o motor
driver.get("https://portalairminas.com.br/")#entra no link que vc dseja
driver.implicitly_wait(20)#todos os comandos esperam

usuario_alvo = ""#escreva seu e-mail de user
senha = ""#escreva sua senha user
    
# 2. Localiza os campos usando os XPaths exatos que você encontrou
campo_email = driver.find_element(By.XPATH, '//*[@id="lg-email"]')
campo_senha = driver.find_element(By.XPATH, '//*[@id="lg-senha"]')


campo_email.clear()
campo_email.send_keys(usuario_alvo)

campo_senha.clear()
campo_senha.send_keys(senha)
# simula pressionar Enter no campo de senha
campo_senha.submit()
gui.click(x=886,y=35)
time.sleep(3)