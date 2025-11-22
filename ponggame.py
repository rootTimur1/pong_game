from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import NumericProperty, ReferenceListProperty, ObjectProperty
from kivy.vector import Vector
from kivy.clock import Clock
from random import randint

class PongPaddle(Widget):
    score = NumericProperty(0)

    def bounce_ball(self, ball):
        if self.collide_widget(ball):
            vx, vy = ball.velocity
            offset = (ball.center_y - self.center_y) / (self.height / 2)
            bounced = Vector(-vx, vy)
            velocity = bounced * 1.1
            ball.velocity = velocity.x, velocity.y + offset

class PongBall(Widget):
    velocity_x = NumericProperty(0)
    velocity_y = NumericProperty(0)
    velocity = ReferenceListProperty(velocity_x, velocity_y)

    def move(self):
        self.pos = Vector(*self.velocity) + self.pos

class PongGame(Widget):
    ball = ObjectProperty(None)
    player1 = ObjectProperty(None)
    player2 = ObjectProperty(None)

    def serve_ball(self, velocity=(4, 0)):
        if self.ball:
            self.ball.center = self.center
            self.ball.velocity = Vector(velocity[0], velocity[1]).rotate(randint(0, 360))

    def update(self, delta_time):
        if self.ball and self.player1 and self.player2:
            self.ball.move()

            self.player1.bounce_ball(self.ball)
            self.player2.bounce_ball(self.ball)

            if self.ball.y < 0 or self.ball.top > self.height:
                self.ball.velocity_y *= -1

            if self.ball.x < self.x:
                self.player2.score += 1
                self.serve_ball(velocity=(4, 0))

            if self.ball.x > self.width:
                self.player1.score += 1
                self.serve_ball(velocity=(-4, 0))


    def on_touch_move(self, touch):
        if self.player1 and self.player2:
            if touch.x < self.width / 3:
                self.player1.center_y = touch.y

            if touch.x > self.width / 3:
                self.player2.center_y = touch.y

class PongApp(App):
    def build(self):
        game = PongGame()
        Clock.schedule_once(lambda delta_time: game.serve_ball(), 0.1)
        Clock.schedule_interval(game.update, 1.0/60)
        return game
    
if __name__ == "__main__":
    PongApp().run()