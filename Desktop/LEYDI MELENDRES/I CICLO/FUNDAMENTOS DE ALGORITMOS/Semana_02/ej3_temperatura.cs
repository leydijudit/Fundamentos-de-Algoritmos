Console.Write("Ingrese temperatura en Celsius: ");
// double.Parse convierte el texto que escribe el usuario a un número decimal
double celsius = double.Parse(Console.ReadLine()); 
double fahrenheit = (celsius * 9 / 5) + 32;
Console.WriteLine($"Fahrenheit: {fahrenheit}");