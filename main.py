import tkinter 
from tkinter import *
from tkinter import ttk 

# importando Pillow
from PIL import Image, ImageTk

#importações
import requests
from datetime import datetime
import json
import pytz
import pycountry_convert as pc

### Cores ###

cor0 = "#444466"
cor1 = "#FFFFFF"
cor2 = "#6F9FBD"

fundo_dia = "#87CEEB"
fundo_noite = "#2C3E50"
fundo_tarde = "#6F9FBD"
fundo = fundo_dia

janela = Tk()
janela.title('')
janela.geometry('320x350')
janela.configure(bg=fundo)

ttk.Separator(janela, orient=HORIZONTAL).grid(row=0, columnspan=1, ipadx=157)

# Criando frames
frame_top = Frame(janela, width=320, height=50, bg=cor1, pady=0, padx=0,)
frame_top.grid(row=1, column=0)

frame_corpo = Frame(janela, width=320, height=300, bg=fundo_tarde, pady=12, padx=0,)
frame_corpo.grid(row=2, column=0, sticky=NW)

estilo = ttk.Style(janela)
estilo.theme_use('clam')

global imagem

#Função que retorna as informações
def informacao(): 

    chave = '00026fc83eb38e4692ec1cfccb5363a4'
    cidade = e_local.get()

    api_link = 'http://api.openweathermap.org/data/2.5/weather?q={}&appid={}'.format(cidade, chave)

    # Chamada da API usando resquest
    r = requests.get(api_link)

    # Convertendo os dados 
    dados = r.json()
    print(dados)
    print('-'*45)

    # Obtendo informações da API
    pais_codigo = dados['sys']['country']

    # Zona
    zona_fuso = pytz.country_timezones[pais_codigo]

    # Pais
    pais = pytz.country_names[pais_codigo]

    # Data
    zona = pytz.timezone(zona_fuso[0])
    zona_horas = datetime.now(zona)
    zona_horas = zona_horas.strftime('%d %m %Y | %H:%M:%S %p')

    # Tempo
    tempo = dados['main']['temp']
    pressao = dados['main']['pressure']
    umidade = dados['main']['humidity']
    velocidade = dados['wind']['speed']
    descricao = dados['weather'][0]['description']

    # Mudando informações

    def pais_para_continente(i):
        pais_alpha = pc.country_name_to_country_alpha2(i)
        pais_continente_codigo = pc.country_alpha2_to_continent_code(pais_alpha)
        pais_continente_nome = pc.convert_continent_code_to_continent_name(pais_continente_codigo)

        return pais_continente_nome

    continente = pais_para_continente(pais)
    
    # Passando informações nas labels
    
    l_cidade['text'] = cidade + " - " + pais + " / " + continente
    l_data['text'] = zona_horas
    l_umidade['text'] = umidade
    l_umidade_simbolo['text'] = '%'
    l_umidade_nome['text'] = 'Umidade'
    l_pressao['text'] = "Pressao : "+str(pressao)
    l_velocidade['text'] = 'Velocidade do vento : '+str(velocidade)
    l_descricao['text'] = descricao

    #Lógica para trocar o fundo
    
    zona_periodo = datetime.now(zona)
    zona_periodo = zona_periodo.strftime('%H')

    global imagem 
    
    zona_periodo = int(zona_periodo)
    global imagem, l_icone

    zona_periodo = int(zona_periodo)

    # Seleciona a imagem e o fundo conforme a hora
    if zona_periodo <= 5:
        imagem = Image.open('Imagens/lua.png')
        fundo = fundo_noite
    elif zona_periodo <= 11:
        imagem = Image.open('Imagens/sol_manha.png')
        fundo = fundo_dia
    elif zona_periodo <= 18:
        imagem = Image.open('Imagens/sol_tarde.png')
        fundo = fundo_tarde
    else:
        imagem = Image.open('Imagens/lua.png')
        fundo = fundo_noite

    # Redimensiona e aplica a imagem no label já existente
    imagem = imagem.resize((130, 130))
    imagem = ImageTk.PhotoImage(imagem)
    # atualiza o label de ícone e mantém referência para o garbage collector
    l_icone.configure(image=imagem, bg=fundo)
    l_icone.image = imagem

    janela.configure(bg=fundo)
    frame_top.configure(bg=fundo)
    frame_corpo.configure(bg=fundo)
    
    
    l_cidade['bg'] = fundo
    l_data['bg'] =  fundo
    l_umidade['bg'] = fundo
    l_umidade_simbolo['bg'] = fundo
    l_umidade_nome['bg'] = fundo
    l_pressao['bg'] = fundo
    l_velocidade['bg'] = fundo
    l_descricao['bg'] = fundo
     

# Configurando frame top

e_local = Entry(frame_top, width=20, justify='left', font=("Segoe UI", 14), highlightthickness=1, relief='solid')
e_local.place(x=15, y=10)

b_ver = Button(frame_top, command=informacao, text='Ver clima', bg=cor1, fg=cor2, font=("Ivy 9 bold"), relief='raised', overrelief=RIDGE)
b_ver.place(x=250, y=10)

# Configurando frame corpo

l_cidade = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=("Arial 14"))
l_cidade.place(x=10, y=4)

l_data = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=("Arial 10"))
l_data.place(x=10, y=54)

l_umidade = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=("Arial 45"))
l_umidade.place(x=10, y=100)

l_umidade_simbolo = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=("Arial 10 bold"))
l_umidade_simbolo.place(x=85, y=110)

l_umidade_nome = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=("Arial 8"))
l_umidade_nome.place(x=85, y=140)

l_pressao = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=("Arial 10"))
l_pressao.place(x=10, y=184)

l_velocidade = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=("Arial 10"))
l_velocidade.place(x=10, y=212)

l_descricao = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=("Arial 10"))
l_descricao.place(x=200, y=190)

# Label do ícone (inicializada vazia para reaproveitamento nas atualizações)
l_icone = Label(frame_corpo, bg=fundo)
l_icone.place(x=162, y=50)


janela.mainloop()