import pygame
from datetime import datetime

pygame.init()
Width, Height = 500, 250
screen = pygame.display.set_mode((Width, Height))
pygame.display.set_caption("clock!")

#pygame.display.set_mode((Width, Height), pygame.NOFRAME)

clock = pygame.time.Clock()

#TODO:Change icon for the window 
icn  = pygame.image.load("icon.jpg")
pygame.display.set_icon(icn)

#create rectangles once 
hour_rect = pygame.Surface((200, 190), pygame.SRCALPHA)
pygame.draw.rect(hour_rect, "#0B2B26", (0, 0, 200, 190), border_radius=60)

minute_rect = pygame.Surface((200, 190), pygame.SRCALPHA)
pygame.draw.rect(minute_rect, "#0B2B26", (0, 0, 200, 190), border_radius=60)

#Font
font = pygame.font.SysFont("Segoe UI", 160, bold=True)

running = True
while running:
    clock.tick(60)  # 60 FPS
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Background
    screen.fill("#051F20")

    # Get current time
    now = datetime.now()
    hour_text = now.strftime("%I")  # Hour in 12-hour format
    minute_text = now.strftime("%M")  # Minute

    # Render text
    hour_surface = font.render(hour_text, True, "#FFFFFF")
    minute_surface = font.render(minute_text, True, "#FFFFFF")

    #center the text in the rectangles
    hour_text_rect = hour_surface.get_rect(center=(hour_rect.get_width() // 2 + 35, hour_rect.get_height() // 2.2 + 30))
    minute_text_rect = minute_surface.get_rect(center=(minute_rect.get_width() // 2 + 265, minute_rect.get_height() // 2.2 + 30))

    # Hour rectangle
    screen.blit(hour_rect, (35, 30))
    screen.blit(hour_surface, hour_text_rect)


    # Minute rectangle
    screen.blit(minute_rect, (265, 30))
    screen.blit(minute_surface, minute_text_rect)

    pygame.display.flip()

pygame.quit()
