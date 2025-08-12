from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from funcoes import * 
import time

mensagem = texto()
lista = 'contatos.txt'  # Lista com números no formato internacional
contato = carregar_lista(lista)

driver = webdriver.Chrome()
driver.get("https://web.whatsapp.com/")
print("Escaneie o QR Code no WhatsApp Web...")

# Aguarda o WhatsApp Web carregar
input("Pressione Enter depois de escanear o QR Code e carregar o WhatsApp completamente...")

for numero in contato:
    numero = numero.strip().replace(" ", "").replace("+", "")
    if not numero.isdigit():
        print(f"⚠️ Número inválido: {numero}")
        continue

    link = f"https://web.whatsapp.com/send?phone={numero}&text={mensagem}"
    driver.get(link)

    try:
        # Espera o carregamento da conversa ou erro
        WebDriverWait(driver, 15).until(
            lambda d: d.find_elements(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]') or
                      d.find_elements(By.XPATH, '//div[contains(text(),"número de telefone não está no WhatsApp")]')
        )

        # Verifica se houve erro
        erro = driver.find_elements(By.XPATH, '//div[contains(text(),"número de telefone não está no WhatsApp")]')
        if erro:
            print(f"Número sem WhatsApp: {numero}")
            continue

        # Se não houve erro, envia a mensagem
        caixa_mensagem = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
        time.sleep(1)
        caixa_mensagem.send_keys(Keys.ENTER)
        print(f"Mensagem enviada para: {numero}")

    except Exception as e:
        print(f"Erro inesperado com {numero}: {e}")
    
    time.sleep(3)

driver.quit()
