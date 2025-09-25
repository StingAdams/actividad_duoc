import pygame
import json
import os
import sys
from character import Character

class FighterGame:
    """
    Clase principal del juego de pelea.
    Maneja la lógica del juego, renderizado y entrada del usuario.
    """
    
    def __init__(self):
        pygame.init()
        
        # Cargar configuración del juego
        self.load_game_config()
        
        # Inicializar pantalla
        self.screen = pygame.display.set_mode((self.window_width, self.window_height))
        pygame.display.set_caption(self.window_title)
        self.clock = pygame.time.Clock()
        
        # Estados del juego
        self.running = True
        self.game_state = "character_select"  # character_select, playing, game_over
        self.round_timer = self.round_time * 1000  # Convertir a milisegundos
        
        # Personajes
        self.characters = None
        self.player1_character = None
        self.player2_character = None
        
        # Fuente para texto
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        print("🎮 Fighter Academy iniciado!")
        print("📋 Instrucciones:")
        print("   - Selección: 1,2,3 (Jugador 1) y 7,8,9 (Jugador 2)")
        print("   - Controles en juego: WASD + Espacio (J1), Flechas + Enter (J2)")
    
    def load_game_config(self):
        """Cargar configuración del juego"""
        try:
            config_path = os.path.join("config", "game_settings.json")
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            # Configuración de ventana
            window = config["game"]["window"]
            self.window_width = window["width"]
            self.window_height = window["height"]
            self.window_title = window["title"]
            self.fps = window["fps"]
            
            # Configuración de gameplay
            gameplay = config["game"]["gameplay"]
            self.round_time = gameplay["round_time"]
            self.gravity = gameplay["gravity"]
            self.ground_level = gameplay["ground_level"]
            self.stage_width = gameplay["stage_width"]
            self.knockback_force = gameplay["knockback_force"]
            
            # Configuración visual
            visual = config["game"]["visual"]
            self.bg_color = visual["background_color"]
            self.health_bar_color = visual["health_bar_color"]
            self.health_bar_bg_color = visual["health_bar_bg_color"]
            self.show_debug = visual["show_debug_info"]
            
            # Controles
            controls = config["game"]["controls"]
            self.p1_controls = controls["player1"]
            self.p2_controls = controls["player2"]
            
        except Exception as e:
            print(f"❌ Error cargando configuración del juego: {e}")
            self.set_default_game_config()
    
    def set_default_game_config(self):
        """Configuración por defecto"""
        self.window_width = 800
        self.window_height = 600
        self.window_title = "Fighter Academy"
        self.fps = 60
        self.round_time = 60
        self.gravity = 0.5
        self.ground_level = 500
        self.stage_width = 800
        self.knockback_force = 10
        self.bg_color = [50, 150, 200]
        self.show_debug = True
    
    def load_available_characters(self):
        """Cargar lista de personajes disponibles"""
        try:
            config_path = os.path.join("config", "characters.json")
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            self.characters = list(config["characters"].keys())
            return True
        except Exception as e:
            print(f"❌ Error cargando personajes: {e}")
            return False
    
    def handle_character_select_events(self, event):
        """Manejar eventos en la pantalla de selección de personajes"""
        if event.type == pygame.KEYDOWN:
            # Jugador 1 - teclas 1, 2, 3
            if event.key == pygame.K_1:
                self.player1_character = "warrior"
            elif event.key == pygame.K_2:
                self.player1_character = "mage" 
            elif event.key == pygame.K_3:
                self.player1_character = "ninja"
            
            # Jugador 2 - teclas 7, 8, 9
            elif event.key == pygame.K_7:
                self.player2_character = "warrior"
            elif event.key == pygame.K_8:
                self.player2_character = "mage"
            elif event.key == pygame.K_9:
                self.player2_character = "ninja"
            
            # Si ambos jugadores han seleccionado, iniciar juego
            if self.player1_character and self.player2_character:
                self.start_fight()
    
    def start_fight(self):
        """Iniciar la pelea con los personajes seleccionados"""
        print(f"🥊 ¡Comienza la pelea!")
        print(f"   Jugador 1: {self.player1_character}")
        print(f"   Jugador 2: {self.player2_character}")
        
        # Crear personajes
        self.character1 = Character(self.player1_character, 100, 400, 1)
        self.character2 = Character(self.player2_character, 600, 400, 2)
        
        # Cambiar estado del juego
        self.game_state = "playing"
        self.round_timer = self.round_time * 1000
    
    def handle_playing_events(self, event):
        """Manejar eventos durante el juego"""
        if event.type == pygame.KEYDOWN:
            # Reiniciar juego
            if event.key == pygame.K_r:
                self.restart_game()
    
    def handle_input(self):
        """Manejar entrada continua del teclado durante el juego"""
        if self.game_state != "playing":
            return
        
        keys = pygame.key.get_pressed()
        
        # Controles Jugador 1 (WASD + Espacio)
        if self.character1.is_alive:
            if keys[pygame.K_a]:
                self.character1.move_left()
            if keys[pygame.K_d]:
                self.character1.move_right()
            if keys[pygame.K_w]:
                self.character1.jump()
            if keys[pygame.K_SPACE]:
                self.character1.attack()
        
        # Controles Jugador 2 (Flechas + Enter)
        if self.character2.is_alive:
            if keys[pygame.K_LEFT]:
                self.character2.move_left()
            if keys[pygame.K_RIGHT]:
                self.character2.move_right()
            if keys[pygame.K_UP]:
                self.character2.jump()
            if keys[pygame.K_RETURN]:
                self.character2.attack()
    
    def update_game_logic(self, dt):
        """Actualizar lógica del juego"""
        if self.game_state != "playing":
            return
        
        # Actualizar personajes
        self.character1.update(dt, self.ground_level, self.stage_width, self.gravity)
        self.character2.update(dt, self.ground_level, self.stage_width, self.gravity)
        
        # Verificar colisiones de ataque
        self.check_attack_collisions()
        
        # Actualizar timer del round
        self.round_timer -= dt
        
        # Verificar condiciones de fin de juego
        self.check_game_over()
    
    def check_attack_collisions(self):
        """Verificar si los ataques golpean al oponente"""
        # Ataque del jugador 1
        if self.character1.is_attacking:
            attack_rect = self.character1.get_attack_rect()
            if attack_rect and attack_rect.colliderect(self.character2.rect):
                self.character2.take_damage(self.character1.attack_damage)
                # Aplicar knockback
                if self.character1.facing_right:
                    self.character2.vel_x += self.knockback_force
                else:
                    self.character2.vel_x -= self.knockback_force
        
        # Ataque del jugador 2
        if self.character2.is_attacking:
            attack_rect = self.character2.get_attack_rect()
            if attack_rect and attack_rect.colliderect(self.character1.rect):
                self.character1.take_damage(self.character2.attack_damage)
                # Aplicar knockback
                if self.character2.facing_right:
                    self.character1.vel_x += self.knockback_force
                else:
                    self.character1.vel_x -= self.knockback_force
    
    def check_game_over(self):
        """Verificar si el juego ha terminado"""
        if (not self.character1.is_alive or 
            not self.character2.is_alive or 
            self.round_timer <= 0):
            self.game_state = "game_over"
    
    def draw_character_select(self):
        """Dibujar pantalla de selección de personajes"""
        self.screen.fill(self.bg_color)
        
        # Título
        title = self.font.render("FIGHTER ACADEMY", True, (255, 255, 255))
        title_rect = title.get_rect(center=(self.window_width // 2, 100))
        self.screen.blit(title, title_rect)
        
        # Instrucciones
        instructions = [
            "Selecciona tu personaje:",
            "",
            "JUGADOR 1:",
            "1 - Guerrero (Fuerte y resistente)",
            "2 - Mago (Ataques a distancia)",
            "3 - Ninja (Rápido y ágil)",
            "",
            "JUGADOR 2:",
            "7 - Guerrero",
            "8 - Mago", 
            "9 - Ninja"
        ]
        
        y_offset = 200
        for instruction in instructions:
            if instruction:
                text = self.small_font.render(instruction, True, (255, 255, 255))
                text_rect = text.get_rect(center=(self.window_width // 2, y_offset))
                self.screen.blit(text, text_rect)
            y_offset += 25
        
        # Mostrar selecciones actuales
        if self.player1_character:
            p1_text = f"Jugador 1: {self.player1_character.title()}"
            p1_surface = self.small_font.render(p1_text, True, (0, 255, 0))
            self.screen.blit(p1_surface, (50, 500))
        
        if self.player2_character:
            p2_text = f"Jugador 2: {self.player2_character.title()}"
            p2_surface = self.small_font.render(p2_text, True, (0, 255, 0))
            self.screen.blit(p2_surface, (450, 500))
    
    def draw_playing(self):
        """Dibujar pantalla de juego"""
        # Fondo
        self.screen.fill(self.bg_color)
        
        # Dibujar suelo
        pygame.draw.line(self.screen, (100, 100, 100), 
                        (0, self.ground_level), 
                        (self.stage_width, self.ground_level), 3)
        
        # Dibujar personajes
        self.character1.draw(self.screen)
        self.character2.draw(self.screen)
        
        # Barras de vida
        self.character1.draw_health_bar(self.screen, 50, 50)
        self.character2.draw_health_bar(self.screen, 550, 50)
        
        # Nombres de jugadores
        p1_name = self.small_font.render(f"P1: {self.character1.name}", True, (255, 255, 255))
        p2_name = self.small_font.render(f"P2: {self.character2.name}", True, (255, 255, 255))
        self.screen.blit(p1_name, (50, 25))
        self.screen.blit(p2_name, (550, 25))
        
        # Timer del round
        timer_seconds = max(0, int(self.round_timer / 1000))
        timer_text = self.font.render(f"Tiempo: {timer_seconds}", True, (255, 255, 255))
        timer_rect = timer_text.get_rect(center=(self.window_width // 2, 50))
        self.screen.blit(timer_text, timer_rect)
        
        # Información de debug
        if self.show_debug:
            debug_info = [
                f"P1 Pos: ({int(self.character1.x)}, {int(self.character1.y)})",
                f"P1 Vel: ({int(self.character1.vel_x)}, {int(self.character1.vel_y)})",
                f"P2 Pos: ({int(self.character2.x)}, {int(self.character2.y)})",
                f"P2 Vel: ({int(self.character2.vel_x)}, {int(self.character2.vel_y)})"
            ]
            
            for i, info in enumerate(debug_info):
                debug_surface = self.small_font.render(info, True, (255, 255, 0))
                self.screen.blit(debug_surface, (10, 100 + i * 20))
    
    def draw_game_over(self):
        """Dibujar pantalla de fin de juego"""
        self.screen.fill([30, 30, 30])
        
        # Determinar ganador
        winner = None
        if not self.character1.is_alive and self.character2.is_alive:
            winner = f"¡Jugador 2 ({self.character2.name}) Gana!"
        elif not self.character2.is_alive and self.character1.is_alive:
            winner = f"¡Jugador 1 ({self.character1.name}) Gana!"
        elif self.round_timer <= 0:
            if self.character1.health > self.character2.health:
                winner = f"¡Jugador 1 ({self.character1.name}) Gana por tiempo!"
            elif self.character2.health > self.character1.health:
                winner = f"¡Jugador 2 ({self.character2.name}) Gana por tiempo!"
            else:
                winner = "¡Empate!"
        else:
            winner = "¡Empate!"
        
        # Mostrar resultado
        winner_text = self.font.render(winner, True, (255, 255, 255))
        winner_rect = winner_text.get_rect(center=(self.window_width // 2, 250))
        self.screen.blit(winner_text, winner_rect)
        
        # Instrucciones
        restart_text = self.small_font.render("Presiona R para reiniciar", True, (200, 200, 200))
        restart_rect = restart_text.get_rect(center=(self.window_width // 2, 350))
        self.screen.blit(restart_text, restart_rect)
        
        quit_text = self.small_font.render("Presiona ESC para salir", True, (200, 200, 200))
        quit_rect = quit_text.get_rect(center=(self.window_width // 2, 380))
        self.screen.blit(quit_text, quit_rect)
    
    def restart_game(self):
        """Reiniciar el juego"""
        self.game_state = "character_select"
        self.player1_character = None
        self.player2_character = None
        self.character1 = None
        self.character2 = None
        print("🔄 Juego reiniciado")
    
    def run(self):
        """Bucle principal del juego"""
        if not self.load_available_characters():
            print("❌ No se pudieron cargar los personajes")
            return
        
        while self.running:
            dt = self.clock.tick(self.fps)
            
            # Manejar eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                
                # Eventos específicos por estado
                if self.game_state == "character_select":
                    self.handle_character_select_events(event)
                elif self.game_state == "playing":
                    self.handle_playing_events(event)
                elif self.game_state == "game_over":
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                        self.restart_game()
            
            # Manejar entrada continua
            self.handle_input()
            
            # Actualizar lógica del juego
            self.update_game_logic(dt)
            
            # Renderizar
            if self.game_state == "character_select":
                self.draw_character_select()
            elif self.game_state == "playing":
                self.draw_playing()
            elif self.game_state == "game_over":
                self.draw_game_over()
            
            pygame.display.flip()
        
        pygame.quit()
        print("👋 ¡Gracias por jugar Fighter Academy!")