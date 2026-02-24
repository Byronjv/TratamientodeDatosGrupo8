Proyecto Tratamiento de Datos 
Grupo: 8 
Integrantes: 
    Byron Velasco 
    Jefferson Ramirez 
    Edison Cofre
Descripción: 
El código se divide en una API principal, 1 microservicio y 2 branchs
El API desarrollado en Python permite generar consultas al servicio en línea gratuito VIRUS TOTAL, propiedad de Google, que analiza archivos, direcciones URL, dominios e direcciones IP sospechosas para detectar malware, virus, troyanos y otras amenazas digitales. Utiliza más de 70 motores antivirus y herramientas de escaneo para proporcionar un informe detallado y confiable.
- la Estructura nos permite en el primer microservicio realizar consultas de dominios maliciosos para generar una investigación de dominios confiables o suplantados 
- La segunda estructura nos permite en sel segundo microservicio o branch realiar consultas de direcciones IP maliciosas para determinar mediante geolocalización y reputación de dihas direcciones 

- El tercer API permite publicar alertas de seguridad API de ciberseguridad defensiva que permite registrar alertas de seguridad, consultarlas y calcular scores de riesgo en tiempo real.  GET /health → Verifica que el servicio esté activo
POST /alerts → Registra un evento de seguridad (tipo, severidad, IP, usuario, mensaje)
GET /alerts → Lista todas las alertas registradas con paginación y filtros
POST /risk-score → Calcula un score de riesgo del 0 al 100 con su nivel (bajo/medio/alto/crítico) y recomendación
