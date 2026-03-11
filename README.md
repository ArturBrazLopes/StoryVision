# StoryVision

Transforme imagens em histórias faladas! 🖼️ → 📝 → 🔊  

O **StoryVision** pega qualquer imagem, descreve o que está nela, cria uma história curta baseada nessa descrição e gera um arquivo de áudio com a história.

---

## Funcionalidades

- Descreve imagens usando modelo de visão computacional (`Salesforce/blip-image-captioning-base`)  
- Gera histórias curtas com GPT-2  
- Converte a história em áudio (`.wav`) usando pyttsx3  

---

## Estrutura do projeto

StoryVision/  
├─ app.py               - Código principal  
├─ .env.example         - Exemplo de arquivo de variáveis de ambiente  
├─ requirements.txt     - Dependências Python  
└─ README.md            - Este arquivo  

---

## Instalação

1. Clone o repositório e acesse a pasta do projeto.  
2. Crie e ative um ambiente virtual (opcional, mas recomendado).  
3. Instale as dependências listadas em `requirements.txt`.  
4. Configure seu token Hugging Face copiando `.env.example` para `.env` e inserindo seu token.  

> ⚠️ Nunca compartilhe seu token publicamente.

---

## Uso

1. Coloque a imagem que deseja transformar em história na pasta do projeto, por exemplo `Happy.jpg`.  
2. Execute o programa.  
3. O programa irá:
   - Descrever a imagem  
   - Criar uma história baseada na descrição  
   - Gerar um arquivo de áudio `story.wav` com a história

---

## Dependências

- torch  
- transformers  
- Pillow  
- pyttsx3  
- python-dotenv  

> Os modelos serão baixados automaticamente na primeira execução.

---

## Observações

- O áudio será gerado em **inglês** por padrão (pyttsx3 segue a voz do sistema).  
- Para mudar o modelo de texto ou voz, edite `app.py`.  
- Fixar versões das bibliotecas em `requirements.txt` é recomendado para compatibilidade.

---

## Licença

Projeto pessoal – livre para uso, mas não compartilhe seu HF_TOKEN.
