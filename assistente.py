from gtts import gTTS
from playsound import playsound
import os
import datetime
import speech_recognition as sr
import webbrowser
import pyttsx3


# --- Configuração Inicial com pyttsx3 ---
engine_pyttsx3 = pyttsx3.init()

voices = engine_pyttsx3.getProperty("voices")

for voice in voices:
    if "brazil" in voice.name.lower() or "portuguese" in voice.name.lower():
        engine_pyttsx3.setProperty("voice", voice.id)
        break


def falar_com_pyttsx3(texto):
    """Função auxiliar para falar usando pyttsx3."""
    print(f"Assistente (fallback): {texto}")
    engine_pyttsx3.say(texto)
    engine_pyttsx3.runAndWait()


# --- Configuração Inicial com gTTS ---
# As falas serão geradas e salvas em arquivos temporários


def falar_com_gtts(texto, lang="pt"):
    """Converte texto em áudio usando gTTS e o reproduz."""
    try:
        t = gTTS(text=texto, lang=lang, slow=False)
        nome_arquivo_audio = "resposta.mp3"
        t.save(nome_arquivo_audio)

        # Reproduz o áudio salvo
        playsound(nome_arquivo_audio)

        # Opcional: Remover o arquivo de áudio após a reprodução
        os.remove(nome_arquivo_audio)

    except Exception as e:
        print(f"Erro ao tentar falar com gTTS: {e}")
        # --- Fallback para pyttsx3 ---
        falar_com_pyttsx3(texto)
        # Opcional: tentar remover o arquivo se ele foi criado antes do erro de playsound
        if os.path.exists("resposta.mp3"):
            os.remove("resposta.mp3")


# --- Funções de Ação ---
def info_hora():
    hora_atual = datetime.datetime.now().strftime("%H:%M")
    print(f"Agora são {hora_atual}.")
    falar_com_gtts(f"Agora são {hora_atual}.")


def abrir_youtube():
    webbrowser.open("https://www.youtube.com")
    print(f"Abrindo o YouTube.")
    falar_com_gtts("Abrindo o YouTube.")


def buscar_farmacia_proxima():
    localizacao = "farmácia mais próxima"
    url_maps = f"https://www.google.com/maps/search/{localizacao}"
    print(f"Abrindo Google Maps para: {localizacao}")
    webbrowser.open(url_maps)
    falar_com_gtts(f"Abrindo o Google Maps para mostrar a {localizacao}.")


# --- Função de Ouvir ---
def ouvir():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Ouvindo...")
        audio = r.listen(source)

    try:
        texto = r.recognize_google(audio, language="pt-BR")
        print(f"Você disse: {texto}")
        return texto.lower()
    except sr.UnknownValueError:
        print("Desculpe, não entendi.")
        falar_com_gtts("Desculpe, não entendi.")
        return ""
    except sr.RequestError as e:
        print(f"Erro no serviço de reconhecimento de voz: {e}")
        falar_com_gtts("Desculpe, houve um erro no serviço de reconhecimento de voz.")
        return ""


# --- Loop Principal do Assistente ---
def iniciar_assistente():
    falar_com_gtts("Assistente virtual iniciado. Como posso ajudar?")
    while True:
        comando = ouvir()

        if "sair" in comando or "parar" in comando:
            falar_com_gtts("Até mais!")
            break

        elif "que horas são" in comando or "horas" in comando:
            info_hora()

        elif "abrir youtube" in comando or "youtube" in comando:
            abrir_youtube()

        elif "farmácia mais próxima" in comando or "encontrar farmácia" in comando:
            buscar_farmacia_proxima()

        else:
            if comando:  # Se algo foi dito e não reconhecido como comando
                falar_com_gtts("Desculpe, não entendi. Repita novamente.")


if __name__ == "__main__":
    iniciar_assistente()
