---
name: blindar-excepciones-java
description: Aplica buenas practicas de manejo seguro de excepciones en Java mediante try-catch-finally, excepciones especificas y try-with-resources sin silenciar errores.
---

# Blindar Excepciones en Java

Al trabajar con codigo Java, aplica siempre estas reglas:

1. **No silencies errores:** nunca dejes bloques `catch` vacios. Registra el detalle (por ejemplo en `System.err`), retorna un mensaje de error claro o lanza una excepcion con contexto.
2. **Usa excepciones especificas:** prefiere excepciones concretas como `NumberFormatException`, `ArithmeticException`, `IllegalArgumentException` o `IllegalStateException`.
3. **Evita capturas amplias o peligrosas:** no uses `catch (Throwable ...)` ni `catch (Error ...)`.
4. **Usa `try-with-resources`:** para recursos `AutoCloseable` (como `RecursoReporte`), abre el recurso dentro de `try (...)` para garantizar su cierre automatico.
5. **Usa `try-catch-finally` cuando corresponda:** manten en `finally` las acciones de cierre o registro que deban ejecutarse siempre.
