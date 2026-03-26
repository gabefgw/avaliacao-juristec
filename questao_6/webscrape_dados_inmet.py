from datetime import datetime
import re
import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoAlertPresentException

# O Selenium pode lançar um erro de "has no attribute 'close'" em Python 3.14 devido a mudanças na biblioteca urllib3.
# Este patch contorna o problema ignorando erros ao fechar conexões HTTP.
if sys.version_info >= (3, 14):
    import urllib3.connection
    original_close = urllib3.connection.HTTPConnection.close

    def patched_close(self):
        try:
            original_close(self)
        except (AttributeError, TypeError):
            pass

    urllib3.connection.HTTPConnection.close = patched_close

# Função para fechar alerta de erro que pode aparecer ao carregar a página do INMET
def fechar_alerta_de_erro_ao_carregar_avisos(driver):
    try:
        WebDriverWait(driver, 3).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()
    except NoAlertPresentException:
        pass
    except:
        pass


def get_inmet_temp_umidade(city_name: str, state_uf: str):
    options = webdriver.ChromeOptions()

    # Configurações para rodar em modo headless e otimizar a performance 
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1200,800")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    options.add_argument("--blink-settings=imagesEnabled=false")

    # Inicializa o driver do Chrome
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://portal.inmet.gov.br/")
        fechar_alerta_de_erro_ao_carregar_avisos(driver)

        #  busca cidade
        search = wait.until(EC.element_to_be_clickable((By.ID, "search")))
        search.clear()
        search.send_keys(city_name)
        
        # espera as sugestões aparecerem no dropdown
        suggestions = wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//ul[contains(@class,'ui-autocomplete')]//li")
            )
        )

        # escolhe a correta pela UF
        selected = False
        for item in suggestions:
            text = item.text.upper()
            if state_uf.upper() in text:
                item.click()
                selected = True
                break

        if not selected:
            raise ValueError(f"Cidade '{city_name}/{state_uf}' não encontrada")

        # fecha possíveis alertas de erro novamente
        fechar_alerta_de_erro_ao_carregar_avisos(driver)

        # espera o corpo da página carregar para garantir que os dados estejam presentes
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        page = driver.page_source

        # Temperatura
        match_temp = re.search(r'title="Temperatura".*?(\d+(?:,\d+)?)ºC', page, re.DOTALL)
        if not match_temp:
            # Às vezes o site retorna "NaN" ou outro valor inesperado
            raise ValueError("Não foi possível extrair temperatura") 
        temp = float(match_temp.group(1).replace(",", "."))
    
        # Umidade
        match_umid = re.search(r'title="Umidade".*?(\d+(?:,\d+)?)\s*%', page, re.DOTALL)
        if not match_umid:
            # Às vezes o site retorna "NaN" ou outro valor inesperado
            raise ValueError("Não foi possível extrair umidade")
        
        # Converte para float primeiro para lidar com vírgulas
        umid = int(float(match_umid.group(1).replace(",", ".")))

        # 1. Obtém o horário atual no formato HH:MM
        hora_atual = datetime.now().strftime("%H:%M")

        # 2. Retorna o dicionário conforme solicitado
        return {hora_atual: (temp, umid)}

    finally:
        driver.quit()