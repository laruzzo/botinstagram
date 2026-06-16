
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time
import random

# Fiz algumas modificações


class InstagramBot:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        firefoxProfile = webdriver.FirefoxProfile()
        firefoxProfile.set_preference("intl.accept_languages", "pt,pt-BR")
        firefoxProfile.set_preference("dom.webnotifications.enabled", False)
        self.driver = webdriver.Firefox(
            firefox_profile=firefoxProfile, executable_path=r"C:\Python\geckodriver-v0.29.1-win64\geckodriver.exe")
        
        """ # Coloque o caminho para o seu geckodriver aqui, lembrando que você precisa instalar o firefox e geckodriver na versão mais atual """
        # Link download do geckodriver: https://github.com/mozilla/geckodriver/releases
        # Link download Firefox https://www.mozilla.org/pt-BR/firefox/new/

    def login(self):
        driver = self.driver
        driver.get("https://www.instagram.com")
        time.sleep (10)

        campo_usuario = driver.find_element_by_xpath("//input[@name='username']")
        campo_usuario.click
        campo_usuario.clear
        campo_usuario.send_keys(self.username)
        
        campo_senha = driver.find_element_by_xpath("//input[@name='password']")
        campo_senha.click
        campo_senha.clear
        campo_senha.send_keys(self.password)

        campo_senha.send_keys(Keys.RETURN)
        time.sleep(5)

        self.comente_nas_fotos_com_a_hashtag(
            "beerstagram"

            # cerveja 
            # beerstagram 
            # beer 
            # beerlover
            # cervejaartesanal 
            # craftbeerlover
            # craftbeer 
            # bier 
            # beergeek
            # cerveza 
            # bar 
            # instabeer 
            # beerporn
            # cervejagelada
            # everbrew
            # stonebrewing
            # dogfishhead
            # lagunitas

            
            #birra 
            #barbershop 
            #barba 
            #chopp 
            #barbearia 
            #heineken 
            
            #breja 
            
             
            #antarctica 
            #bebamenosbebamelhor 
            #brahma 
            #cheers 
             
            #biere 
            #riodejaneiro 
            #happyhour

            #cerveja
            #cervejaartesanal
            #ipa
            #westcoastipa
            #bebamenosbebamelhor
            #growler
            #cervejaemcasa
            #beerlover
            #beerhouse
            #beerstagram
            #craftnotcrap
            #craftbeerporn
            #craftbeerlover
            #craftbeergeek
            #juicyipa
            #neipa

            #fanaticbeer
            #everbrew
            #bebamenosbebamelhor
            #bebalocal
            #growler
            


        )  # Altere aqui para a hashtag que você deseja usar.

    @staticmethod
    def type_like_a_person(sentence, single_input_field):
        """ Este código irá basicamente permitir que você simule a digitação como uma pessoa """
        print("going to start typing message into message share text area")
        for letter in sentence:
            single_input_field.send_keys(letter)
            time.sleep(random.randint(1, 10) / 20)

    def comente_nas_fotos_com_a_hashtag(self, hashtag):
        links_de_posts = []
        driver = self.driver
        driver.get("https://www.instagram.com/explore/tags/" + hashtag + "/")
        time.sleep(5)
        for i in range(
            1, 4
        ):  # Altere o segundo valor aqui para que ele desça a quantidade de páginas que você quiser: quer que ele desça 5 páginas então você deve alterar de range(1,3) para range(1,5)
            driver.execute_script(
                "window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)
        hrefs = driver.find_elements_by_tag_name("a")
        pic_hrefs = [elem.get_attribute("href") for elem in hrefs]
        
        print(hashtag + " fotos: " + str(len(pic_hrefs)))
        for link in pic_hrefs:
            try:
                if link.index("/p/") != -1:
                    links_de_posts.append(link)
            except:
                pass

        for pic_href in links_de_posts:
            driver.get(pic_href)
            driver.execute_script(
                "window.scrollTo(0, document.body.scrollHeight);")
            try:
                comments = [
                    "Que foto massa!!😍😍😍",
                    "Cheers!!! 🍻🍻",
                    "Essa foto ficou show 👍👍👍👍👍👍", 
                    "Cerveja é vida!🍻🍻", 
                    "Viva a cerveja artesanal brasileira", 
                    "Bem agradável essa foto🍻🍻", 
                    "Bem agradável. Curti de mais 🍺🍺🍺", 
                    "Um brinde!", 
                    "Muito bacana", 
                    "Tooopp!!!😍😍😍", 
                    "Gostei👍👍" 
                    
                ]  # Remova esses comentários e insira os seus comentários aqui
                
                #curtir
                driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                try:
                    #driver.find_element_by_xpath("//button[@class='dCJp8 afkep']").click()
                    driver.find_element_by_class_name('//button[@class="dCJp8 afkep _0mzm-]"').click()
                    time.sleep(19)
                except Exception as e:
                    print(e)
                time.sleep(5)

                #comentar
                driver.find_element_by_class_name("Ypffh").click()
                comment_input_box = driver.find_element_by_class_name("Ypffh")
                time.sleep(random.randint(2, 5))
                self.type_like_a_person(
                    random.choice(comments), comment_input_box)
                time.sleep(random.randint(3, 5))
                driver.find_element_by_xpath(
                    "//button[contains(text(), 'Publicar')]"
                ).click()
                time.sleep(random.randint(20, 120)/5)
            except Exception as e:
                print(e)
                time.sleep(5)


# Entre com o usuário e senha aqui
jhonatanBot = InstagramBot("overturecervejaria", "Brutal@123")
jhonatanBot.login()
