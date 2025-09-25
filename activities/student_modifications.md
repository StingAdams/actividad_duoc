# 📚 Actividades para Estudiantes - Fighter Academy

## 🎯 Objetivo General
Aprender programación modificando un juego de pelea sencillo. Los estudiantes trabajarán principalmente con archivos de configuración JSON y podrán ver los cambios reflejados inmediatamente en el juego.

---

## 🏆 ACTIVIDAD 1: Modificar Estadísticas Básicas
**Dificultad: ⭐ Principiante**
**Archivo a modificar:** `config/characters.json`

### Tareas:
1. **Hacer más fuerte al Guerrero:**
   - Aumentar su `health` a 150
   - Aumentar su `attack_damage` a 25
   - Reducir su `speed` a 3 (para balancear)

2. **Hacer más rápido al Ninja:**
   - Aumentar su `speed` a 10
   - Reducir su `attack_cooldown` a 200
   - Aumentar su `attack_range` a 35

3. **Potenciar al Mago:**
   - Aumentar su `attack_range` a 80
   - Aumentar su `attack_damage` a 30
   - Aumentar su `attack_cooldown` a 1000

### ✅ Verificación:
- Ejecuta el juego y prueba cada personaje
- ¿Sientes la diferencia en velocidad, daño y rango?
- ¿Cuál personaje te parece más equilibrado ahora?

---

## 🎨 ACTIVIDAD 2: Personalizar Colores y Apariencia
**Dificultad: ⭐ Principiante**
**Archivo a modificar:** `config/characters.json`

### Tareas:
1. **Cambiar colores de personajes:**
   - Guerrero: Color rojo más intenso `[255, 50, 50]`
   - Mago: Color púrpura `[128, 0, 255]`
   - Ninja: Color verde neón `[0, 255, 128]`

2. **Modificar tamaños:**
   - Hacer al Guerrero más grande: `width: 50, height: 70`
   - Hacer al Ninja más pequeño: `width: 30, height: 50`
   - Mago normal: `width: 40, height: 65`

### ✅ Verificación:
- Los personajes deben verse con los nuevos colores
- Los tamaños deben ser visiblemente diferentes

---

## ⚡ ACTIVIDAD 3: Habilidades Especiales
**Dificultad: ⭐⭐ Intermedio**
**Archivo a modificar:** `config/characters.json`

### Tareas:
1. **Activar habilidades del Ninja:**
   - `"has_double_jump": true`
   - `"has_dash": true`

2. **Crear un Guerrero tanque:**
   - `"defense_boost": 0.5` (recibe la mitad de daño)
   - `"health": 200`

3. **Crear un Mago de cristal:**
   - `"defense_boost": 1.5` (recibe más daño)
   - `"attack_damage": 40`
   - `"health": 60`

### ✅ Verificación:
- El Ninja puede saltar dos veces
- El Guerrero es muy resistente
- El Mago hace mucho daño pero es frágil

---

## 🎮 ACTIVIDAD 4: Configurar el Juego
**Dificultad: ⭐⭐ Intermedio**
**Archivo a modificar:** `config/game_settings.json`

### Tareas:
1. **Cambiar apariencia del juego:**
   - Cambiar color de fondo a `[20, 20, 50]` (azul oscuro)
   - Cambiar el título a "Mi Fighter Academy"

2. **Modificar física:**
   - Aumentar gravedad a `0.8` (caída más rápida)
   - Aumentar `knockback_force` a 15 (más empuje)

3. **Cambiar duración del round:**
   - Reducir a 30 segundos para partidas más rápidas

### ✅ Verificación:
- El juego se ve diferente visualmente
- Los personajes caen más rápido
- Los golpes empujan más fuerte

---

## 🔧 ACTIVIDAD 5: Crear Tu Propio Personaje
**Dificultad: ⭐⭐⭐ Avanzado**
**Archivo a modificar:** `config/characters.json`

