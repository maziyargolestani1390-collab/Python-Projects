import tkinter as tk
import random
import math
import time
WIDTH = 1100
HEIGHT = 700
FPS = 60
BG = "#07101c"
PANEL = "#0d1928"
WHITE = "#f4f8ff"
BLUE = "#45b9ff"
CYAN = "#52f0ff"
GREEN = "#55e58a"
GOLD = "#ffd45c"
RED = "#ff526d"
PURPLE = "#a970ff"
GROUND = "#18283a"


class Skybound:
    def __init__(self, root):
        self.root = root
        self.root.title("SKYBOUND")
        self.root.geometry(f"{WIDTH}x{HEIGHT}")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)

        self.canvas = tk.Canvas(
            root,
            width=WIDTH,
            height=HEIGHT,
            bg=BG,
            highlightthickness=0
        )
        self.canvas.pack()

        self.keys = set()
        self.running = True
        self.paused = False
        self.game_over = False
        self.win = False

        self.score = 0
        self.coins = 0
        self.level = 1
        self.lives = 3

        self.camera_x = 0
        self.level_width = 4200

        self.last_time = time.perf_counter()

        self.player = {
            "x": 120,
            "y": 450,
            "w": 32,
            "h": 46,
            "vx": 0,
            "vy": 0,
            "speed": 330,
            "jump": 690,
            "grounded": False,
            "invincible": 0
        }

        self.platforms = []
        self.coins_list = []
        self.enemies = []
        self.projectiles = []
        self.particles = []
        self.texts = []

        self.goal = {
            "x": self.level_width - 170,
            "y": 330,
            "w": 55,
            "h": 100
        }

        self.create_level()
        self.bind_events()
        self.game_loop()
    @staticmethod
    def clamp(value, minimum, maximum):
        return max(minimum, min(maximum, value))
    @staticmethod
    def overlap(a, b):
        return (
            a["x"] < b["x"] + b["w"]
            and
            a["x"] + a["w"] > b["x"]
            and
            a["y"] < b["y"] + b["h"]
            and
            a["y"] + a["h"] > b["y"]
        )
    def bind_events(self):
        self.root.bind("<KeyPress>", self.key_press)
        self.root.bind("<KeyRelease>", self.key_release)
        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close
        )
    def key_press(self, event):
        key = event.keysym.lower()
        self.keys.add(key)
        if key in ("space", "w", "up"):
            self.jump()
        elif key == "p" and not self.game_over and not self.win:
            self.paused = not self.paused
        elif key == "r" and (self.game_over or self.win):
            self.reset()
        elif key == "escape":
            self.close()
    def key_release(self, event):
        self.keys.discard(
            event.keysym.lower()
        )
    def close(self):
        self.running = False
        self.root.destroy()
    def create_level(self):
        self.platforms = [
            {"x": 0, "y": 610, "w": 620, "h": 90},
            {"x": 700, "y": 610, "w": 500, "h": 90},
            {"x": 1280, "y": 610, "w": 520, "h": 90},
            {"x": 1900, "y": 610, "w": 500, "h": 90},
            {"x": 2500, "y": 610, "w": 550, "h": 90},
            {"x": 3150, "y": 610, "w": 1050, "h": 90},

            {"x": 300, "y": 500, "w": 170, "h": 25},
            {"x": 790, "y": 490, "w": 160, "h": 25},
            {"x": 1050, "y": 400, "w": 170, "h": 25},
            {"x": 1380, "y": 500, "w": 180, "h": 25},
            {"x": 1640, "y": 420, "w": 160, "h": 25},
            {"x": 1980, "y": 500, "w": 170, "h": 25},
            {"x": 2250, "y": 410, "w": 150, "h": 25},
            {"x": 2600, "y": 480, "w": 180, "h": 25},
            {"x": 2910, "y": 390, "w": 170, "h": 25},
            {"x": 3300, "y": 500, "w": 190, "h": 25},
            {"x": 3650, "y": 420, "w": 180, "h": 25}
        ]
        coin_positions = [
            (350, 455),
            (430, 455),
            (830, 445),
            (1110, 355),
            (1430, 455),
            (1690, 375),
            (2030, 455),
            (2300, 365),
            (2650, 435),
            (2960, 345),
            (3350, 455),
            (3700, 375),
            (3850, 550),
            (3970, 550)
        ]
        self.coins_list = [
            {
                "x": x,
                "y": y,
                "w": 18,
                "h": 18,
                "collected": False,
                "phase": random.uniform(0, math.pi * 2)
            }
            for x, y in coin_positions
        ]
        self.enemies = [
            self.enemy(470, 565, 26, 35, 100, RED),
            self.enemy(900, 445, 28, 45, 120, PURPLE),
            self.enemy(1450, 555, 30, 35, 110, RED),
            self.enemy(1750, 555, 28, 35, 120, PURPLE),
            self.enemy(2080, 555, 30, 35, 130, RED),
            self.enemy(2700, 435, 28, 35, 140, RED),
            self.enemy(3400, 555, 32, 40, 160, PURPLE),
            self.enemy(3780, 555, 30, 35, 180, RED)
        ]
    def enemy(
        self,
        x,
        y,
        w,
        h,
        speed,
        color
    ):
        support = next(
            (
                platform for platform in self.platforms
                if 0 <= platform["y"] - (y + h) <= 30
                and x + w > platform["x"]
                and x < platform["x"] + platform["w"]
            ),
            None,
        )
        patrol_left = (
            support["x"] if support else max(0, x - 100)
        )
        patrol_right = (
            support["x"] + support["w"] - w
            if support else min(self.level_width - w, x + 100)
        )
        return {
            "x": x,
            "y": y,
            "w": w,
            "h": h,
            "speed": speed,
            "vx": speed,
            "patrol_left": patrol_left,
            "patrol_right": max(patrol_left, patrol_right),
            "vy": 0,
            "color": color,
            "alive": True
        }
    def reset(self):
        self.score = 0
        self.coins = 0
        self.lives = 3
        self.camera_x = 0
        self.game_over = False
        self.win = False
        self.paused = False
        self.player.update({
            "x": 120,
            "y": 450,
            "vx": 0,
            "vy": 0,
            "grounded": False,
            "invincible": 0
        })
        self.create_level()
    def jump(self):
        if (
            not self.paused
            and not self.game_over
            and not self.win
            and self.player["grounded"]
        ):
            self.player["vy"] = -self.player["jump"]
            self.player["grounded"] = False

            self.burst(
                self.player["x"] + 16,
                self.player["y"] + 45,
                8,
                CYAN
            )
    def update_player(self, dt):
        p = self.player
        left = (
            "a" in self.keys
            or "left" in self.keys
        )
        right = (
            "d" in self.keys
            or "right" in self.keys
        )
        if left:
            p["vx"] -= p["speed"] * 5 * dt
        if right:
            p["vx"] += p["speed"] * 5 * dt
        if not left and not right:
            p["vx"] *= 0.82 ** (dt * 60)
        p["vx"] = self.clamp(
            p["vx"],
            -p["speed"],
            p["speed"]
        )
        p["vy"] += 1550 * dt
        old_y = p["y"]
        p["x"] += p["vx"] * dt
        p["y"] += p["vy"] * dt
        p["grounded"] = False
        if p["x"] < 0:
            p["x"] = 0
            p["vx"] = 0
        if p["x"] > self.level_width - p["w"]:
            p["x"] = self.level_width - p["w"]
        for platform in self.platforms:
            horizontal = (
                p["x"] + p["w"] > platform["x"]
                and
                p["x"] < platform["x"] + platform["w"]
            )
            falling = p["vy"] >= 0
            crossed = (
                old_y + p["h"] <= platform["y"]
                and
                p["y"] + p["h"] >= platform["y"]
            )
            if horizontal and falling and crossed:
                p["y"] = platform["y"] - p["h"]
                p["vy"] = 0
                p["grounded"] = True
        if p["y"] > HEIGHT + 150:
            self.lose_life()
        p["invincible"] = max(
            0,
            p["invincible"] - dt
        )
    def update_enemies(self, dt):
        p = self.player
        for enemy in self.enemies:
            if not enemy["alive"]:
                continue
            enemy["x"] += enemy["vx"] * dt
            if enemy["x"] <= enemy["patrol_left"]:
                enemy["x"] = enemy["patrol_left"]
                enemy["vx"] = abs(enemy["speed"])
            elif enemy["x"] >= enemy["patrol_right"]:
                enemy["x"] = enemy["patrol_right"]
                enemy["vx"] = -abs(enemy["speed"])
            if self.overlap(p, enemy):
                if p["vy"] > 100 and p["y"] + p["h"] - 10 < enemy["y"]:
                    enemy["alive"] = False
                    p["vy"] = -470
                    self.score += 150
                    self.burst(
                        enemy["x"] + enemy["w"] / 2,
                        enemy["y"] + enemy["h"] / 2,
                        18,
                        enemy["color"]
                    )
                    self.text(
                        enemy["x"],
                        enemy["y"] - 20,
                        "+150",
                        GOLD
                    )
                elif p["invincible"] <= 0:
                    self.lose_life()
    def update_coins(self):
        for coin in self.coins_list:
            if coin["collected"]:
                continue
            if self.overlap(
                self.player,
                coin
            ):
                coin["collected"] = True
                self.coins += 1
                self.score += 100
                self.burst(
                    coin["x"] + 9,
                    coin["y"] + 9,
                    10,
                    GOLD
                )
                self.text(
                    coin["x"],
                    coin["y"] - 15,
                    "+100",
                    GOLD
                )
    def update_goal(self):
        if self.overlap(
            self.player,
            self.goal
        ):
            self.win = True
            self.score += 1000
            self.burst(
                self.goal["x"] + 25,
                self.goal["y"] + 50,
                60,
                GOLD
            )
    def lose_life(self):
        if self.player["invincible"] > 0:
            return
        self.lives -= 1
        self.burst(
            self.player["x"] + 16,
            self.player["y"] + 22,
            25,
            RED
        )
        if self.lives <= 0:
            self.game_over = True
            return
        self.player["x"] = max(
            120,
            self.player["x"] - 250
        )
        self.player["y"] = 300
        self.player["vx"] = 0
        self.player["vy"] = 0
        self.player["invincible"] = 2.0
    def burst(
        self,
        x,
        y,
        amount,
        color
    ):
        for _ in range(amount):
            angle = random.uniform(
                0,
                math.pi * 2
            )
            speed = random.uniform(
                60,
                260
            )

            self.particles.append({
                "x": x,
                "y": y,
                "vx": math.cos(angle) * speed,
                "vy": math.sin(angle) * speed,
                "life": random.uniform(
                    0.3,
                    0.8
                ),
                "size": random.uniform(
                    2,
                    5
                ),
                "color": color
            })
    def update_particles(self, dt):
        for particle in self.particles[:]:
            particle["x"] += (
                particle["vx"] * dt
            )
            particle["y"] += (
                particle["vy"] * dt
            )
            particle["vy"] += 300 * dt
            particle["life"] -= dt
            if particle["life"] <= 0:
                self.particles.remove(
                    particle
                )
    def text(
        self,
        x,
        y,
        value,
        color
    ):
        self.texts.append({
            "x": x,
            "y": y,
            "value": value,
            "color": color,
            "life": 0.8
        })
    def update_texts(self, dt):
        for item in self.texts[:]:
            item["y"] -= 45 * dt
            item["life"] -= dt
            if item["life"] <= 0:
                self.texts.remove(item)
    def update_camera(self):
        target = (
            self.player["x"]
            - WIDTH * 0.35
        )
        self.camera_x += (
            target - self.camera_x
        ) * 0.12
        self.camera_x = self.clamp(
            self.camera_x,
            0,
            self.level_width - WIDTH
        )
    def world_x(self, x):
        return x - self.camera_x
    def draw_background(self):
        self.canvas.delete("all")
        self.canvas.create_rectangle(
            0,
            0,
            WIDTH,
            HEIGHT,
            fill=BG,
            outline=""
        )
        self.canvas.create_oval(
            780,
            90,
            900,
            210,
            fill="#17263d",
            outline=""
        )
        for x in range(
            -300,
            self.level_width,
            500
        ):
            sx = self.world_x(x)
            self.canvas.create_oval(
                sx,
                180,
                sx + 150,
                230,
                fill="#0c1b2c",
                outline=""
            )
            self.canvas.create_oval(
                sx + 50,
                155,
                sx + 200,
                235,
                fill="#0c1b2c",
                outline=""
            )
        random.seed(10)
        for _ in range(100):
            x = random.randint(
                0,
                self.level_width
            )

            y = random.randint(
                30,
                300
            )
            sx = self.world_x(x)
            if -5 < sx < WIDTH + 5:
                self.canvas.create_oval(
                    sx,
                    y,
                    sx + 2,
                    y + 2,
                    fill="#7894ad",
                    outline=""
                )
        random.seed()
    def draw_platforms(self):
        for platform in self.platforms:
            x = self.world_x(
                platform["x"]
            )
            if (
                x + platform["w"] < 0
                or x > WIDTH
            ):
                continue
            self.canvas.create_rectangle(
                x,
                platform["y"],
                x + platform["w"],
                platform["y"] + platform["h"],
                fill=GROUND,
                outline="#294762",
                width=2
            )
            self.canvas.create_rectangle(
                x,
                platform["y"],
                x + platform["w"],
                platform["y"] + 6,
                fill=CYAN,
                outline=""
            )
    def draw_coins(self):
        for coin in self.coins_list:
            if coin["collected"]:
                continue
            x = self.world_x(
                coin["x"]
            )
            y = coin["y"]
            if x < -30 or x > WIDTH + 30:
                continue
            self.canvas.create_oval(
                x - 3,
                y - 3,
                x + 21,
                y + 21,
                outline="#765b1c",
                width=2
            )
            self.canvas.create_oval(
                x,
                y,
                x + 18,
                y + 18,
                fill=GOLD,
                outline=WHITE,
                width=1
            )
            self.canvas.create_text(
                x + 9,
                y + 9,
                text="$",
                fill="#8d6c12",
                font=("Segoe UI", 9, "bold")
            )
    def draw_enemies(self):
        for enemy in self.enemies:
            if not enemy["alive"]:
                continue
            x = self.world_x(
                enemy["x"]
            )
            y = enemy["y"]
            if x < -50 or x > WIDTH + 50:
                continue
            self.canvas.create_rectangle(
                x,
                y,
                x + enemy["w"],
                y + enemy["h"],
                fill=enemy["color"],
                outline=WHITE,
                width=2
            )

            self.canvas.create_oval(
                x + 6,
                y + 8,
                x + 12,
                y + 14,
                fill=WHITE,
                outline=""
            )
            self.canvas.create_oval(
                x + enemy["w"] - 12,
                y + 8,
                x + enemy["w"] - 6,
                y + 14,
                fill=WHITE,
                outline=""
            )
    def draw_goal(self):
        x = self.world_x(
            self.goal["x"]
        )
        y = self.goal["y"]
        self.canvas.create_rectangle(
            x,
            y,
            x + self.goal["w"],
            y + self.goal["h"],
            fill="#132638",
            outline=GOLD,
            width=3
        )
        self.canvas.create_text(
            x + self.goal["w"] / 2,
            y + 48,
            text="★",
            fill=GOLD,
            font=("Segoe UI", 34, "bold")
        )
        self.canvas.create_text(
            x + self.goal["w"] / 2,
            y - 15,
            text="EXIT",
            fill=GOLD,
            font=("Segoe UI", 10, "bold")
        )
    def draw_player(self):
        p = self.player
        x = self.world_x(
            p["x"]
        )
        y = p["y"]
        if p["invincible"] > 0:
            if int(
                p["invincible"] * 12
            ) % 2 == 0:
                return
        self.canvas.create_polygon(
            x + 5,
            y + 18,
            x - 12,
            y + 43,
            x + 8,
            y + 38,
            fill=PURPLE,
            outline=""
        )
        self.canvas.create_rectangle(
            x + 6,
            y + 13,
            x + 27,
            y + 43,
            fill=BLUE,
            outline=WHITE,
            width=2
        )
        self.canvas.create_oval(
            x + 6,
            y,
            x + 27,
            y + 21,
            fill="#ffd6b0",
            outline=WHITE,
            width=1
        )
        self.canvas.create_arc(
            x + 5,
            y - 2,
            x + 28,
            y + 18,
            start=0,
            extent=180,
            fill="#172238",
            outline=""
        )
        self.canvas.create_oval(
            x + 12,
            y + 9,
            x + 15,
            y + 12,
            fill="#111827",
            outline=""
        )
        self.canvas.create_oval(
            x + 20,
            y + 9,
            x + 23,
            y + 12,
            fill="#111827",
            outline=""
        )
        self.canvas.create_rectangle(
            x + 5,
            y + 40,
            x + 15,
            y + 46,
            fill="#101923",
            outline=""
        )

        self.canvas.create_rectangle(
            x + 19,
            y + 40,
            x + 29,
            y + 46,
            fill="#101923",
            outline=""
        )
    def draw_particles(self):
        for p in self.particles:
            x = self.world_x(
                p["x"]
            )
            size = p["size"]
            self.canvas.create_oval(
                x - size,
                p["y"] - size,
                x + size,
                p["y"] + size,
                fill=p["color"],
                outline=""
            )
    def draw_texts(self):
        for item in self.texts:
            self.canvas.create_text(
                self.world_x(item["x"]),
                item["y"],
                text=item["value"],
                fill=item["color"],
                font=("Segoe UI", 14, "bold")
            )
    def draw_hud(self):
        self.canvas.create_rectangle(
            25,
            22,
            370,
            115,
            fill=PANEL,
            outline="#27445d",
            width=2
        )
        self.canvas.create_text(
            48,
            48,
            text="SKYBOUND",
            anchor="w",
            fill=WHITE,
            font=("Segoe UI", 22, "bold")
        )
        self.canvas.create_text(
            48,
            82,
            text=f"SCORE  {self.score:,}",
            anchor="w",
            fill=CYAN,
            font=("Segoe UI", 12, "bold")
        )
        self.canvas.create_text(
            190,
            82,
            text=f"COINS  {self.coins}",
            anchor="w",
            fill=GOLD,
            font=("Segoe UI", 12, "bold")
        )
        self.canvas.create_text(
            285,
            82,
            text=f" {self.lives}",
            anchor="w",
            fill=RED,
            font=("Segoe UI", 12, "bold")
        )
        progress = self.clamp(
            self.player["x"] / self.level_width,
            0,
            1
        )
        self.canvas.create_rectangle(
            430,
            32,
            770,
            42,
            fill="#101b28",
            outline="#29415a"
        )
        self.canvas.create_rectangle(
            430,
            32,
            430 + 340 * progress,
            42,
            fill=CYAN,
            outline=""
        )
        self.canvas.create_text(
            600,
            57,
            text="REACH THE EXIT",
            fill="#8fa5b9",
            font=("Segoe UI", 9, "bold")
        )
        self.canvas.create_text(
            WIDTH - 25,
            HEIGHT - 25,
            text="A/D or ←/→ MOVE   •   SPACE JUMP   •   P PAUSE   •   R RESTART",
            anchor="e",
            fill="#61798f",
            font=("Segoe UI", 10)
        )
    def overlay(
        self,
        title,
        subtitle,
        title_color
    ):
        self.canvas.create_rectangle(
            0,
            0,
            WIDTH,
            HEIGHT,
            fill="#02050a",
            stipple="gray50",
            outline=""
        )
        self.canvas.create_text(
            WIDTH / 2,
            HEIGHT / 2 - 60,
            text=title,
            fill=title_color,
            font=("Segoe UI", 52, "bold")
        )
        self.canvas.create_text(
            WIDTH / 2,
            HEIGHT / 2 + 10,
            text=subtitle,
            fill=WHITE,
            font=("Segoe UI", 17, "bold")
        )
        self.canvas.create_text(
            WIDTH / 2,
            HEIGHT / 2 + 65,
            text="PRESS R TO PLAY AGAIN",
            fill=GOLD,
            font=("Segoe UI", 13, "bold")
        )
        self.canvas.create_text(
            WIDTH / 2,
            HEIGHT / 2 + 105,
            text="ESC TO EXIT",
            fill="#657d94",
            font=("Segoe UI", 10)
        )
    def draw_pause(self):
        self.overlay(
            "PAUSED",
            "PRESS P TO CONTINUE",
            CYAN
        )
    def draw_game_over(self):
        self.overlay(
            "GAME OVER",
            f"FINAL SCORE  {self.score:,}",
            RED
        )
    def draw_win(self):
        self.overlay(
            "VICTORY!",
            f"YOU ESCAPED  •  SCORE {self.score:,}",
            GOLD
        )
    def update(self, dt):
        self.update_particles(dt)
        self.update_texts(dt)
        if self.paused or self.game_over or self.win:
            return
        self.update_player(dt)
        self.update_enemies(dt)
        self.update_coins()
        self.update_goal()
        self.update_camera()
    def game_loop(self):
        if not self.running:
            return
        now = time.perf_counter()
        dt = min(
            now - self.last_time,
            0.05
        )
        self.last_time = now
        self.update(dt)
        self.draw_background()
        self.draw_platforms()
        self.draw_coins()
        self.draw_goal()
        self.draw_enemies()
        self.draw_particles()
        self.draw_player()
        self.draw_texts()
        self.draw_hud()
        if self.paused:
            self.draw_pause()
        elif self.game_over:
            self.draw_game_over()
        elif self.win:
            self.draw_win()
        self.root.after(
            max(1, int(1000 / FPS)),
            self.game_loop
        )

def main():
    root = tk.Tk()
    Skybound(root)
    root.mainloop()


if __name__ == "__main__":
    main()
