# 🎮 **FIGHTER ACADEMY - Guía Completa para Estudiantes**

¡Bienvenido a **Fighter Academy**! En este proyecto aprenderás programación mientras modificas un juego de pelea súper divertido. 

## 🚀 **¿Qué vas a aprender?**

- ✅ Modificar archivos de configuración (JSON)
- ✅ Entender cómo funcionan los videojuegos
- ✅ Conceptos básicos de programación
- ✅ Crear y personalizar personajes
- ✅ Balancear mecánicas de juego

---

## 📋 **PASO 1: Preparar el Juego**

### 🔧 **Instalación**
1. Abre la **terminal** o **símbolo del sistema**
2. Navega a la carpeta del proyecto:
   ```bash
   cd "c:\Users\Sting\Documents\DRUMS\actividad duoc"
   ```
3. Ejecuta el instalador:
   ```bash
   install.bat
   ```
4. **¡Listo!** Ya puedes jugar

### 🎮 **Probar el Juego**
```bash
python main.py
```

### 🎯 **Controles del Juego**
| Acción | Jugador 1 | Jugador 2 |
|--------|-----------|-----------|
| Mover | `A` / `D` | `←` / `→` |
| Saltar | `W` | `↑` |
| Agacharse | `S` | `↓` |
| Atacar | `Espacio` | `Enter` |
| Seleccionar personaje | `1`, `2`, `3` | `7`, `8`, `9` |

**Otros controles:**
- `R` = Reiniciar
- `ESC` = Salir

---

## 🎯 **ACTIVIDADES PASO A PASO**

## 📊 **Actividad 1: Modificar Estadísticas Básicas** ⭐

**Objetivo:** Cambiar la vida, daño y velocidad de los personajes

### 🔧 **Paso a paso:**

1. **Abre el archivo de configuración:**
   - Archivo: `config/characters.json`
   - Usa cualquier editor de texto (Notepad++, VS Code, etc.)

2. **Encuentra el personaje "warrior":**
   ```json
   "warrior": {
       "name": "Guerrero",
       "health": 120,
       "damage": 25,
       "speed": 3,
       "color": [200, 50, 50]
   }
   ```

3. **Haz modificaciones:**
   ```json
   "warrior": {
       "name": "Guerrero",
       "health": 200,        ← Más vida
       "damage": 40,         ← Más daño
       "speed": 5,          ← Más velocidad
       "color": [200, 50, 50]
   }
   ```

4. **Guarda el archivo** y ejecuta: `python main.py`

### 🎯 **Experimenta con:**
- **Vida:** Entre 50 y 300
- **Daño:** Entre 10 y 50
- **Velocidad:** Entre 1 y 8

### ❓ **Preguntas para reflexionar:**
- ¿Qué pasa si un personaje tiene demasiada vida?
- ¿Cómo afecta la velocidad al gameplay?
- ¿Cuál sería un balance perfecto?

---

## 🎨 **Actividad 2: Personalizar Colores** ⭐

**Objetivo:** Cambiar los colores de los personajes

### 🔧 **Cómo funcionan los colores:**
Los colores usan formato **RGB** (Rojo, Verde, Azul):
- `[255, 0, 0]` = Rojo puro
- `[0, 255, 0]` = Verde puro  
- `[0, 0, 255]` = Azul puro
- `[255, 255, 0]` = Amarillo
- `[128, 0, 128]` = Morado

### 🎯 **Tu misión:**
1. Cambia el color del **Mago** a morado:
   ```json
   "mage": {
       "name": "Mago",
       "health": 80,
       "damage": 30,
       "speed": 4,
       "color": [128, 0, 128]    ← ¡Nuevo color!
   }
   ```

2. **Experimenta con combinaciones:**
   - Rosa: `[255, 192, 203]`
   - Naranja: `[255, 165, 0]`
   - Cyan: `[0, 255, 255]`

3. **Crea tu propia paleta de colores**

---

## ⚡ **Actividad 3: Habilidades Especiales** ⭐⭐

**Objetivo:** Activar poderes especiales para los personajes

### 🔧 **Habilidades disponibles:**

```json
"ninja": {
    "name": "Ninja",
    "health": 100,
    "damage": 20,
    "speed": 6,
    "color": [50, 200, 50],
    "abilities": {
        "double_jump": true,     ← Doble salto
        "dash": true,           ← Dash rápido
        "defense": 0.5          ← Reduce daño 50%
    }
}
```

