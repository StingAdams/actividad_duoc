#!/usr/bin/env python3
"""
🔍 Validador de Configuración - Fighter Academy
Este script ayuda a los estudiantes a verificar que sus modificaciones son válidas.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from utils import validate_character_config, validate_game_config, create_backup

def main():
    print("=" * 50)
    print("🔍 VALIDADOR DE CONFIGURACIÓN")
    print("=" * 50)
    print()
    
    print("1. Validando configuración de personajes...")
    chars_ok = validate_character_config()
    print()
    
    print("2. Validando configuración del juego...")
    game_ok = validate_game_config()
    print()
    
    if chars_ok and game_ok:
        print("🎉 ¡Todo está correcto! Puedes ejecutar el juego.")
        print("   Comando: python main.py")
        
        # Crear backup automático
        print()
        print("3. Creando backup de tu configuración...")
        create_backup()
        
    else:
        print("❌ Hay errores en la configuración.")
        print("💡 Revisa los archivos JSON y corrige los errores.")
        print("📚 Consulta activities/student_modifications.md para ayuda.")
    
    print()
    print("=" * 50)
    input("Presiona Enter para salir...")

if __name__ == "__main__":
    main()