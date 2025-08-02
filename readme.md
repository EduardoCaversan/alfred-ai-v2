# 🤖 Assistente Virtual Alfred (v2) - Voz, Visão e Automação

Este projeto implementa um assistente virtual ativado por voz chamado **Alfred**, que combina:

- Reconhecimento de voz em português (com `speech_recognition` e Google API);
- Resposta por voz (TTS via `pyttsx3`);
- Processamento de comandos para abrir apps, fazer buscas, contar piadas, informar horas, etc;
- Rastreamento facial via OpenCV para detectar inatividade e bloquear a estação;
- Scheduler de tarefas automatizadas com atalhos de teclado e notificações.

---

## 🛠 Funcionalidades

- **Ativação por palavra-chave:** diga “Alfred” para ativar o assistente.
- **Comandos de voz:**  
  - Abrir Google/YouTube com busca;  
  - Informar horário atual;  
  - Contar piadas e frases motivacionais;  
  - Abrir aplicativos pelo nome;  
  - Comando para sair/pausar o assistente.
- **Rastreamento facial:** bloqueia o computador após período de inatividade sem rosto detectado (configurável).
- **Scheduler:** executa ações programadas em horários definidos no `config.json` (atalhos de teclado + alertas).

---

## 📦 Tecnologias utilizadas

- Python 3.x  
- [speech_recognition](https://pypi.org/project/SpeechRecognition/)  
- [pyttsx3](https://pypi.org/project/pyttsx3/)  
- [OpenCV](https://opencv.org/)  
- [pyautogui](https://pyautogui.readthedocs.io/en/latest/)  
- Google Speech API (via `speech_recognition`)  
- Threading para execução paralela (rastreio facial e scheduler)

---

## 🔧 Instalação e configuração

1. Clone o repositório:

```bash
git clone https://github.com/EduardoCaversan/alfred-ai-v2.git
cd alfred-ai-v2
````

2. Crie e ative um ambiente virtual (recomendado):

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Configure seu arquivo `config.json` com tarefas agendadas e parâmetros (exemplo disponível no repositório):

```json
{
    "inactivity_timeout": 60,
    "scheduled_actions": []
}
```

---

## ▶️ Como executar

Execute o script principal:

```bash
python alfred.py
```

O assistente iniciará, aguardando a palavra-chave “Alfred” para ativar o modo escuta. Para sair, diga “sair”.

---

## 🧠 Estrutura do projeto

* `main.py` — inicializa threads de rastreamento facial e scheduler e gerencia o loop principal.
* `speech.py` — captura e processa áudio do microfone.
* `commands.py` — processa comandos de voz e responde.
* `vision.py` — detecta faces via webcam e bloqueia estação em inatividade.
* `scheduler.py` — executa tarefas agendadas conforme `config.json`.

---

## ⚠️ Considerações importantes

* Necessário microfone e webcam funcionais.
* A detecção de face depende da qualidade da câmera e iluminação.
* O bloqueio automático da estação é suportado apenas em Windows (via comando `rundll32`).
* As teclas e ações agendadas devem ser configuradas conforme o `pyautogui` aceita.
* A API do Google Speech Recognition requer conexão à internet.
* Pode haver pequenas latências devido a reconhecimento e processamento.

---

## 👤 Autor

Desenvolvido por **Eduardo Caversan**
GitHub: [@EduardoCaversan](https://github.com/EduardoCaversan)
Email: [educaversan.dev@gmail.com](mailto:educaversan.dev@gmail.com)

---

## 🤝 Contribuições

Contribuições são bem-vindas! Abra issues ou envie pull requests para melhorias e sugestões.

---

## 📚 Referências

* [SpeechRecognition Documentation](https://pypi.org/project/SpeechRecognition/)
* [pyttsx3 Documentation](https://pyttsx3.readthedocs.io/en/latest/)
* [OpenCV Python Tutorials](https://opencv-python-tutroals.readthedocs.io/en/latest/)
* [PyAutoGUI Documentation](https://pyautogui.readthedocs.io/en/latest/)