### 🎯 **Experimentos sugeridos:**

1. **Ninja súper ágil:**
   ```json
   "abilities": {
       "double_jump": true,
       "dash": true,
       "defense": 0.3
   }
   ```

2. **Guerrero tanque:**
   ```json
   "abilities": {
       "double_jump": false,
       "dash": false,
       "defense": 0.7    ← Solo recibe 30% de daño
   }
   ```

3. **Mago volador:**
   ```json
   "abilities": {
       "double_jump": true,
       "dash": true,
       "defense": 0.9
   }
   ```

### 📚 **¿Cómo funcionan?**
- **double_jump:** Permite saltar dos veces
- **dash:** Movimiento rápido lateral
- **defense:** Número entre 0 y 1 (0 = invencible, 1 = daño normal)

---

## 🎛️ **Actividad 4: Configurar el Juego** ⭐⭐

**Objetivo:** Modificar las reglas del juego

### 🔧 **Archivo:** `config/game_settings.json`

```json
{
    "screen": {
        "width": 1000,
        "height": 600,
        "fps": 60
    },
    "physics": {
        "gravity": 0.8,      ← Fuerza de gravedad
        "jump_force": -15,   ← Fuerza de salto
        "friction": 0.85     ← Fricción del suelo
    },
    "gameplay": {
        "round_time": 60,    ← Tiempo de combate
        "ko_knockback": 10,  ← Knockback al atacar
        "respawn_time": 3
    }
}
```

### 🎯 **Experimentos divertidos:**

1. **Modo Luna (poca gravedad):**
   ```json
   "gravity": 0.3,
   "jump_force": -20
   ```

2. **Modo rápido:**
   ```json
   "round_time": 30,
   "fps": 90
   ```

3. **Modo épico (knockback fuerte):**
   ```json
   "ko_knockback": 25
   ```

---

## 🆕 **Actividad 5: Crear Tu Propio Personaje** ⭐⭐⭐

**Objetivo:** Diseñar un personaje completamente nuevo

### 🔧 **Paso a paso:**

1. **Abre:** `config/characters.json`

2. **Agrega tu personaje** al final (antes del `}`):

```json
"dragon": {
    "name": "Dragón",
    "health": 150,
    "damage": 35,
    "speed": 4,
    "color": [255, 140, 0],
    "abilities": {
        "double_jump": true,
        "dash": false,
        "defense": 0.6
    },
    "attack": {
        "range": 80,
        "knockback": 15,
        "cooldown": 20
    },
    "sprite": {
        "width": 40,
        "height": 60
    }
}
```

3. **Personaliza todos los valores:**
   - Nombre único
   - Estadísticas balanceadas
   - Color distintivo
   - Habilidades especiales

### 🎯 **Ideas de personajes:**

**🔥 Demonio de Fuego:**
- Mucha vida, daño alto, lento
- Color rojo intenso
- Sin doble salto, alta defensa

**⚡ Rayo Eléctrico:**
- Poca vida, velocidad extrema
- Color amarillo brillante
- Doble salto + dash

**🧊 Espíritu de Hielo:**
- Vida media, ataques a distancia
- Color azul claro
- Ataques con largo alcance

---

## 💻 **Actividad 6: Modificar Código Python** ⭐⭐⭐

**Objetivo:** Hacer cambios directos en el código

### ⚠️ **¡IMPORTANTE!**
Antes de modificar código, **haz backup**:
```bash
python validate.py --backup
```

### 🔧 **Modificaciones sencillas:**

1. **Cambiar mensajes del juego** (`src/game.py`):
   ```python
   # Busca esta línea (aprox. línea 200):
   font.render("¡PELEA!", True, (255, 255, 255))
   
   # Cámbiala por:
   font.render("¡BATALLA ÉPICA!", True, (255, 255, 255))
   ```

2. **Modificar la pantalla de selección** (`src/game.py`):
   ```python
   # Busca (aprox. línea 180):
   text = font.render("Presiona 1, 2, 3", True, (255, 255, 255))
   
   # Cámbiala por:
   text = font.render("Elige tu luchador", True, (255, 255, 255))
   ```

3. **Cambiar velocidad de ataque** (`src/character.py`):
   ```python
   # Busca (aprox. línea 150):
   if self.attack_cooldown <= 0:
   
   # Y modifica la línea donde se resetea:
   self.attack_cooldown = 30  # Cambia este número
   ```