### Tareas:
1. **Agregar un nuevo personaje "archer":**
```json
"archer": {
  "name": "Arquero",
  "color": [139, 69, 19],
  "stats": {
    "health": 90,
    "speed": 6,
    "attack_damage": 18,
    "attack_range": 60,
    "attack_cooldown": 400
  },
  "sprite": {
    "width": 35,
    "height": 60,
    "sprite_file": "archer.png"
  },
  "special_abilities": {
    "has_double_jump": false,
    "has_dash": false,
    "defense_boost": 0.9
  }
}
```

2. **Modificar el código para incluirlo:**
   - Ir a `src/game.py`
   - Buscar las líneas que manejan la selección (teclas 1,2,3 y 7,8,9)
   - Agregar opciones para tecla 4 y 0 para el arquero

### ✅ Verificación:
- El nuevo personaje aparece en la selección
- Tiene estadísticas balanceadas
- Es jugable como los demás

---

## 🚀 ACTIVIDAD 6: Desafío Avanzado - Modificar Código Python
**Dificultad: ⭐⭐⭐⭐ Experto**
**Archivos a modificar:** `src/character.py`, `src/game.py`

### Tareas:
1. **Agregar barra de energía:**
   - Agregar atributo `energy` a los personajes
   - Los ataques consumen energía
   - La energía se regenera con el tiempo

2. **Agregar ataques especiales:**
   - Crear un ataque especial que cueste mucha energía
   - El ataque especial hace más daño
   - Activar con una tecla diferente

3. **Agregar efectos visuales:**
   - Particulas cuando un personaje es golpeado
   - Animación de muerte
   - Efectos de sonido (opcional)

### ✅ Verificación:
- El juego tiene nuevas mecánicas
- Los efectos visuales funcionan
- El código está bien comentado

---

## 📊 ACTIVIDAD 7: Balanceo y Testing
**Dificultad: ⭐⭐ Intermedio**
**Archivos:** `config/characters.json`, documento de análisis

### Tareas:
1. **Crear 3 versiones diferentes del juego:**
   - Versión "Velocidad": Todos los personajes muy rápidos
   - Versión "Tanque": Todos los personajes con mucha vida
   - Versión "Crítico": Todos los personajes con mucho daño

2. **Probar y documentar:**
   - Jugar varias partidas con cada versión
   - Anotar qué versión es más divertida
   - Explicar por qué ciertos valores funcionan mejor

3. **Crear tu versión balanceada:**
   - Usando lo aprendido, crear una versión equilibrada
   - Cada personaje debe tener fortalezas y debilidades claras

### ✅ Verificación:
- Tienes un documento con tus conclusiones
- La versión final está bien balanceada
- Puedes explicar tus decisiones de diseño

---

## 🎖️ ACTIVIDAD BONUS: Presentación
**Dificultad: ⭐⭐ Intermedio**

### Tareas:
1. **Crear una presentación mostrando:**
   - Los cambios que hiciste
   - Cómo afectaron al gameplay
   - Qué aprendiste sobre programación

2. **Demostrar en vivo:**
   - Jugar tu versión modificada
   - Explicar las decisiones técnicas
   - Mostrar el antes y después

---

## 💡 Consejos para Profesores

### Para Principiantes:
- Comenzar con Actividades 1-2
- Enfocarse en modificar números y ver resultados
- Explicar la relación causa-efecto

### Para Intermedios:
- Actividades 3-5
- Introducir conceptos de game design
- Hablar sobre balanceo de juegos

### Para Avanzados:
- Actividades 6-7
- Modificar código Python real
- Conceptos de arquitectura de software

### Ideas de Extensión:
- Agregar más personajes
- Crear diferentes escenarios
- Implementar un sistema de torneos
- Agregar power-ups
- Crear un editor de personajes visual

---

## 🔍 Evaluación Sugerida

### Criterios de Evaluación:
1. **Funcionalidad** (40%): ¿Los cambios funcionan correctamente?
2. **Creatividad** (25%): ¿Son los cambios originales e interesantes?
3. **Balanceo** (20%): ¿El juego sigue siendo justo y divertido?
4. **Documentación** (15%): ¿Están bien explicados los cambios?

### Entregables:
- Archivos JSON modificados
- Screenshots del juego
- Documento explicando los cambios
- Video corto demostrando el juego (opcional)