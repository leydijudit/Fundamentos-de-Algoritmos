Algoritmo CalculadoraMenu
    Definir n1, n2, opcion, resultado Como Real
    Escribir "Ingrese primer número:"
    Leer n1
    Escribir "Ingrese segundo número:"
    Leer n2
    Escribir "Seleccione operación: 1:Suma, 2:Resta, 3:Mult, 4:Div"
    Leer opcion
    
    Segun opcion Hacer
        1: resultado <- n1 + n2
			Escribir "Resultado: ", resultado
        2: resultado <- n1 - n2
			Escribir "Resultado: ", resultado
        3: resultado <- n1 * n2
			Escribir "Resultado: ", resultado
        4: Si n2 <> 0 Entonces
				resultado <- n1 / n2
				Escribir "Resultado: ", resultado
			SiNo
				Escribir "Error: No se puede dividir entre cero"
			FinSi
        De Otro Modo:
            Escribir "Opción no válida"
    FinSegun
FinAlgoritmo
