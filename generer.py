# Génère une page par QR code. Lien rempli dans liens.json : redirection immédiate. Vide : page d'attente.
import json, os, html
D = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(D, "liens.json")))
CSS = """@font-face{font-family:Cinzel;src:url(../Cinzel.ttf)}
body{margin:0;min-height:100dvh;display:grid;place-items:center;background:#141e3a;color:#f4ead4;font-family:Cinzel,serif;text-align:center}
main{padding:2rem;max-width:28rem}h1{color:#c49c4a;font-size:1.7rem;line-height:1.2}p{font-size:1.05rem;line-height:1.5}"""
for k, url in L.items():
    os.makedirs(os.path.join(D, k), exist_ok=True)
    fam = "L'Oracle Michard consulte les astres." if k.startswith("a") else "La fin du jeu se révélera bientôt."
    if url:
        u = html.escape(url, quote=True)
        body = f'<meta http-equiv="refresh" content="0;url={u}"><script>location.replace("{u}")</script></head><body><main><p><a href="{u}">Voir la vidéo</a></p></main>'
    else:
        body = f'</head><body><main><h1>Tous à Albi</h1><p>{fam}</p><p>Revenez après Noël.</p></main>'
    open(os.path.join(D, k, "index.html"), "w").write(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tous à Albi</title><style>{CSS}</style>{body}</body></html>')
open(os.path.join(D, "index.html"), "w").write(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tous à Albi</title><style>{CSS.replace("../Cinzel","Cinzel")}</style></head><body><main><h1>Tous à Albi</h1><p>Suivez-le jusqu\'en Aveyron.</p></main></body></html>')
print("pages :", len(L))
