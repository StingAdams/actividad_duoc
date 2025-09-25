import pygame
import json
import os

class Character:
    """
    Clase que representa a un personaje del juego.
    Los estudiantes pueden modificar las estadísticas en config/characters.json
    """
    
    def __init__(self, character_type, x, y, player_number):
        self.character_type = character_type
        self.player_number = player_number
        
        # Cargar configuración del personaje
        self.load_character_config()
        
        # Posición y movimiento
        self.x = x
        self.y = y
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = True
        self.facing_right = True if player_number == 1 else False
        
        # Estados del personaje
        self.health = self.max_health
        self.is_attacking = False
        self.attack_timer = 0
        self.is_alive = True
        
        # Crear rectángulo para colisiones
        self.rect = pygame.Rect(x, y, self.width, self.height)
        
        print(f"🎮 Personaje creado: {self.name} (Jugador {player_number})")
        print(f"   💚 Vida: {self.health}")
        print(f"   ⚡ Velocidad: {self.speed}")
        print(f"   ⚔️  Daño: {self.attack_damage}")
    
    def load_character_config(self):
        """Carga la configuración del personaje desde el archivo JSON"""
        try:
            config_path = os.path.join("config", "characters.json")
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            char_data = config["characters"][self.character_type]
            
            # Información básica
            self.name = char_data["name"]
            self.color = char_data["color"]
            
            # Estadísticas (¡Aquí es donde los estudiantes modifican!)
            stats = char_data["stats"]
            self.max_health = stats["health"]
            self.speed = stats["speed"]
            self.attack_damage = stats["attack_damage"]
            self.attack_range = stats["attack_range"]
            self.attack_cooldown = stats["attack_cooldown"]
            
            # Sprite
            sprite_data = char_data["sprite"]
            self.width = sprite_data["width"]
            self.height = sprite_data["height"]
            self.sprite_file = sprite_data["sprite_file"]
            
            # Habilidades especiales
            abilities = char_data["special_abilities"]
            self.has_double_jump = abilities["has_double_jump"]
            self.has_dash = abilities["has_dash"]
            self.defense_boost = abilities["defense_boost"]
            self.double_jump_used = False
            
        except Exception as e:
            print(f"❌ Error cargando configuración: {e}")
            self.set_default_values()
    
    def set_default_values(self):
        """Valores por defecto si no se puede cargar la configuración"""
        self.name = "Personaje"
        self.color = [128, 128, 128]
        self.max_health = 100
        self.speed = 5
        self.attack_damage = 15
        self.attack_range = 30
        self.attack_cooldown = 500
        self.width = 40
        self.height = 60
        self.has_double_jump = False
        self.has_dash = False
        self.defense_boost = 1.0
    
    def update(self, dt, ground_level, stage_width, gravity):
        """Actualiza el estado del personaje cada frame"""
        if not self.is_alive:
            return
        
        # Aplicar gravedad
        if not self.on_ground:
            self.vel_y += gravity
        
        # Actualizar posición
        self.x += self.vel_x * dt / 16.67  # Normalizar por 60 FPS
        self.y += self.vel_y
        
        # Verificar colisión con el suelo
        if self.y >= ground_level - self.height:
            self.y = ground_level - self.height
            self.vel_y = 0
            self.on_ground = True
            self.double_jump_used = False
        else:
            self.on_ground = False
        
        # Límites de pantalla
        if self.x < 0:
            self.x = 0
        elif self.x > stage_width - self.width:
            self.x = stage_width - self.width
        
        # Actualizar rectángulo de colisión
        self.rect.x = self.x
        self.rect.y = self.y
        
        # Reducir velocidad horizontal (fricción)
        self.vel_x *= 0.8
        
        # Actualizar timer de ataque
        if self.attack_timer > 0:
            self.attack_timer -= dt
            if self.attack_timer <= 0:
                self.is_attacking = False
    
    def move_left(self):
        """Mover personaje a la izquierda"""
        if self.is_alive and not self.is_attacking:
            self.vel_x = -self.speed
            self.facing_right = False
    
    def move_right(self):
        """Mover personaje a la derecha"""
        if self.is_alive and not self.is_attacking:
            self.vel_x = self.speed
            self.facing_right = True
    
    def jump(self):
        """Hacer saltar al personaje"""
        if not self.is_alive:
            return
            
        if self.on_ground:
            self.vel_y = -12  # Fuerza de salto
            self.on_ground = False
        elif self.has_double_jump and not self.double_jump_used:
            self.vel_y = -10  # Segundo salto más débil
            self.double_jump_used = True
    
    def attack(self):
        """Realizar ataque"""
        if not self.is_alive or self.is_attacking or self.attack_timer > 0:
            return False
        
        self.is_attacking = True
        self.attack_timer = self.attack_cooldown
        print(f"⚔️ {self.name} ataca con {self.attack_damage} de daño!")
        return True
    
    def take_damage(self, damage):
        """Recibir daño"""
        if not self.is_alive:
            return
        
        # Aplicar boost de defensa
        actual_damage = int(damage * self.defense_boost)
        self.health -= actual_damage
        
        print(f"💥 {self.name} recibe {actual_damage} de daño! Vida: {self.health}")
        
        if self.health <= 0:
            self.health = 0
            self.is_alive = False
            print(f"💀 {self.name} ha sido derrotado!")
    
    def get_attack_rect(self):
        """Obtener rectángulo de ataque"""
        if not self.is_attacking:
            return None
        
        if self.facing_right:
            attack_x = self.x + self.width
        else:
            attack_x = self.x - self.attack_range
        
        return pygame.Rect(attack_x, self.y, self.attack_range, self.height)
    
    def draw(self, screen):
        """Dibujar el personaje en pantalla"""
        if not self.is_alive:
            # Personaje muerto - dibujar con transparencia
            color = [c // 2 for c in self.color]
        else:
            color = self.color
        
        # Dibujar cuerpo del personaje
        pygame.draw.rect(screen, color, (self.x, self.y, self.width, self.height))
        
        # Dibujar dirección (pequeño triángulo)
        if self.is_alive:
            if self.facing_right:
                points = [(self.x + self.width, self.y + 10), 
                         (self.x + self.width + 8, self.y + 15),
                         (self.x + self.width, self.y + 20)]
            else:
                points = [(self.x, self.y + 10), 
                         (self.x - 8, self.y + 15),
                         (self.x, self.y + 20)]
            pygame.draw.polygon(screen, (255, 255, 255), points)
        
        # Dibujar área de ataque si está atacando
        if self.is_attacking:
            attack_rect = self.get_attack_rect()
            if attack_rect:
                pygame.draw.rect(screen, (255, 255, 0), attack_rect, 2)
    
    def draw_health_bar(self, screen, x, y, width=200, height=20):
        """Dibujar barra de vida"""
        # Fondo de la barra
        pygame.draw.rect(screen, (100, 100, 100), (x, y, width, height))
        
        # Barra de vida
        health_percentage = max(0, self.health / self.max_health)
        health_width = int(width * health_percentage)
        
        # Color de la barra según la vida
        if health_percentage > 0.6:
            health_color = (0, 255, 0)  # Verde
        elif health_percentage > 0.3:
            health_color = (255, 255, 0)  # Amarillo
        else:
            health_color = (255, 0, 0)  # Rojo
        
        if health_width > 0:
            pygame.draw.rect(screen, health_color, (x, y, health_width, height))
        
        # Borde
        pygame.draw.rect(screen, (255, 255, 255), (x, y, width, height), 2)