import json
from google import genai

client = genai.Client(api_key="Ingresa_tu_api_key")

def generate_plan(lista_tareas):    
    
    prompt = f"""
    Sos un asistente de planificación. Analizame estas tareas:
    {task_text}
    
    A continuacion:
    1. Analiza la lista.
    2. Determina una prioridad (las que tienen menos 'deadline_days' van primero).
    3. Genera un plan semanal simple.
    4. Explica brevemente el razonamiento.
    
    Devolve EXACTAMENTE este formato, sin añadir nada más:
    Prioridad:
    1. [Tarea]
    ...
    Plan semanal:
    Lunes: [Tarea]
    ...
    Razón:
    [Tu explicación]
    """
    
    return response.text