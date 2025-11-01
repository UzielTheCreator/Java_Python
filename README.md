# java python calculadora bidireccional

autor: @uzielthecreator  
lenguaje: java y python  
puerto usado: 5000  

📄 descripcion  
este proyecto muestra la comunicacion bidireccional entre java y python usando la libreria py4j.  
permite que ambos lenguajes intercambien mensajes en tiempo real y ejecuten operaciones matematicas basicas.  
java actua como servidor y python como cliente interactivo.

⚙️ caracteristicas  
- conexion entre java y python por socket local  
- envio y recepcion de mensajes en ambos sentidos  
- ejecucion de operaciones: suma, resta, multiplicacion y division  
- control de errores en ambos lenguajes  
- interfaz implementada desde python  
- salida con colores usando la libreria rich  

🧩 tecnologias usadas  
- java 8+  
- python 3.10+  
- py4j  
- rich  

🚀 ejecucion  
1. compila el archivo java:
   ```bash
   javac com/ejemplo/Calculadora.java
   ```
2. ejecuta el servidor java:
   ```bash
   java com.ejemplo.Calculadora
   ```
3. en otra terminal, ejecuta el cliente python:
   ```bash
   python cliente.py
   ```
4. realiza operaciones (+ - * /) o escribe "salir" para terminar.

💡 ejemplo de uso  
```
operacion: +
primer numero: 10
segundo numero: 5
[JAVA → PYTHON] resultado de la suma: 15.0
```

📁 estructura del proyecto  
```
py4j-example/
│
├── com/
│   └── ejemplo/
│       └── Calculadora.java
│
├── cliente.py
└── README.md
```

📜 licencia  
este proyecto es de uso libre para fines educativos y de aprendizaje.

💬 mensaje 
cada linea de codigo que entiendes te acerca a tu meta.  
sigue creando, sigue aprendiendo, sigue mejorando. 🚀
