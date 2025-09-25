import os
import json

def validate_character_config():
    """Valida que la configuración de personajes sea correcta"""
    try:
        config_path = os.path.join("config", "characters.json")
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        print("✅ Configuración de personajes válida")
        
        for char_name, char_data in config["characters"].items():
            print(f"   • {char_data['name']}: ❤️{char_data['stats']['health']} ⚡{char_data['stats']['speed']} ⚔️{char_data['stats']['attack_damage']}")
        
        return True
    except Exception as e:
        print(f"❌ Error en configuración: {e}")
        return False

def validate_game_config():
    """Valida que la configuración del juego sea correcta"""
    try:
        config_path = os.path.join("config", "game_settings.json")
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        print("✅ Configuración del juego válida")
        game_config = config["game"]
        print(f"   • Ventana: {game_config['window']['width']}x{game_config['window']['height']}")
        print(f"   • FPS: {game_config['window']['fps']}")
        print(f"   • Duración del round: {game_config['gameplay']['round_time']}s")
        
        return True
    except Exception as e:
        print(f"❌ Error en configuración del juego: {e}")
        return False

def create_backup():
    """Crear copia de seguridad de la configuración"""
    import shutil
    
    try:
        # Crear carpeta de backup si no existe
        backup_dir = "backup"
        if not os.path.exists(backup_dir):
            os.makedirs(backup_dir)
        
        # Copiar archivos de configuración
        shutil.copy2("config/characters.json", "backup/characters_backup.json")
        shutil.copy2("config/game_settings.json", "backup/game_settings_backup.json")
        
        print("✅ Backup creado en la carpeta 'backup/'")
        return True
    except Exception as e:
        print(f"❌ Error creando backup: {e}")
        return False

def restore_backup():
    """Restaurar configuración desde backup"""
    import shutil
    
    try:
        shutil.copy2("backup/characters_backup.json", "config/characters.json")
        shutil.copy2("backup/game_settings_backup.json", "config/game_settings.json")
        
        print("✅ Configuración restaurada desde backup")
        return True
    except Exception as e:
        print(f"❌ Error restaurando backup: {e}")
        return False

if __name__ == "__main__":
    print("🔧 Utilidades de Fighter Academy")
    print("-" * 30)
    
    validate_character_config()
    validate_game_config()
    create_backup()