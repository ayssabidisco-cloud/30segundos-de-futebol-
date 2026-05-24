import feedparser

# Fontes de notícias (Exemplos de futebol)
FONTES_RSS = [
    "https://www.maisfutebol.iol.pt/rss/geral",
    "https://www.record.pt/rss",
]

def buscar_noticias():
    lista_noticias = []
    for url in FONTES_RSS:
        feed = feedparser.parse(url)
        for item in feed.entries[:6]:  # Pega as 6 últimas de cada site
            lista_noticias.append({
                "titulo": item.get("title", ""),
                "link": item.get("link", ""),
                "resumo": item.get("summary", "")[:180] + "..."
            })
    return lista_noticias

def gerar_site(noticias):
    html_noticias = ""
    for item in noticias:
        html_noticias += f"""
        <div class="noticia-card">
            <h2><a href="{item['link']}" target="_blank">{item['titulo']}</a></h2>
            <p>{item['resumo']}</p>
        </div>
        """
    with open("template.html", "r", encoding="utf-8") as f:
        template = f.read()
        
    site_final = template.replace("{{CONTEUDO}}", html_noticias)
    
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(site_final)

if __name__ == "__main__":
    dados = buscar_noticias()
    gerar_site(dados)