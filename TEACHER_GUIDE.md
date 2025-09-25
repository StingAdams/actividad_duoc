# 👨‍🏫 Guía para Profesores - Fighter Academy

## 🎯 Resumen del Proyecto
Fighter Academy es un juego educativo de pelea 2D diseñado para enseñar programación a estudiantes de transición a educación superior. Los alumnos aprenden modificando archivos de configuración JSON y viendo los resultados inmediatos en el juego.

## 🚀 Configuración Inicial (5 minutos)

### 1. Instalación Rápida
```bash
# En la carpeta del proyecto:
pip install pygame
python main.py
```

### 2. Verificar que Todo Funciona
- Ejecutar `python validate.py` para verificar configuración
- Ejecutar `python generate_sprites.py` para crear sprites (opcional)
- Ejecutar `python main.py` para probar el juego

## 📚 Estructura Pedagógica

### Conceptos que Aprenden los Estudiantes:
1. **Archivos JSON**: Sintaxis, estructura de datos
2. **Programación Orientada a Objetos**: Atributos, métodos
3. **Game Design**: Balance, mecánicas de juego
4. **Debugging**: Encontrar y corrigir errores
5. **Testing**: Probar cambios y validar resultados

### Niveles de Dificultad:
- **⭐ Principiante**: Modificar números en JSON
- **⭐⭐ Intermedio**: Modificar configuraciones complejas
- **⭐⭐⭐ Avanzado**: Agregar contenido nuevo
- **⭐⭐⭐⭐ Experto**: Modificar código Python

## 🎮 Mecánicas del Juego

### Controles:
- **Jugador 1**: WASD + Espacio (ataque)
- **Jugador 2**: Flechas + Enter (ataque)
- **General**: R (reiniciar), ESC (salir)

### Personajes Base:
1. **Guerrero**: Tanque, alta vida, lento
2. **Mago**: Rango largo, daño alto, frágil
3. **Ninja**: Rápido, habilidades especiales, balanceado

## 📝 Actividades Sugeridas por Tiempo de Clase

### Clase de 45 minutos:
1. **Introducción** (10 min): Mostrar el juego, explicar objetivos
2. **Actividad 1** (20 min): Modificar estadísticas básicas
3. **Testing** (10 min): Probar cambios y compartir resultados
4. **Reflexión** (5 min): ¿Qué aprendieron?

### Clase de 90 minutos:
1. **Introducción** (15 min)
2. **Actividades 1-3** (50 min): Estadísticas, colores, habilidades
3. **Presentaciones** (20 min): Mostrar modificaciones
4. **Cierre** (5 min): Conceptos aprendidos

### Proyecto de una semana:
- Día 1-2: Actividades básicas (1-3)
- Día 3-4: Actividades avanzadas (4-6)
- Día 5: Presentaciones y evaluación

## 🔧 Archivos Clave para Estudiantes

### `config/characters.json` ⭐ MÁS IMPORTANTE
```json
{
  "characters": {
    "warrior": {
      "stats": {
        "health": 100,        // ← Los estudiantes modifican esto
        "speed": 5,           // ← Y esto
        "attack_damage": 15   // ← Y esto
      }
    }
  }
}
```

### `config/game_settings.json`
- Configuración de ventana, física, controles
- Menos importante para principiantes

### `src/*.py`
- Solo para estudiantes avanzados
- Requiere conocimientos de Python

## 🎯 Objetivos de Aprendizaje por Actividad

| Actividad | Concepto Principal | Tiempo | Dificultad |
|-----------|-------------------|---------|------------|
| 1 | Modificar valores JSON | 15 min | ⭐ |
| 2 | Arrays y estructuras | 15 min | ⭐ |
| 3 | Booleanos y lógica | 20 min | ⭐⭐ |
| 4 | Configuración de sistemas | 25 min | ⭐⭐ |
| 5 | Crear contenido nuevo | 30 min | ⭐⭐⭐ |
| 6 | Modificar código fuente | 45 min | ⭐⭐⭐⭐ |
| 7 | Testing y documentación | 60 min | ⭐⭐ |

## 🚨 Problemas Comunes y Soluciones

### "El juego no inicia"
- Verificar que pygame esté instalado: `pip install pygame`
- Ejecutar `python validate.py` para verificar configuración

### "Error de sintaxis JSON"
- Usar un validador JSON online
- Verificar comas, llaves y comillas
- Restaurar desde backup: copiar archivos de `backup/`

### "Los cambios no se ven"
- Reiniciar el juego completamente
- Verificar que se modificó el archivo correcto
- Comprobar que los valores sean números válidos

### "El juego está desbalanceado"
- Explicar que es parte del aprendizaje
- Usar la Actividad 7 para enseñar balance
- Restaurar configuración original si es necesario

## 📊 Evaluación Sugerida

### Rúbrica Básica (Actividades 1-3):
- **Funcionalidad** (50%): ¿Los cambios funcionan?
- **Seguimiento de instrucciones** (30%): ¿Siguió las actividades?
- **Experimentación** (20%): ¿Probó cosas adicionales?

### Rúbrica Avanzada (Actividades 4-7):
- **Funcionalidad** (40%): ¿Los cambios funcionan correctamente?
- **Creatividad** (25%): ¿Son los cambios originales?
- **Documentación** (20%): ¿Explicó bien los cambios?
- **Presentación** (15%): ¿Mostró bien el trabajo?

## 💡 Tips Pedagógicos

### Para Mantener el Interés:
- Empezar con cambios dramáticos (super velocidad, mucho daño)
- Dejar que experimenten libremente primero
- Hacer competencias amistosas entre versiones modificadas

### Para Enseñar Conceptos:
- **JSON**: "Es como una receta que la computadora puede leer"
- **Balance**: "¿Qué pasa si un personaje es perfecto en todo?"
- **Debugging**: "Somos detectives buscando pistas en el código"

### Para Diferentes Niveles:
- **Principiantes**: Solo modificar números
- **Intermedios**: Explicar por qué ciertos valores funcionan mejor
- **Avanzados**: Leer y modificar código Python

## 🔄 Extensiones Posibles

### Para Clases Futuras:
1. **Agregar más personajes** (Arquero, Paladín, Brujo)
2. **Crear diferentes escenarios** (Volcán, Bosque, Espacio)
3. **Sistema de power-ups** (Velocidad temporal, escudo)
4. **Torneos entre estudiantes** con sus versiones modificadas
5. **Editor visual** usando tkinter o similar

### Para Integrar con Otras Materias:
- **Matemáticas**: Cálculos de balance, probabilidades
- **Arte**: Diseño de sprites, paletas de colores  
- **Historia**: Personajes basados en culturas históricas
- **Física**: Mecánicas realistas de gravedad y movimiento

## 📞 Soporte y Recursos

### Si Necesitas Ayuda:
1. Revisar `validate.py` para errores de configuración
2. Consultar `activities/student_modifications.md` para actividades detalladas
3. Los archivos en `backup/` contienen la configuración original

### Recursos Adicionales:
- [Documentación de Pygame](https://www.pygame.org/docs/)
- [Tutorial de JSON](https://www.w3schools.com/json/)
- [Conceptos de Game Design](https://en.wikipedia.org/wiki/Game_balance)

---

## ✅ Checklist de Preparación

- [ ] Python y pygame instalados
- [ ] Proyecto descargado y descomprimido
- [ ] `python main.py` funciona correctamente
- [ ] `validate.py` no muestra errores
- [ ] Actividades impresas o disponibles digitalmente
- [ ] Backup de configuración original creado
- [ ] Ejemplos de modificaciones preparados para mostrar

¡Listo para enseñar! 🚀