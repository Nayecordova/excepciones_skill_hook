public class ConversorSeguro {

    // TODO 1: Implementar parsearEnteroSeguro usando try-catch:
    // - Si texto es null, retornar valorDefecto.
    // - Intentar Integer.parseInt(texto.trim()).
    // - Si ocurre NumberFormatException, imprimir un mensaje de error con detalle y retornar valorDefecto.
    public int parsearEnteroSeguro(String texto, int valorDefecto) {
        if (texto == null) {
            return valorDefecto;
        }

        
        try {
            return Integer.parseInt(texto.trim());
        } catch (NumberFormatException ex) {
            System.err.println("Error al convertir '" + texto + "' a entero: " + ex.getMessage());
            return valorDefecto;
        }
    }
}