### 🎯 **Efectos de los cambios:**
- **Números más altos** = Ataque más lento
- **Números más bajos** = Ataque más rápido

---

## 🔍 **Actividad 7: Testing y Balanceo** ⭐⭐⭐

**Objetivo:** Crear versiones balanceadas y documentar cambios

### 🔧 **Proceso de testing:**

1. **Valida tu configuración:**
   ```bash
   python validate.py
   ```

2. **Prueba todas las combinaciones:**
   - Guerrero vs Mago
   - Mago vs Ninja  
   - Ninja vs Guerrero
   - Tu personaje vs todos

3. **Documenta los resultados:**
   Crea un archivo `mis_modificaciones.txt`:
   ```
   PERSONAJE: Guerrero
   CAMBIOS REALIZADOS:
   - Vida: 120 → 150
   - Daño: 25 → 30
   - Velocidad: 3 → 4
   
   RESULTADO:
   - Más equilibrado contra el Mago
   - Sigue siendo lento pero resistente
   - Combates más emocionantes
   
   PRÓXIMAS MEJORAS:
   - Quizás reducir un poco el daño
   - Probar con doble salto activado
   ```

### 🎯 **Preguntas de evaluación:**
1. ¿Hay algún personaje demasiado fuerte?
2. ¿Los combates son divertidos o muy rápidos/lentos?
3. ¿Qué estrategias funcionan mejor?
4. ¿Cómo mejorarías el balance?

---

## 🔨 **HERRAMIENTAS ÚTILES**

### 🔍 **Validar configuración:**
```bash
python validate.py
```
*Te dice si hay errores en tus archivos JSON*

### 💾 **Hacer backup:**
```bash
python validate.py --backup
```
*Guarda una copia de seguridad de tu trabajo*

### 🎨 **Generar nuevos sprites:**
```bash
python generate_sprites.py
```
*Crea nuevas imágenes para personajes*

### 🔄 **Restaurar configuración original:**
```bash
python validate.py --restore
```
*Vuelve a la configuración inicial*

---

## 🏆 **DESAFÍOS ADICIONALES**

### 🥇 **Desafío Básico:** "El Personaje Perfecto"
Crea un personaje que pueda ganar contra los 3 originales pero que no sea demasiado fuerte.

### 🥈 **Desafío Intermedio:** "Modo Torneo"
Diseña 6 personajes diferentes, cada uno con una especialidad única.

### 🥉 **Desafío Avanzado:** "Modificar Mecánicas"
Cambia el código Python para agregar nuevas habilidades o mecánicas.

---

## ❓ **SOLUCIÓN DE PROBLEMAS**

### 🚫 **Error: "No se puede ejecutar pygame"**
**Solución:**
```bash
pip install pygame
```

### 🚫 **Error: "JSON malformado"**
**Solución:**
1. Ejecuta: `python validate.py`
2. Corrige los errores que te muestre
3. Recuerda usar comillas dobles `"` no simples `'`

### 🚫 **Error: "El juego se ve raro"**
**Solución:**
1. Verifica que los valores estén en rangos normales:
   - Vida: 50-300
   - Daño: 10-50  
   - Velocidad: 1-8
   - Colores: 0-255

### 🚫 **¡Se rompió todo!**
**Solución:**
```bash
python validate.py --restore
```

---

## 📚 **¿QUÉ APRENDISTE?**

Al completar estas actividades, ahora sabes:

✅ **Archivos de configuración:** Cómo separar datos de código  
✅ **Formato JSON:** Sintaxis y estructura de datos  
✅ **Game Design:** Balance y mecánicas de juego  
✅ **Debugging:** Encontrar y corregir errores  
✅ **Testing:** Probar y validar cambios  
✅ **Programación:** Conceptos básicos de código  

### 🚀 **Próximos pasos:**
- Aprende más Python con cursos online
- Experimenta con otros frameworks de juegos
- Crea tus propios proyectos desde cero
- ¡Comparte tu versión con amigos!

---

## 🎉 **¡FELICITACIONES!**

Has completado **Fighter Academy**. Ahora eres capaz de:
- Modificar juegos existentes
- Entender configuraciones de software
- Trabajar con archivos de datos
- Hacer testing básico
- Documentar tus cambios

**¡Estás listo para el siguiente nivel en programación!** 🚀

---

*¿Tienes preguntas? ¡Pregunta a tu profesor o compañeros!*  
*¿Encontraste un bug? ¡Perfecto! Aprender a encontrar errores es parte de programar.*