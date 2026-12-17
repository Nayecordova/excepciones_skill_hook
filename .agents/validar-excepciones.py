import json
import re
import sys


def extraer_ruta_y_codigo(payload: dict) -> tuple[str, str]:
    tool_input = payload.get("tool_input") or payload.get("input") or {}
    if not isinstance(tool_input, dict):
        tool_input = {}

    ruta = (
        tool_input.get("file_path")
        or tool_input.get("path")
        or tool_input.get("target_file")
        or payload.get("file_path")
        or ""
    )

    codigo = (
        tool_input.get("content")
        or tool_input.get("new_string")
        or tool_input.get("new_text")
        or tool_input.get("code")
        or ""
    )

    if not codigo:
        partes = [v for v in tool_input.values() if isinstance(v, str)]
        codigo = "\n".join(partes)

    return str(ruta), str(codigo)


def detectar_patron_prohibido(codigo: str) -> str | None:
    # Bloque catch (...) {} vacio (o solo espacios/comentarios)
    catch_vacio = re.compile(
        r"catch\s*\([^)]*\)\s*\{\s*(?:/\*[\s\S]*?\*/\s*|//[^\n]*\n\s*)*\}",
        re.MULTILINE,
    )
    if catch_vacio.search(codigo):
        return "se detecto un bloque catch (...) {} vacio."

    # Captura generica o de error de JVM: catch (Throwable ...) o catch (Error ...)
    catch_peligroso = re.compile(
        r"catch\s*\(\s*(?:final\s+)?(?:Throwable|Error)\b[^)]*\)",
        re.MULTILINE,
    )
    if catch_peligroso.search(codigo):
        return "se detecto una captura catch (Throwable ...) o catch (Error ...)."

    return None


def main() -> None:
    raw = sys.stdin.read()
    if not raw.strip():
        print(json.dumps({"decision": "allow"}))
        return

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        print(json.dumps({"decision": "allow"}))
        return

    ruta, codigo = extraer_ruta_y_codigo(data)
    if not ruta.lower().endswith(".java"):
        print(json.dumps({"decision": "allow"}))
        return

    motivo = detectar_patron_prohibido(codigo)
    if motivo:
        mensaje = f"[Hook] Detuve la edicion en {ruta}: {motivo}"
        print(
            json.dumps(
                {
                    "decision": "deny",
                    "reason": mensaje,
                    "hookSpecificOutput": {
                        "permissionDecision": "deny",
                        "permissionDecisionReason": mensaje,
                    },
                }
            )
        )
        return

    print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
