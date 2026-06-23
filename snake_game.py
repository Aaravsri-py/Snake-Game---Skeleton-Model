import pygame
import math 
import sys 


BG_COLOR = (0, 0, 0)
REPTILE_COLOR = (255, 255, 255)
MOVE_SPEED = 5.0 
ROTATION_SPEED = 0.08 
FPS = 144
NUM_SEGMENTS = 50
SEG_LENGTH = 20

def run_game():
    pygame.init()
    screen = pygame.display.set_mode((1000 , 800))
    clock = pygame.time.Clock()
    pygame.display.set_caption("Snake Game - Skeletal Model")

    class Segment:
        def __init__(self, x, y):
            self.pos = pygame.Vector2(x ,y)
            self.angle = 0


        def follow(self, target):
            dir_vec = target - self.pos 
            self.angle = math.atan2(dir_vec.y, dir_vec.x)
            if dir_vec.length() > SEG_LENGTH:
                dir_vec.scale_to_length(SEG_LENGTH)
                self.pos = target - dir_vec

    segments = [Segment(500,400) for _ in range(NUM_SEGMENTS)]             
    head_pos = pygame.Vector2(500, 400)
    head_angle = 0
    anim_timer = 0

    def draw_skeletal_face(surface, pos, angle):
        forward = pygame.Vector2(math.cos(angle), math.sin(angle))
        side = pygame.Vector2(-forward.y, forward.x)
        pygame.draw.circle(surface, REPTILE_COLOR, (int(pos.x), int(pos.y)), 10, 2)
        snout = pos + forward * 22
        pygame.draw.line(surface, REPTILE_COLOR, pos, snout, 2)
        pygame.draw.circle(surface, REPTILE_COLOR, (int(pos.x + side.x*7), int(pos.y + side.y*7)), 2)
        pygame.draw.circle(surface, REPTILE_COLOR, (int(pos.x - side.x*7), int(pos.y - side.y*7)), 2)

    def draw_leg(surface, pos, angle, side_dir, timer, leg_index):
        run_offset = math.sin(timer * 0.2 + leg_index) * 0.7
        joint_angle = angle + (math.pi / 2 * side_dir) + run_offset
        knee = pos + pygame.Vector2(math.cos(joint_angle), math.sin(joint_angle)) * 25
        v_spread = 0.4 
        v_left = knee + pygame.Vector2(math.cos(joint_angle + v_spread), math.sin(joint_angle + v_spread)) * 15
        v_right = knee + pygame.Vector2(math.cos(joint_angle - v_spread), math.sin(joint_angle - v_spread)) * 15
        v_tip = knee + pygame.Vector2(math.cos(joint_angle), math.sin(joint_angle)) * 30
        pygame.draw.line(surface, REPTILE_COLOR, pos, knee, 2)
        pygame.draw.line(surface, REPTILE_COLOR, knee, v_left, 2)
        pygame.draw.line(surface, REPTILE_COLOR, knee, v_right, 2)
        pygame.draw.line(surface, REPTILE_COLOR, v_left, v_tip, 1)
        pygame.draw.line(surface, REPTILE_COLOR, v_right, v_tip, 1)

    running = True
    while running:
        screen.fill(BG_COLOR)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
        target_dir = mouse_pos - head_pos
        
        if target_dir.length() > 10:  
            desired_angle = math.atan2(target_dir.y, target_dir.x)
            angle_diff = (desired_angle - head_angle + math.pi) % (2 * math.pi) - math.pi
            head_angle += angle_diff * ROTATION_SPEED
            move_vec = pygame.Vector2(math.cos(head_angle), math.sin(head_angle)) * MOVE_SPEED
            head_pos += move_vec
            anim_timer += 1

        segments[0].follow(head_pos)
    
        for i in range(1, len(segments)):
            segments[i].follow(segments[i-1].pos)

       
        for i, seg in enumerate(segments):
            rib_width = max(2, 25 - (i * 0.6))
            perp_angle = seg.angle + math.pi / 2
            p1 = seg.pos + pygame.Vector2(math.cos(perp_angle), math.sin(perp_angle)) * rib_width
            p2 = seg.pos - pygame.Vector2(math.cos(perp_angle), math.sin(perp_angle)) * rib_width
            pygame.draw.line(screen, REPTILE_COLOR, p1, p2, 1)

            if i in [8, 18, 28]: 
                draw_leg(screen, seg.pos, seg.angle, 1, anim_timer, i)
                draw_leg(screen, seg.pos, seg.angle, -1, anim_timer, i)

        draw_skeletal_face(screen, head_pos, head_angle)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    run_game()