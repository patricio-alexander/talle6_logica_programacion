import java.util.Scanner;
import java.util.InputMismatchException;

public class Estacionamiento {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        while (true) {

            try {

                System.out.println("Ingrese horas estacionadas (-1 para salir):");
                double horas = sc.nextDouble();

                if(horas == -1)
                    break;

                if(horas < 0){
                    System.out.println("Valor inválido");
                    continue;
                }

                double tarifa = horas * 2;

                if(horas > 10)
                    tarifa *= 0.80;
                else if(horas > 5)
                    tarifa *= 0.90;

                System.out.println("Total a pagar: $" + tarifa);

            }
            catch(InputMismatchException e){

                System.out.println("Entrada incorrecta");
                sc.next();

            }
        }

        sc.close();
    }
}
