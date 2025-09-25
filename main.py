#!/usr/bin/env python3
"""
🥊 FIGHTER ACADEMY 🥊
Juego educativo de pelea para estudiantes

Controles:
- Jugador 1: WASD + Espacio
- Jugador 2: Flechas + Enter

¡Los estudiantes pueden modificar estadísticas en config/characters.json!
"""

import pygame
import sys
import os

# Agregar el directorio src al path para importar módulos
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from game import FighterGame

def main():
    """Función principal del juego"""
    print("=" * 50)
    print("🥊 BIENVENIDO A FIGHTER ACADEMY 🥊")
    print("=" * 50)
    print("📚 Juego educativo de programación")
    print("🎯 Los estudiantes pueden modificar:")
    print("   • Estadísticas de personajes (config/characters.json)")
    print("   • Configuración del juego (config/game_settings.json)")
    print("   • Colores, velocidades, daños, etc.")
    print("=" * 50)
    
    try:
        # Verificar que pygame esté instalado
        pygame.init()
        
        # Crear y ejecutar el juego
        game = FighterGame()
        game.run()
        
    except ImportError:
        print("❌ Error: pygame no está instalado")
        print("💡 Instala pygame con: pip install pygame")
        return 1
    except Exception as e:
        print(f"❌ Error ejecutando el juego: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())