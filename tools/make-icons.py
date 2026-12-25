# Dessine les icônes de l'application (cairo + police Lilita One installée). Usage : python3 tools/make-icons.py icons
import cairocffi as cairo, math, sys
out = sys.argv[1]

def star(ctx, cx, cy, r, inner=0.46, rot=-math.pi/2):
    for k in range(10):
        a = rot + k * math.pi / 5
        rr = r if k % 2 == 0 else r * inner
        (ctx.move_to if k == 0 else ctx.line_to)(cx + rr * math.cos(a), cy + rr * math.sin(a))
    ctx.close_path()

def pent(ctx, cx, cy, r, rot):
    for k in range(5):
        a = rot + k * 2 * math.pi / 5
        (ctx.move_to if k == 0 else ctx.line_to)(cx + r * math.cos(a), cy + r * math.sin(a))
    ctx.close_path()

def draw(size, safe, label=True, path=None, rounded=False):
    S = size
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
    c = cairo.Context(surf)
    c.scale(S / 1000, S / 1000)  # on dessine sur une grille 1000 x 1000
    if rounded:
        r = 210
        c.new_sub_path(); c.arc(1000 - r, r, r, -math.pi / 2, 0); c.arc(1000 - r, 1000 - r, r, 0, math.pi / 2)
        c.arc(r, 1000 - r, r, math.pi / 2, math.pi); c.arc(r, r, r, math.pi, 3 * math.pi / 2); c.close_path(); c.clip()
    # ciel de stade, nuit bleue
    g = cairo.RadialGradient(500, 330, 40, 500, 420, 760)
    g.add_color_stop_rgb(0, 0.20, 0.33, 0.70); g.add_color_stop_rgb(0.55, 0.09, 0.16, 0.39); g.add_color_stop_rgb(1, 0.04, 0.07, 0.18)
    c.set_source(g); c.paint()
    # faisceaux des projecteurs
    for sx, tx in ((-60, 380), (1060, 620)):
        lg = cairo.LinearGradient(sx, -40, tx, 700)
        lg.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.42); lg.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        c.move_to(sx, -40); c.line_to(tx - 170, 760); c.line_to(tx + 170, 760); c.close_path(); c.set_source(lg); c.fill()
    # tribunes : rangées de supporters stylisées
    import random; random.seed(7)
    for row in range(5):
        y = 560 + row * 26
        for i in range(44):
            x = i * 24 + (row % 2) * 12 - 10
            col = random.choice([(1, 1, 1), (1, .82, .25), (1, .42, .21), (.36, .55, 1), (1, 1, 1)])
            c.set_source_rgba(*col, 0.32 + row * 0.05); c.arc(x, y, 7, 0, 2 * math.pi); c.fill()
    # pelouse en perspective
    pg = cairo.LinearGradient(0, 690, 0, 1000)
    pg.add_color_stop_rgb(0, 0.20, 0.62, 0.35); pg.add_color_stop_rgb(1, 0.13, 0.47, 0.26)
    c.move_to(-50, 1000); c.curve_to(150, 700, 850, 700, 1050, 1000); c.close_path(); c.set_source(pg); c.fill()
    c.save(); c.move_to(-50, 1000); c.curve_to(150, 700, 850, 700, 1050, 1000); c.close_path(); c.clip()
    for i in range(7):  # bandes de tonte
        c.set_source_rgba(1, 1, 1, 0.06 if i % 2 else 0)
        c.move_to(500 + (i - 3.5) * 60, 700); c.line_to(500 + (i - 3.5) * 260, 1000); c.line_to(500 + (i - 2.5) * 260, 1000); c.line_to(500 + (i - 2.5) * 60, 700); c.fill()
    c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(9)
    c.save(); c.translate(500, 905); c.scale(1, 0.33); c.arc(0, 0, 230, math.pi, 2 * math.pi); c.restore(); c.stroke()
    c.restore()
    # --- tout ce qui compte tient dans la zone sûre (pour l'icône "maskable")
    c.translate(500, 500); c.scale(safe, safe); c.translate(-500, -500)
    bx, by, br = 500, 445, 235
    # traînée de vitesse dorée
    for k, (dy, ln, w) in enumerate(((-110, 300, 30), (-20, 380, 36), (75, 280, 30))):
        lg = cairo.LinearGradient(bx - br - ln, 0, bx - br + 60, 0)
        lg.add_color_stop_rgba(0, 1, .82, .25, 0); lg.add_color_stop_rgba(1, 1, .82, .25, 0.95)
        c.set_source(lg); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(bx - br - ln, by + dy + 40); c.line_to(bx - br + 50, by + dy); c.stroke()
    # ombre portée
    c.save(); c.translate(bx + 25, by + br + 95); c.scale(1, 0.22)
    sg = cairo.RadialGradient(0, 0, 0, 0, 0, br * 1.05); sg.add_color_stop_rgba(0, 0, 0, 0, 0.5); sg.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(sg); c.arc(0, 0, br * 1.05, 0, 2 * math.pi); c.fill(); c.restore()
    # ballon : blanc ombré
    c.save(); c.arc(bx, by, br, 0, 2 * math.pi); c.clip()
    bg = cairo.RadialGradient(bx - 80, by - 95, 20, bx, by, br * 1.05)
    bg.add_color_stop_rgb(0, 1, 1, 1); bg.add_color_stop_rgb(0.65, 0.93, 0.94, 0.97); bg.add_color_stop_rgb(1, 0.62, 0.66, 0.76)
    c.set_source(bg); c.paint()
    # coutures et pentagones
    c.set_source_rgb(0.10, 0.11, 0.16)
    pent(c, bx + 8, by + 6, br * 0.34, -math.pi / 2 + 0.12); c.fill()
    outer = []
    for k in range(5):
        a = -math.pi / 2 + 0.12 + k * 2 * math.pi / 5
        px, py = bx + 8 + math.cos(a) * br * 0.98, by + 6 + math.sin(a) * br * 0.98
        outer.append((a, px, py)); pent(c, px, py, br * 0.30, a + math.pi); c.fill()
    c.set_line_width(7); c.set_source_rgba(0.10, 0.11, 0.16, 0.85)
    for k in range(5):
        a = -math.pi / 2 + 0.12 + k * 2 * math.pi / 5
        x0, y0 = bx + 8 + math.cos(a) * br * 0.34, by + 6 + math.sin(a) * br * 0.34
        x1, y1 = bx + 8 + math.cos(a) * br * 0.68, by + 6 + math.sin(a) * br * 0.68
        c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    # reflet
    hg = cairo.RadialGradient(bx - 85, by - 110, 5, bx - 85, by - 110, 120)
    hg.add_color_stop_rgba(0, 1, 1, 1, 0.75); hg.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(hg); c.paint()
    c.restore()
    c.set_source_rgb(0.05, 0.08, 0.2); c.set_line_width(14); c.arc(bx, by, br, 0, 2 * math.pi); c.stroke()
    # étoile dorée (le joueur de Simon)
    sx, sy, sr = 770, 215, 118
    star(c, sx, sy, sr); c.set_source_rgb(0.05, 0.08, 0.2); c.set_line_width(26); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    sg2 = cairo.LinearGradient(sx, sy - sr, sx, sy + sr); sg2.add_color_stop_rgb(0, 1, 0.9, 0.42); sg2.add_color_stop_rgb(1, 1, 0.70, 0.10)
    c.set_source(sg2); c.fill()
    star(c, sx - 8, sy - 10, sr * 0.45); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    # bandeau FOOT CUP
    if label:
        c.select_font_face('Lilita One'); c.set_font_size(150)
        txt = 'FOOT CUP'; xb, yb, ew, eh, xa, ya = c.text_extents(txt)
        tx, ty = 500 - ew / 2 - xb, 860
        c.move_to(tx, ty); c.text_path(txt)
        c.set_source_rgb(0.05, 0.08, 0.2); c.set_line_width(30); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        tg = cairo.LinearGradient(0, ty - 110, 0, ty); tg.add_color_stop_rgb(0, 1, 0.92, 0.5); tg.add_color_stop_rgb(1, 1, 0.74, 0.12)
        c.set_source(tg); c.fill()
    surf.write_to_png(path)

d = out
draw(512, 1.0, True, d + '/icon-512.png', rounded=True)
draw(192, 1.0, True, d + '/icon-192.png', rounded=True)
draw(512, 0.78, True, d + '/maskable-512.png')
draw(180, 0.86, True, d + '/apple-touch-icon.png')
draw(32, 1.0, False, d + '/favicon-32.png', rounded=True)
# aperçu grand format : python3 tools/make-icons.py icons
