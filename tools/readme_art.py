"""README görsellerini çizer: READMATH=... python3 tools/readme_art.py"""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent.parent)
import sys; from pathlib import Path
sys.path.insert(0, str(Path.home() / ".readmath"))      # the drawing style stays on the author's computer, see github.com/cigdem-gokdas/readmath
from readme_style_old import *
from readmath.maths import Scene, bezier, box, circle, ellipse, polygon, segment


def detective(t=1):
    s = Scene((-1, -1.02, 1, .98), gap=.025)
    s.put(polygon([(-.84, -1.1), (-.68, -.66), (-.24, -.44), (.24, -.44), (.68, -.66), (.84, -1.1)], .06), 2, .3)
    s.put(box(.24, .3, 0, -.5, .06), 4, .1); s.put(ellipse(.36, .44, 0, -.02), 4, .28)
    for k in (-1, 1): s.put(polygon([(k * .05, -.72), (k * .5, -.5), (k * .44, -.22), (k * .3, -.38)], .03), 8, .12)
    s.put(ellipse(.055, .06, -.16, .06), 5, shade=.9, gap=.01)
    for k in (-1, 1): s.put(bezier((0, -.2), (k * .12, -.17), (k * .23, -.25), .045, .015), 5, shade=.9, gap=.008)
    s.put(ellipse(.7, .12, 0, .3), 7, .1); s.put(polygon([(-.38, .34), (-.32, .76), (-.12, .86), (0, .8), (.12, .86), (.32, .76), (.38, .34)], .05), 7, .22)
    s.put(box(.82, .11, 0, .4, .03), 1, .06, gap=.012)
    if t > .5:   # the magnifying glass comes up last
        d = -.5 * (1 - t) * 2
        s.put(segment(.36, -.16 + d, .66, -.62 + d, .05), 1, .05); s.put(circle(.25, .19, .06 + d), 1, .05); s.put(circle(.19, .19, .06 + d), 10, shade=.9, gap=.01)
        s.put(ellipse(.1, .11, .19, .06 + d), 5, shade=.9, gap=0); s.put(circle(.035, .22, .1 + d), 6, shade=1, gap=0)
    return s


save(hero("SherlockAI", "1900'lerin başındaki İstanbul'da geçen, yapay zekâ destekli bir dedektif oyunu.", detective, "Her yalan bir iz bırakır.", frames=5), "hero", (860, 300), (440, 480),
     "SherlockAI. 1900'lerin başındaki İstanbul'da geçen, yapay zekâ destekli bir dedektif oyunu. Büyüteciyle bakan şapkalı bir dedektif.")
for name, alt, w in (("acilis", "Oyunun açılış ekranı: yağmurlu gecede bir köşk ve Her yalan bir iz bırakır yazısı", 860), ("mekanlar", "Olay yerleri ekranı: Kilitli Çalışma Odası ve Kış Bahçesi", 424), ("supheliler", "Şüpheliler ekranı: Leyla Hanım, Cemil Bey, Rauf Efendi ve Sabiha Hanım", 424),
                     ("sorgu", "Sorgu odası: oyuncu Cemil Bey'e cinayet saatinde nerede olduğunu soruyor", 424), ("zihin", "Zihin Odası: yapay zekâ yardımcıya kanıtlar arasındaki çelişki soruluyor", 424)): pic(f"art/shots/{name}.jpg", name, alt, w)
save(architecture({"web": ("browser", "Tarayıcı", "web/", 0, 1), "api": ("gear", "API", "FastAPI, api.py", 1, 1), "game": ("rules", "Oyun kuralları", "game.py", 2, 1), "ai": ("spark", "Yapay zekâ", "ai.py", 3, 1), "rag": ("data", "Bilgi tabanı", "rag.py, 185 parça", 3, 2),
                   "ol": ("laptop", "Ollama", "önce bu denenir", 4, 0), "ge": ("cloud", "Gemini", "sonra bu", 4, 1), "off": ("book", "Hazır vaka", "ikisi de yoksa", 4, 2)},
                  [("web", "api"), ("api", "game"), ("game", "ai"), ("rag", "ai"), ("ai", "ol"), ("ai", "ge"), ("ai", "off")]), "akis", (860, 480), (440, 690),
     "Akış: tarayıcı, API ve oyun kurallarından geçen istek yapay zekâ katmanına gelir. Katman bilgi tabanından kısa metinler alır, önce Ollama'yı, sonra Gemini'yi dener, ikisi de yoksa hazır vakayı kullanır.")
