---
Simulación de Difusión 1D con FTCS
---  
Este proyecto implementa una simulación numérica de la ecuación de difusión en una dimensión utilizando FTCS (Forward-Time, Central-Space). Es para estudiar cómo se propaga una distribución inicial de concentración o temperatura en el tiempo bajo condiciones fijas.

- Simula la difusión 1D en un dominio espacial fijo.
- Analiza la estabilidad del esquema FTCS mediante el parámetro σ = ν·Δt/Δx².
- Visualiza el efecto de refinar la grilla espacial (nx) y variar el parámetro de estabilidad (σ).

Estructura del Código
1.Estabilidad
  Funciones auxiliares para calcular el paso temporal Δt y diagnosticar el valor de σ:
    - dt_from_sigma(nu, dx, sigma_target): calcula Δt dado un σ deseado.
    - sigma_from_dt(nu, dx, dt): calcula σ a partir de Δt.
2. Difusión
  Función principal diffusion_1d(...):
    - Define una condición inicial tipo top-hat.
    - Aplica condiciones de frontera fijas.
    - Evoluciona la solución en el tiempo usando FTCS.
    - Devuelve la grilla espacial, la historia de soluciones, dx y dt.
3. Experimentos
    - experimento_grillas(...): compara soluciones para distintas resoluciones espaciales (nx).
    - experimento_sigma(...): compara soluciones para distintos valores de σ.

Cada experimento genera gráficos que muestran:
- La distribución inicial.
- La solución final después de nt pasos.
- Comparaciones entre distintas configuraciones.
También se imprime un resumen de parámetros usados en cada simulación.

- Las curvas finales se acercan más entre sí conforme se refina la grilla.
- La forma de la distribución se suaviza de manera más realista.
- Se nota cómo la solución converge: las diferencias entre nx=81 y nx=161 son menores que entre nx=21 y nx=41.
En resumen: refinar la grilla mejora la precisión numérica y permite observar la convergencia de la solución. Es una forma de validar que el esquema está bien implementado y que los resultados son confiables.

