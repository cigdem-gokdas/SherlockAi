"""README görsellerini çizer: READMATH=... python3 tools/readme_art.py"""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent.parent)
from readme_style import *
from readmath.maths import Scene, bezier, box, circle, ellipse, polygon, segment


def detective(t=1):
    s = Scene((-1, -1.02, 1, .98), gap=.025)
    s.put(polygon([(-.84, -1.1), (-.68, -.66), (-.24, -.44), (.24, -.44), (.68, -.66), (.84, -1.1)], .06), 0, .3)
    s.put(box(.24, .3, 0, -.5, .06), 4, .1); s.put(ellipse(.36, .44, 0, -.02), 4, .28)
    for k in (-1, 1): s.put(polygon([(k * .05, -.72), (k * .5, -.5), (k * .44, -.22), (k * .3, -.38)], .03), 2, .12)
    s.put(ellipse(.055, .06, -.16, .06), 5, shade=.9, gap=.01)
    for k in (-1, 1): s.put(bezier((0, -.2), (k * .12, -.17), (k * .23, -.25), .045, .015), 5, shade=.9, gap=.008)
    s.put(ellipse(.7, .12, 0, .3), 2, .1); s.put(polygon([(-.38, .34), (-.32, .76), (-.12, .86), (0, .8), (.12, .86), (.32, .76), (.38, .34)], .05), 2, .22)
    s.put(box(.82, .11, 0, .4, .03), 1, .06, gap=.012)
    if t > .5:   # the magnifying glass comes up last
        d = -.5 * (1 - t) * 2
        s.put(segment(.36, -.16 + d, .66, -.62 + d, .05), 1, .05); s.put(circle(.25, .19, .06 + d), 1, .05); s.put(circle(.19, .19, .06 + d), 6, shade=1, gap=.01)
        s.put(ellipse(.1, .11, .19, .06 + d), 5, shade=.9, gap=0); s.put(circle(.035, .22, .1 + d), 6, shade=1, gap=0)
    return s


save(hero("SherlockAI", "1900'lerin başındaki İstanbul'da geçen, yapay zekâ destekli bir dedektif oyunu.", detective, "Her yalan bir iz bırakır.", frames=5), "hero", (860, 300), (440, 506),
     "SherlockAI. 1900'lerin başındaki İstanbul'da geçen, yapay zekâ destekli bir dedektif oyunu. Sahne ışığı altında, büyüteciyle bakan şapkalı bir dedektif.")
for name, line, alt, big in (("acilis", "Vaka, yağmurlu bir gecede Kandilli'de başlar.", "Oyunun açılış ekranı: yağmurlu gecede bir köşk ve Her yalan bir iz bırakır yazısı", 1),
                             ("mekanlar", "1. Odaları ara, kanıtları topla.", "Olay yerleri ekranı: Kilitli Çalışma Odası ve Kış Bahçesi", 0),
                             ("supheliler", "2. Dört şüpheliyi tanı.", "Şüpheliler ekranı: Leyla Hanım, Cemil Bey, Rauf Efendi ve Sabiha Hanım", 0),
                             ("sorgu", "3. Kendi sorularınla sorgula.", "Sorgu odası: oyuncu Cemil Bey'e cinayet saatinde nerede olduğunu soruyor", 0),
                             ("zihin", "4. Zihin Odası'nda kanıtları tart.", "Zihin Odası: yapay zekâ yardımcıya kanıtlar arasındaki çelişki soruluyor", 0)):
    save(shot(f"art/shots/{name}.jpg", line, big), name, (860, 582) if big else (424, 293), (440, 312) if big else None, alt)
save(diagram({"web": ("Tarayıcı", "web/", "person"), "api": ("API", "FastAPI, api.py"), "game": ("Oyun kuralları", "game.py", "main"), "ai": ("Yapay zekâ katmanı", "ai.py", "main"),
              "rag": ("Bilgi tabanı", "rag.py, 185 parça", "store"), "ol": ("Ollama", "yerel model", "outside"), "ge": ("Gemini", "Google API", "outside"), "off": ("Hazır vaka", "fallback_case.py", "store")},
             [("web", "api"), ("api", "game"), ("game", "ai"), ("rag", "ai"), ("ai", "ol", "1. dene"), ("ai", "ge", "2. dene"), ("ai", "off", "olmazsa")]), "akis", (860, 360), (440, 720),
     "Akış: tarayıcı, API ve oyun kurallarından geçen istek yapay zekâ katmanına gelir. Katman bilgi tabanından kısa metinler alır, önce Ollama'yı, sonra Gemini'yi dener, ikisi de yoksa hazır vakayı kullanır.")
