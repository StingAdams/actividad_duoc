#!/usr/bin/env python3
"""
🎨 Generador de Sprites Simple - Fighter Academy
Crea sprites básicos para los personajes usando pygame
"""

import pygame
import os

def create_simple_sprite(character_name, color, width, height, filename):
    """Crear un sprite simple para un personaje"""
    
    # Crear superficie
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    if character_name == "warrior":
        # Guerrero - forma rectangular robusta
        pygame.draw.rect(surface, color, (5, 10, width-10, height-20))
        pygame.draw.rect(surface, (200, 200, 200), (width//2-2, 5, 4, 10))  # Casco
        pygame.draw.rect(surface, (139, 69, 19), (2, height//3, 6, height//3))  # Escudo
        pygame.draw.rect(surface, (139, 69, 19), (width-8, height//4, 6, height//2))  # Espada
        
    elif character_name == "mage":
        # Mago - forma más delgada con sombrero
        pygame.draw.rect(surface, color, (8, 15, width-16, height-25))
        pygame.draw.polygon(surface, (75, 0, 130), [(width//2, 0), (width//2-8, 15), (width//2+8, 15)])  # Sombrero
        pygame.draw.circle(surface, (255, 255, 0), (width//2, height//3), 3)  # Orbe mágico
        pygame.draw.rect(surface, (139, 69, 19), (width-6, height//6, 4, height//2))  # Bastón
        
    elif character_name == "ninja":
        # Ninja - forma ágil y delgada
        pygame.draw.rect(surface, color, (6, 12, width-12, height-22))
        pygame.draw.rect(surface, (50, 50, 50), (width//2-3, 8, 6, 8))  # Máscara
        pygame.draw.rect(surface, (200, 200, 200), (width-8, height//4, 4, height//4))  # Katana
        pygame.draw.rect(surface, (200, 200, 200), (2, height//3, 4, height//6))  # Shuriken
        
    else:
        # Sprite genérico
        pygame.draw.rect(surface, color, (4, 4, width-8, height-8))
    
    # Agregar ojos simples
    eye_y = height // 4
    pygame.draw.circle(surface, (255, 255, 255), (width//3, eye_y), 2)
    pygame.draw.circle(surface, (255, 255, 255), (2*width//3, eye_y), 2)
    pygame.draw.circle(surface, (0, 0, 0), (width//3, eye_y), 1)
    pygame.draw.circle(surface, (0, 0, 0), (2*width//3, eye_y), 1)
    
    return surface

def generate_all_sprites():
    """Generar sprites para todos los personajes"""
    pygame.init()
    
    # Crear directorio si no existe
    sprites_dir = os.path.join("assets", "sprites")
    if not os.path.exists(sprites_dir):
        os.makedirs(sprites_dir)
    
    # Definir personajes y sus características
    characters = {
        "warrior": {"color": (255, 100, 100), "size": (40, 60)},
        "mage": {"color": (100, 100, 255), "size": (35, 65)},
        "ninja": {"color": (100, 255, 100), "size": (35, 55)}
    }
    
    print("🎨 Generando sprites...")
    
    for char_name, char_data in characters.items():
        color = char_data["color"]
        width, height = char_data["size"]
        filename = f"{char_name}.png"
        filepath = os.path.join(sprites_dir, filename)
        
        # Crear sprite
        sprite = create_simple_sprite(char_name, color, width, height, filename)
        
        # Guardar sprite
        pygame.image.save(sprite, filepath)
        print(f"✅ Sprite creado: {filename}")
        
        # Crear versión más grande para mostrar
        big_sprite = pygame.transform.scale(sprite, (width*4, height*4))
        big_filename = f"{char_name}_preview.png"
        big_filepath = os.path.join(sprites_dir, big_filename)
        pygame.image.save(big_sprite, big_filepath)
    
    print()
    print("🎉 ¡Todos los sprites han sido generados!")
    print(f"📁 Ubicación: {sprites_dir}")
    print("💡 Los archivos *_preview.png son versiones grandes para ver mejor.")

def create_background():
    """Crear un fondo simple para el juego"""
    pygame.init()
    
    width, height = 800, 600
    background = pygame.Surface((width, height))
    
    # Degradado de cielo
    for y in range(height):
        color_intensity = int(255 * (1 - y / height))
        color = (50 + color_intensity//4, 150 + color_intensity//6, 200 + color_intensity//8)
        pygame.draw.line(background, color, (0, y), (width, y))
    
    # Agregar algunas nubes simples
    cloud_color = (255, 255, 255, 100)
    for i in range(5):
        x = i * 200 + 50
        y = 50 + (i % 3) * 30
        pygame.draw.ellipse(background, (200, 200, 255), (x, y, 80, 30))
        pygame.draw.ellipse(background, (200, 200, 255), (x+20, y-10, 60, 25))
    
    # Guardar fondo
    bg_path = os.path.join("assets", "background.png")
    pygame.image.save(background, bg_path)
    print(f"🖼️  Fondo creado: {bg_path}")

if __name__ == "__main__":
    print("🎨 Generador de Sprites - Fighter Academy")
    print("=" * 40)
    
    try:
        generate_all_sprites()
        create_background()
        
        print()
        print("✨ ¡Generación completa!")
        print("🎮 Ahora puedes ejecutar el juego con: python main.py")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Asegúrate de que pygame esté instalado: pip install pygame")
    
    input("\nPresiona Enter para salir...")