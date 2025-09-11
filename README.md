# Assistente Virtual Inteligente

Este projeto desenvolve um assistente virtual básico utilizando Processamento de Linguagem Natural (PLN) em Python. O assistente é capaz de entender comandos de voz, realizar ações como abrir o YouTube, buscar a farmácia mais próxima e informar as horas, além de responder de forma falada.

## Funcionalidades Principais

- Reconhecimento de Voz (Speech-to-Text): Utiliza a biblioteca speech_recognition para converter comandos falados em texto.

- Síntese de Voz (Text-to-Speech): Emprega duas bibliotecas para a verbalização das respostas:

- gTTS (Google Text-to-Speech): Gera áudio a partir de texto, com a capacidade de salvar em arquivos MP3. Oferece um fallback para pyttsx3 caso ocorra algum erro.

- pyttsx3: Uma alternativa offline para a síntese de voz, utilizada como fallback.

## Comandos de Ação:

- Informar Horas: O assistente pode dizer as horas atuais.

- Abrir YouTube: Inicia o navegador e acessa o site do YouTube.

- Buscar Farmácia Próxima: Abre o Google Maps com uma busca pré-definida para a farmácia mais próxima.

- Loop de Interação: O assistente permanece ativo, ouvindo comandos até que o usuário solicite a saída.

## Pré-requisitos

Antes de executar o projeto, certifique-se de ter as seguintes bibliotecas instaladas:

- Python 3.11.4

- speech_recognition

- gTTS

- playsound

- pyttsx3

- webbrowser

- datetime (biblioteca padrão do Python)

- os (biblioteca padrão do Python)

## Como Executar
1. Salve o código em um arquivo Python (por exemplo, assistente.py).

2. Certifique-se de que seu microfone está conectado e configurado corretamente.

3. Execute o script a partir do terminal:

4. O assistente iniciará e pedirá suas instruções. Fale comandos como:

- **"Que horas são"** ou **"Horas"**

- **"Abrir YouTube"** ou **"YouTube"**

- **"Farmácia mais próxima"** ou **"Encontrar farmácia"**

- **"Sair"** ou **"Parar"** para encerrar.

## Dependências e Considerações

Reconhecimento de Voz: A função ouvir() utiliza o serviço online do Google para o reconhecimento de voz. Portanto, uma conexão com a internet é necessária.

Síntese de Voz (gTTS): O gTTS requer acesso à internet para gerar o áudio. Se houver falha na conexão ou na geração do áudio, o assistente recorrerá ao pyttsx3.

playsound: Esta biblioteca pode ter dependências específicas do sistema operacional. Em alguns casos, pode ser necessário instalar pacotes adicionais ou usar uma alternativa para a reprodução de áudio.

pyttsx3: Funciona offline e pode oferecer vozes em português se disponíveis no seu sistema.

## Licença
Este projeto está licenciado sob a Licença MIT.

## Contato

Fique à vontade para visitar meu perfil no GitHub: [@cezarcorrea](https://github.com/cezarcorrea)
