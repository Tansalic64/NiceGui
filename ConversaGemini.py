#!/usr/bin/env python3
from html_sanitizer import Sanitizer
from langchain_google_genai import ChatGoogleGenerativeAI
from nicegui import ui

GOOGLE_API_KEY = 'AIzaSyBKM0GHxMHnmx-Hc2ivf260WQbcYcbEWUE'  # Tu nueva API key aquí

def root():
    llm = ChatGoogleGenerativeAI(
         model='gemini-2.5-flash',  # el más reciente
         streaming=True,
         google_api_key=GOOGLE_API_KEY
    )

    async def send() -> None:
        question = text.value
        if not question.strip():
            return
        text.value = ''
        with message_container:
            ui.chat_message(text=question, name='You', sent=True)
            response_message = ui.chat_message(name='Gemini', sent=False)
            spinner = ui.spinner(type='dots')
        response = ''
        try:
            async for chunk in llm.astream(question):
                response += chunk.content
                with response_message.clear():
                    ui.html(response, sanitize=Sanitizer().sanitize)
                ui.run_javascript('window.scrollTo(0, document.body.scrollHeight)')
        except Exception as e:
            with response_message.clear():
                ui.label(f'Error: {e}')  # ← muestra el error en pantalla
        finally:
            message_container.remove(spinner)

    message_container = ui.column().classes('w-full max-w-2xl mx-auto flex-grow items-stretch')
    with ui.footer().classes('bg-white'), ui.column().classes('w-full max-w-3xl mx-auto my-6'):
        with ui.row().classes('w-full no-wrap items-center'):
            placeholder = 'Escribe tu mensaje...' if GOOGLE_API_KEY != 'AIza...' else \
                'Añade tu API key de Google en el script primero!'
            text = ui.input(placeholder=placeholder).props('rounded outlined input-class=mx-3') \
                .classes('w-full self-center').on('keydown.enter', send)
        ui.markdown('Simple chat app con [NiceGUI](https://nicegui.io) y Gemini') \
            .classes('text-xs self-end mr-8 m-[-1em] text-primary') \
            .classes('[&_a]:text-inherit [&_a]:no-underline [&_a]:font-medium')

ui.run(root, title='Chat con Gemini')