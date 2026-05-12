import pygame
import math

pygame.init()

pygame.key.set_repeat(200, 50)

# basic parameters for drawing
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode(
    (WIDTH, HEIGHT),
    pygame.RESIZABLE
)
clock = pygame.time.Clock()

# initial simulation parameters
Vmargin = 0.05 * HEIGHT; # margin for drawing the circuit
Vmax = HEIGHT - Vmargin; # maximum voltage in pixels
Vmin = Vmargin; # minimum voltage in pixels
DVt = Vmax - Vmin; # voltage range in pixels
Vcc = 12; # source voltage

Vpx = DVt/Vcc; # pixels per volt
mApx = 10; # assuming 1mA corresponds to 50 pixels, this is just for visualization

freq = 1.0
amp = 0.1

Vce_sat = 0.2

Re = 220; # ohms
Rc = 1000; # ohms

Rb1 = 10000; # ohms
Rb2 = 2200; # ohms

main_series_offset = 2/3 * WIDTH; # offset for drawing the transistor and resistors
base_divisor_offset = 1/3 * WIDTH; # offset for drawing the base divisor

input_wave = []
output_wave = []

WAVE_WIDTH = 1/4 * WIDTH # width of the input and output waveforms in pixels

# control parameters

font = pygame.font.SysFont(None, 24)

selected = "Vcc"
editing = False
input_text = ""

STEP_R = 10
STEP_V = 0.1
STEP_F = 0.1
STEP_A = 0.01

popup_w = WIDTH * 0.5
popup_h = HEIGHT * 0.15

popup_x = (WIDTH - popup_w) / 2
popup_y = (HEIGHT - popup_h) / 2

# time
t = 0 
# time

# functions to draw the transistor and resistors

def draw_transistor(screen, Ve, Vb, Vc, offset_x=0, current_mA=0):
    Vc_px = Vmin + Vpx*Vc;
    Ve_px = Vmin + Vpx*Ve;
    mA_px = mApx*current_mA;

    rect = pygame.Rect(
        offset_x, HEIGHT - Vc_px,
        mA_px, Vc_px - Ve_px
    )
    pygame.draw.rect(screen, (255, 100, 100), rect)

def draw_Re(screen, Ve, offset_x=0, current_mA=0):
    Ve_px = Vmin + Vpx*Ve;
    mA_px = mApx*current_mA;

    rect = pygame.Rect(
        offset_x, HEIGHT - Ve_px,
        mA_px, Ve_px - Vmin
    )
    pygame.draw.rect(screen, (100, 100, 255), rect)

def draw_Rc(screen, Vc, offset_x=0, current_mA=0):
    Vc_px = Vmin + Vpx*Vc;
    mA_px = mApx*current_mA;

    rect = pygame.Rect(
        offset_x, HEIGHT - Vmax,
        mA_px, Vmax - Vc_px
    )
    pygame.draw.rect(screen, (100, 255, 255), rect)

def draw_Rb1(screen, Vb, offset_x=0, current_mA=0):
    Vb_px = Vmin + Vpx*Vb;
    mA_px = mApx*current_mA;

    rect = pygame.Rect(
        offset_x, HEIGHT - Vmax,
        mA_px, Vmax - Vb_px
    )
    pygame.draw.rect(screen, (255, 100, 255), rect)

def draw_Rb2(screen, Vb, offset_x=0, current_mA=0):
    Vb_px = Vmin + Vpx*Vb;
    mA_px = mApx*current_mA;

    rect = pygame.Rect(
        offset_x, HEIGHT - Vb_px,
        mA_px, Vb_px - Vmin
    )
    pygame.draw.rect(screen, (100, 100, 255), rect)


