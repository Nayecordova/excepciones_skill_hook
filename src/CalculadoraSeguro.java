import java.util.Locale;

public class CalculadoraSeguro {

    // TODO 2: Implementar dividirConRegistro usando try-catch-finally:
    // - En try: si b == 0 lanzar new ArithmeticException(...), si no calcular division.
    // - En catch (ArithmeticException e): retornar mensaje de error.
    // - En finally: imprimir "[Finally] Operacion..."
    public String dividirConRegistro(int a, int b) {
        try {
            if (b == 0) {
                throw new ArithmeticException("No se puede dividir entre cero.");
            }
            double resultado = (double) a / b;
            return String.format(Locale.US, "%.2f", resultado);
        } catch (ArithmeticException e) {
            return "Error de division: " + e.getMessage();
        } finally {
            System.out.println("[Finally] Operacion de division finalizada.");
        }
    }
}
