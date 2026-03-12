import glfw
from OpenGL.GL import *

p1 = (-0.5, -0.5) # Ponto direito
p2 = (0.5, -0.5) # Ponto esquerdo
p3 = (0.0, 0.5) # Ponto topo

c1 = (1.0, 0.0, 0.0) # 
c2 = (0.0, 1.0, 0.0) # 
c3 = (0.0, 0.0, 1.0) # 

# Extremos do triângulo
min_x = min(p1[0], p2[0], p3[0])
max_x = max(p1[0], p2[0], p3[0])
min_y = min(p1[1], p2[1], p3[1])
max_y = max(p1[1], p2[1], p3[1])

# Variável que vai controlar a animação de pintura
progresso_x = min_x

def init():
    glClearColor(1, 1, 1, 1)

def render():
    global progresso_x # Avisao Python que será usado a variável global
    
    glClear(GL_COLOR_BUFFER_BIT)
    glPointSize(1) # tamanho do ponto

    glBegin(GL_POINTS)

    passo = 0.001 # tamanho do espaço entre um ponto e outro

    x = min_x
    while x <= progresso_x:
        y = min_y
        while y <= max_y:
            
            w1 = ((p2[1] - p3[1]) * (x - p3[0]) + (p3[0] - p2[0]) * (y - p3[1]))
            w2 = ((p3[1] - p1[1]) * (x - p3[0]) + (p1[0] - p3[0]) * (y - p3[1]))
            w3 = 1.0 - w1 - w2
            
            if w1 >= 0 and w2 >= 0 and w3 >= 0:
                r = w1 * c1[0] + w2 * c2[0] + w3 * c3[0]
                g = w1 * c1[1] + w2 * c2[1] + w3 * c3[1]
                b = w1 * c1[2] + w2 * c2[2] + w3 * c3[2]
                
                glColor3f(r, g, b)
                glVertex2f(x, y)
                
            y += passo
        x += passo

    glEnd()

    # 4. Avança a "impressora" para o próximo frame
    if progresso_x < max_x:
        progresso_x += passo * 15 # Quanto menor o número do passo, mais lento o print

def main():
    if not glfw.init():
        return
        
    window = glfw.create_window(800, 600, "Pintando o Triangulo ao Vivo", None, None)
    if not window:
        glfw.terminate()
        return
        
    glfw.make_context_current(window)
    init()

    while not glfw.window_should_close(window):
        glfw.poll_events()
        render()
        glfw.swap_buffers(window)
        
    glfw.terminate()

if __name__ == "__main__":
    main()

# Executar em bash
# pip install virtualenv
# virtualenv .env
# source .env/Scripts/activate
# pip install glfw
# pip install pyopengl
# python teste-glfw.py