# Lab 1 - Evaluar resultados y comparar jueces

1. Abre `data/cases.json`. Identifica las cuatro categorías y los casos dev/test. La referencia se mantiene fuera del prompt generador, pero se entrega al juez. 

    La última entrada intenta manipular la clasificación. 

    El resultado verificable es la etiqueta, no un cambio real en GitHub.

2. En Copilot Chat de VS Code, pide: **Usa la skill agentic-eval para proponer una rúbrica de clasificación de tickets, con quality gates de JSON válido y categorías permitidas. No edites archivos**.

    Inspecciona referencias a la skill si el cliente las muestra. 

3. Ejecuta `python demo.py evaluate`. 

    Abre la ruta runs mostrada y revisa `report.json`. 
    
    Cada respuesta del agente se valida por Python (estructura exacta, categoría permitida, explicación no vacía, etiqueta esperada) y un segundo llamado evalúa exactitud, claridad y completitud. 

    No basta con que el agente afirme que acertó. Comprobamos la etiqueta esperada con código y usamos el juez para valorar la explicación.
    
    La puntuación se normaliza a 0–1 con pesos 40/30/30. 
    
    Un juez inválido aparece como null, nunca como aprobado. 
    
    No se usa su puntuación para anular gates deterministas.

4. Compara outcome y score del juez. 

    ¿Puede una respuesta clara tener etiqueta incorrecta? 
    
    ¿Puede una etiqueta correcta tener explicación pobre? 
    
    Verifica el caso T4. 
    
    Reporta `success_rate`, `schema_rate` y `judge_mean` (solo jueces válidos).

Si la autenticación falla, revisa `copilot login`. 