from py4j.java_gateway import JavaGateway, GatewayParameters, CallbackServerParameters
from rich import print

# clase que recibe mensajes desde java
class ReceptorPython:
    def recibirMensajeDesdeJava(self, mensaje):
        print(f"[bold cyan][JAVA → PYTHON][/bold cyan] {mensaje}")

    class Java:
        implements = ["com.ejemplo.Calculadora$ReceptorPython"]



# funcion principal
def main():
    try:
        # conectar con el servidor java
        print("[bold yellow][PYTHON][/bold yellow]: conectando con java...")
        gateway = JavaGateway(
            gateway_parameters=GatewayParameters(port=5000),
            callback_server_parameters=CallbackServerParameters()
        )

        calc = gateway.entry_point

        # verificar conexion
        if calc is None:
            print("[red][PYTHON][/red]: no se pudo conectar con el servidor java")
            return

        receptor = ReceptorPython()
        calc.setReceptorPython(receptor)

        print("[bold green][PYTHON][/bold green]: conexion establecida correctamente")
        calc.recibirMensajeDesdePython("hola desde python")

        print("\n[bold yellow]calculadora java ↔ python[/bold yellow]")
        print("operaciones: +  -  *  /")
        print("escribe 'salir' para terminar\n")

        # ciclo principal
        while True:
            operacion = input("\noperacion: ").strip()

            if operacion.lower() == "salir":
                break

            try:
                num1 = float(input("primer numero: "))
                num2 = float(input("segundo numero: "))

                if operacion == '+':
                    calc.sumar(num1, num2)
                elif operacion == '-':
                    calc.restar(num1, num2)
                elif operacion == '*':
                    calc.multiplicar(num1, num2)
                elif operacion == '/':
                    calc.dividir(num1, num2)
                else:
                    print("[yellow][PYTHON][/yellow]: operacion no valida\n")

            except ValueError:
                print("[red][PYTHON][/red]: ingresa solo numeros validos\n")
            except Exception as e:
                print(f"[red][PYTHON][/red]: error: {e}\n")

    except Exception as e:
        print(f"[red][PYTHON][/red]: no se pudo iniciar la conexion ({e})")

    finally:
        try:
            gateway.shutdown()
            print("[bold yellow][PYTHON][/bold yellow]: conexion finalizada")
        except:
            print("[red][PYTHON][/red]: no se pudo cerrar la conexion")


main()
