import settings
import pygame
import data_manager


def main():
    pygame.init()
    screen = pygame.display.set_mode(settings.SIZE)
    pygame.display.set_caption(settings.TITLE)
    clock = pygame.time.Clock()
    running = True
    state = "menu"
    data = data_manager.read_user_data()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(settings.BG_COLOR)

        if state == "menu":
            pass
        elif state == "playing":
            pass
        elif state == "pause":
            pass
        
        pygame.display.flip()
        clock.tick(settings.FPS)

    pygame.quit()    
    data_manager.save_user_data(data)
 
if __name__ == "__main__":
    main()
