package com.ejemplo;

import py4j.GatewayServer;

// clase principal calculadora
public class Calculadora {

    private ReceptorPython receptorPython;

    // metodo suma
    public double sumar(double a, double b) {
        double resultado = a + b;
        enviarMensajeAPython("resultado de la suma: " + resultado);
        return resultado;
    }

    // metodo resta
    public double restar(double a, double b) {
        double resultado = a - b;
        enviarMensajeAPython("resultado de la resta: " + resultado);
        return resultado;
    }

    // metodo multiplicacion
    public double multiplicar(double a, double b) {
        double resultado = a * b;
        enviarMensajeAPython("resultado de la multiplicacion: " + resultado);
        return resultado;
    }

    // metodo division con validacion
    public double dividir(double a, double b) {
        try {
            if (b == 0) {
                throw new ArithmeticException("division entre cero");
            }
            double resultado = a / b;
            enviarMensajeAPython("resultado de la division: " + resultado);
            return resultado;
        } catch (ArithmeticException e) {
            enviarMensajeAPython("error: " + e.getMessage());
            return 0;
        }
    }

    // registrar receptor python
    public void setReceptorPython(ReceptorPython receptor) {
        this.receptorPython = receptor;
        System.out.println("[JAVA]: receptor python conectado");
        enviarMensajeAPython("conexion establecida con java correctamente");
    }

    // enviar mensaje desde java a python
    public void enviarMensajeAPython(String mensaje) {
        if (receptorPython != null) {
            receptorPython.recibirMensajeDesdeJava(mensaje);
        } else {
            System.out.println("[JAVA]: no hay receptor python conectado");
        }
    }

    // recibir mensaje desde python
    public void recibirMensajeDesdePython(String mensaje) {
        System.out.println("[JAVA <- PYTHON]: " + mensaje);
    }

    // interfaz implementada por python
    public interface ReceptorPython {
        void recibirMensajeDesdeJava(String mensaje);
    }

    // metodo main
    public static void main(String[] args) {
        try {
            Calculadora calc = new Calculadora();
            GatewayServer servidor = new GatewayServer(calc, 5000);
            servidor.start();
            System.out.println("[JAVA]: servidor iniciado en el puerto 5000");
        } catch (Exception e) {
            System.out.println("[JAVA]: error al iniciar servidor (" + e.getMessage() + ")");
        }
    }
}
