public class LectorReporteSeguro {

    // TODO 4: Usar try-with-resources sobre RecursoReporte:
    // - Abrir try (RecursoReporte rep = new RecursoReporte(nombreArchivo))
    // - Retornar rep.generarResumen(simularFallo)
    // - Capturar IllegalStateException e y retornar mensaje de error
    public String leerResumen(String nombreArchivo, boolean simularFallo) {
        try (RecursoReporte rep = new RecursoReporte(nombreArchivo)) {
            return rep.generarResumen(simularFallo);
        } catch (IllegalStateException e) {
            return "Error al leer reporte (" + nombreArchivo + "): " + e.getMessage();
        }
    }
}
