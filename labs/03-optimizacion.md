# Lab 3 - Evaluator–Optimizer

1. Abre `demo.py` y compara `BASE` con `OPT`. La instrucción inicial es deliberadamente incompleta: no define contrato JSON ni categorías. 

2. Ejecuta `python demo.py optimize --no-judge`. La opción evita juzgar los ocho resultados de test, pero conserva los dos jueces de desarrollo y el optimizador (13 invocaciones en total).

    El generador produce respuestas para D1/D2 (los dos casos del conjunto de desarrollo), el evaluador calcula checks y el juez da feedback. Un optimizador real recibe reglas y feedback de desarrollo, no los casos test. 
    
3. Analiza las instrucciones mejoradas en `instructions.json`. El ciclo se limita a una revisión.

4. Evalúa `BASE` y la nueva instrucción sobre los mismos cuatro casos test, sin enviar la etiqueta esperada al generador. 

5. Abre `report.json` y compara `baseline` y `metrics`: tasa de éxito, JSON válido y latencia mediana. `calls` incluye todos los roles. Para evaluar también calidad subjetiva del test ejecuta el mismo comando del paso 1 pero omitiendo `--no-judge` (8 llamadas extra).

6. Inspecciona `before` y `after`. Calcula la diferencia en puntos porcentuales. Si no mejora, registra ese resultado. No cambies manualmente el reporte. Si mejora, explica si se debe al contrato o a la clasificación. No atribuyas causalidad a una sola variable porque las instrucciones se modificaron conjuntamente.

## Discusión: 

- Para optimizar contexto, repite un experimento controlado con reglas vigentes vs. contexto irrelevante (manteniendo modelo y prompt fijos). 

- Para herramientas, compara una `allowlist` mínima frente a una configuración más amplia en un entorno aislado. 

Estos dos experimentos son extensiones propuestas, no están automatizados en este repositorio. El conjunto es pequeño y didáctico. Cuatro casos no bastan para afirmar generalización. Si modificas instrucciones después de ver test, crea un conjunto nuevo. Para un estudio serio fija versiones, repite ejecuciones y mide variabilidad, costo y latencia. No se garantiza mejora.

El optimizador recibe feedback de desarrollo, el test se reserva para comparar. 