running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:

            # =========================
            # EDIT MODE
            # =========================

            if editing:

                if event.key == pygame.K_RETURN:

                    try:

                        value = float(input_text)

                        if selected == "Vcc":
                            Vcc = value

                        elif selected == "Freq":
                            freq = value

                        elif selected == "Amp":
                            amp = value

                        elif selected == "R1":
                            Rb1 = value

                        elif selected == "R2":
                            Rb2 = value

                        elif selected == "Re":
                            Re = value

                        elif selected == "Rc":
                            Rc = value

                    except:
                        pass

                    editing = False
                    input_text = ""

                elif event.key == pygame.K_ESCAPE:

                    editing = False
                    input_text = ""

                elif event.key == pygame.K_BACKSPACE:

                    input_text = input_text[:-1]

                else:

                    allowed = "0123456789.-"

                    if event.unicode in allowed:
                        input_text += event.unicode


            # =========================
            # NORMAL MODE
            # =========================

            else:

                # ENTER -> START EDITING

                if event.key == pygame.K_RETURN:

                    editing = True
                    input_text = ""


                # SELECT PARAMETER

                elif event.key == pygame.K_v:
                    selected = "Vcc"

                elif event.key == pygame.K_f:
                    selected = "Freq"

                elif event.key == pygame.K_a:
                    selected = "Amp"

                elif event.key == pygame.K_1:
                    selected = "R1"

                elif event.key == pygame.K_2:
                    selected = "R2"

                elif event.key == pygame.K_e:
                    selected = "Re"

                elif event.key == pygame.K_c:
                    selected = "Rc"


                # INCREASE

                elif event.key == pygame.K_EQUALS:

                    if selected == "Vcc":
                        Vcc += STEP_V

                    elif selected == "Freq":
                        freq += STEP_F

                    elif selected == "Amp":
                        amp += STEP_A

                    elif selected == "R1":
                        Rb1 += STEP_R

                    elif selected == "R2":
                        Rb2 += STEP_R

                    elif selected == "Re":
                        Re += STEP_R

                    elif selected == "Rc":
                        Rc += STEP_R


                # DECREASE

                elif event.key == pygame.K_MINUS:

                    if selected == "Vcc":
                        Vcc -= STEP_V

                    elif selected == "Freq":
                        freq -= STEP_F

                    elif selected == "Amp":
                        amp -= STEP_A

                    elif selected == "R1":
                        Rb1 -= STEP_R

                    elif selected == "R2":
                        Rb2 -= STEP_R

                    elif selected == "Re":
                        Re -= STEP_R

                    elif selected == "Rc":
                        Rc -= STEP_R
        if event.type == pygame.VIDEORESIZE:

            WIDTH = event.w
            HEIGHT = event.h

            # recalculate drawing parameters based on new size
            Vmargin = 0.05 * HEIGHT; # margin for drawing the circuit
            Vmax = HEIGHT - Vmargin; # maximum voltage in pixels
            Vmin = Vmargin; # minimum voltage in pixels
            DVt = Vmax - Vmin; # voltage range in pixels
            Vpx = DVt/Vcc; # pixels per volt
    
            main_series_offset = 2/3 * WIDTH; # offset for drawing the transistor and resistors
            base_divisor_offset = 1/3 * WIDTH; # offset for drawing the base divisor

            WAVE_WIDTH = 1/4 * WIDTH # width of the input and output waveforms in pixels
            if len(input_wave) > WAVE_WIDTH:
                input_wave = input_wave[-int(WAVE_WIDTH):]

            if len(output_wave) > WAVE_WIDTH:
                output_wave = output_wave[-int(WAVE_WIDTH):]

            popup_w = WIDTH * 0.5
            popup_h = HEIGHT * 0.15

            popup_x = (WIDTH - popup_w) / 2
            popup_y = (HEIGHT - popup_h) / 2


    screen.fill((20, 20, 20))

    Vin = amp * math.sin(t * freq); # input voltage oscillating between -0.1V and 0.1V
    Vth = Vcc * Rb2 / (Rb1 + Rb2) # Thevenin equivalent voltage at the base
    Vb = Vth + Vin; # base voltage with input signal

    Irb1 = (Vcc - Vb) / Rb1; # current through Rb1
    Irb2 = Vb / Rb2; # current through Rb2

    Ve = Vb - 0.7; # assuming Vbe = 0.7V

    if Ve < 0:
        Ve = 0
        current = 0
    
    if Ve > 0:
        Ire_mA = (Ve/Re)*1000
        current = Ire_mA
    
    Ire_mA = (Ve/Re)*1000; # current through Re
    current = Ire_mA; # mA

    Vrc = current * Rc / 1000; # voltage drop across Rc
    Vc = Vcc - Vrc; # voltage at collector

    if Vc < Ve + Vce_sat:
        Vc = Ve + Vce_sat
        Vrc = Vcc - Vc
        current = (Vrc / Rc) * 1000

    draw_transistor(screen, Ve, Vb, Vc, main_series_offset, current)
    draw_Re(screen, Ve, main_series_offset, current)
    draw_Rc(screen, Vc, main_series_offset, current)
    draw_Rb1(screen, Vb, base_divisor_offset, Irb1*1000)
    draw_Rb2(screen, Vb, base_divisor_offset, Irb2*1000)

    input_wave.append(Vb)
    output_wave.append(Vc)

    if len(input_wave) > WAVE_WIDTH:
        input_wave.pop(0)

    if len(output_wave) > WAVE_WIDTH:
        output_wave.pop(0)


    # INPUT WAVE
    for i in range(1, len(input_wave)):

        y1 = HEIGHT - (Vmin + Vpx * input_wave[i-1])
        y2 = HEIGHT - (Vmin + Vpx * input_wave[i])

        pygame.draw.line(
            screen,
            (255,255,255),
            (
                base_divisor_offset - WAVE_WIDTH + i - 1,
                y1
            ),
            (
                base_divisor_offset - WAVE_WIDTH + i,
                y2
            ),
            1
        )


    # OUTPUT WAVE
    for i in range(1, len(output_wave)):

        y1 = HEIGHT - (Vmin + Vpx * output_wave[i-1])
        y2 = HEIGHT - (Vmin + Vpx * output_wave[i])

        pygame.draw.line(
            screen,
            (255,255,255),
            (
                main_series_offset - WAVE_WIDTH + i - 1,
                y1
            ),
            (
                main_series_offset - WAVE_WIDTH + i,
                y2
            ),
            1
        )
    
    params = [
        f"[V] Vcc: {Vcc:.2f}V",
        f"[F] Freq: {freq:.2f}",
        f"[A] Amp: {amp:.2f}V",
        f"[1] R1: {Rb1:.0f}Ω",
        f"[2] R2: {Rb2:.0f}Ω",
        f"[E] Re: {Re:.0f}Ω",
        f"[C] Rc: {Rc:.0f}Ω",
    ]

    for i, text_str in enumerate(params):

        color = (255,255,0) if (
            (selected == "Vcc" and "[V]" in text_str) or
            (selected == "Freq" and "[F]" in text_str) or
            (selected == "Amp" and "[A]" in text_str) or
            (selected == "R1" and "[1]" in text_str) or
            (selected == "R2" and "[2]" in text_str) or
            (selected == "Re" and "[E]" in text_str) or
            (selected == "Rc" and "[C]" in text_str)
        ) else (255,255,255)

        text = font.render(text_str, True, color)

        screen.blit(text, (10, 10 + i * 25))

    if editing:

        pygame.draw.rect(
            screen,
            (40,40,40),
            (popup_x, popup_y, popup_w, popup_h)
        )

        pygame.draw.rect(
            screen,
            (255,255,255),
            (popup_x, popup_y, popup_w, popup_h),
            2
        )

        title = font.render(f"Set {selected}", True, (255,255,0))
        screen.blit(title, (popup_x + 20, popup_y + 20))

        txt = font.render(input_text, True, (255,255,255))
        screen.blit(txt, (popup_x + 20, popup_y + 60))

    pygame.display.flip()

    t += 0.03
    clock.tick(60)

pygame.quit()