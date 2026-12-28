#!/usr/bin/env python3
"""Gera as páginas de serviço (site/servicos/), de região (site/regioes/) e os artigos (site/artigos/, a partir de conteudo/artigos/*.json) do site da Vertente,
com SEO local para um raio de 500 km de Porto Seguro (BA). Atualiza o sitemap.

Uso: python3 scripts/site_paginas.py   (depois: python3 scripts/site_deploy.py --confirmo)
Para criar outra página, acrescente um item em SERVICOS ou REGIOES e rode de novo.
"""
import html, json, os
EM = {'Bahia': 'na Bahia', 'Espírito Santo': 'no Espírito Santo', 'Minas Gerais': 'em Minas Gerais'}

URL = "https://vertentegeotecniaemeioambiente.netlify.app/"
RAIZ = os.path.join(os.path.dirname(__file__), "..", "site")
WHATS = "https://wa.me/5573936180464"
HOJE = "2026-12-16"
REGIAO = ("sul e extremo sul da Bahia, Salvador e Recôncavo, sudoeste baiano, Espírito Santo "
          "e leste de Minas Gerais, num raio de 500 km a partir de Porto Seguro, com atendimento em todo o Brasil")
CIDADES = ["Porto Seguro", "Santa Cruz Cabrália", "Eunápolis", "Itamaraju", "Teixeira de Freitas", "Ilhéus",
           "Itabuna", "Vitória da Conquista", "Jequié", "Valença", "Santo Antônio de Jesus", "Salvador",
           "Camaçari", "Feira de Santana", "São Mateus", "Linhares", "Colatina", "Serra", "Vitória",
           "Vila Velha", "Nanuque", "Teófilo Otoni", "Governador Valadares", "Ipatinga"]
AREA = {"@type": "GeoCircle",
        "geoMidpoint": {"@type": "GeoCoordinates", "latitude": -16.45, "longitude": -39.065},
        "geoRadius": 500000}
ORG = {"@type": "ProfessionalService", "name": "Vertente Geotecnia e Meio Ambiente", "url": URL,
       "telephone": "+55 73 93618-0464", "logo": URL + "logo-vertente.png",
       "address": {"@type": "PostalAddress", "addressLocality": "Porto Seguro", "addressRegion": "BA", "addressCountry": "BR"}}

SERVICOS = [
 {"slug": "outorga-de-agua-subterranea", "curto": "Outorga de água subterrânea",
  "titulo": "Outorga de poço e de água subterrânea na Bahia, no Espírito Santo e em Minas Gerais",
  "desc": "Outorga de poço e uso de água subterrânea: estudos, ensaios e documentação técnica para o pedido no INEMA, AGERH ou IGAM. Sede em Porto Seguro.",
  "intro": "A captação de água de poço para consumo final ou para processo produtivo depende, em regra, de outorga do órgão gestor de recursos hídricos. A Vertente reúne os estudos geológicos e a documentação técnica necessários para o pedido de outorga ou de dispensa, conforme os critérios de cada estado.",
  "faz": ["Avaliação da situação do poço e do uso pretendido da água", "Locação geológica de novos poços, com leitura de fraturas e da geologia local", "Acompanhamento de ensaios de bombeamento e interpretação dos resultados", "Elaboração da documentação técnica para outorga ou dispensa de outorga", "Orientação sobre renovação e condicionantes da outorga"],
  "quando": "Empresas, condomínios, indústrias, hotéis, propriedades rurais e empreendimentos que usam ou pretendem usar água subterrânea. A Lei nº 9.433/1997, art. 12, sujeita à outorga a extração de água de aquífero subterrâneo; usos considerados insignificantes podem ser dispensados, conforme os critérios definidos pelo órgão gestor de cada estado. A Vertente não perfura nem faz manutenção de poços: atua nos estudos e na regularização.",
  "fontes": "Lei nº 9.433/1997 (Política Nacional de Recursos Hídricos), art. 12; normas estaduais de outorga.",
  "faq": [("Todo poço precisa de outorga?", "Não necessariamente. Usos considerados insignificantes podem ser dispensados de outorga, mas o enquadramento depende dos critérios do órgão gestor do estado e, em geral, também exige cadastro ou declaração."),
          ("Qual órgão concede a outorga na minha região?", "Na Bahia, o INEMA; no Espírito Santo, a AGERH; em Minas Gerais, o IGAM. Em corpos d'água de domínio da União, a competência é da ANA."),
          ("A Vertente perfura o poço?", "Não. A Vertente faz a locação geológica, acompanha os ensaios e cuida da documentação técnica; a perfuração é feita por empresa especializada.")]},
 {"slug": "licenciamento-ambiental", "curto": "Licenciamento ambiental e EIA/RIMA",
  "titulo": "Licenciamento ambiental e EIA/RIMA no sul da Bahia, no Espírito Santo e em Minas Gerais",
  "desc": "Licenciamento ambiental (LP, LI e LO), estudos ambientais e EIA/RIMA para empreendimentos no sul da Bahia, Espírito Santo e leste de Minas. Sede em Porto Seguro.",
  "intro": "O licenciamento ambiental é o procedimento pelo qual o órgão competente autoriza a localização, a instalação e a operação de empreendimentos que utilizam recursos ambientais ou podem causar degradação. A Vertente elabora os estudos técnicos e acompanha o processo junto ao órgão municipal ou estadual.",
  "faz": ["Enquadramento do empreendimento e definição do órgão competente", "Estudos ambientais para Licença Prévia, de Instalação e de Operação", "EIA/RIMA e estudos simplificados, conforme o porte e o potencial de impacto", "Atendimento a condicionantes e monitoramento ambiental", "Mapeamento de restrições, como APP e áreas de declividade elevada"],
  "quando": "Loteamentos, condomínios, empreendimentos turísticos, indústrias, mineração, obras de infraestrutura e atividades listadas pelo órgão ambiental. Pela Resolução CONAMA nº 237/1997, art. 8º, o licenciamento pode ocorrer em três fases: Licença Prévia, Licença de Instalação e Licença de Operação. A Lei Complementar nº 140/2011 distribui a competência entre União, estados e municípios.",
  "fontes": "Resolução CONAMA nº 237/1997; Resolução CONAMA nº 001/1986 (EIA/RIMA); Lei Complementar nº 140/2011.",
  "faq": [("Meu empreendimento é licenciado pelo município ou pelo estado?", "Depende da atividade, do porte e do impacto. A Lei Complementar nº 140/2011 define as competências, e muitos municípios da Bahia, do Espírito Santo e de Minas Gerais licenciam atividades de impacto local."),
          ("Quando é exigido EIA/RIMA?", "Para atividades com potencial de significativa degradação ambiental, conforme a Resolução CONAMA nº 001/1986 e a avaliação do órgão licenciador."),
          ("Quanto tempo leva o licenciamento?", "Varia conforme o órgão, o tipo de licença e a qualidade dos estudos. Estudos completos desde o início evitam pedidos de complementação.")]},
 {"slug": "estabilidade-de-taludes-e-encostas", "curto": "Estabilidade de taludes e encostas",
  "titulo": "Estabilidade de taludes, encostas e contenção de solo na Bahia, no Espírito Santo e em Minas Gerais",
  "desc": "Análise de estabilidade de taludes e encostas, mapeamento de risco e apoio a projetos de contenção de solo. Sede em Porto Seguro (BA).",
  "intro": "Cortes de estrada, aterros, encostas ocupadas e falésias podem perder estabilidade com a chuva, com a retirada de vegetação ou com obras sem estudo. A Vertente avalia os sinais de instabilidade, investiga o terreno e apoia a definição das soluções de contenção.",
  "faz": ["Vistoria técnica e identificação de sinais de instabilidade", "Mapeamento de áreas de risco geológico e geotécnico", "Análise de estabilidade de taludes e encostas", "Apoio a projetos de contenção de solo e de drenagem", "Acompanhamento técnico de obras em encostas"],
  "quando": "Condomínios e loteamentos em encostas, obras com cortes e aterros, rodovias, empreendimentos próximos a falésias e imóveis com trincas, abatimentos ou surgências de água no talude. A ABNT NBR 11682 trata da estabilidade de encostas.",
  "fontes": "ABNT NBR 11682 (Estabilidade de encostas).",
  "faq": [("Quais sinais indicam que um talude precisa de avaliação?", "Trincas no topo ou na face, árvores e postes inclinados, água saindo do talude, erosão na base e deslocamento de muros ou calçadas."),
          ("A avaliação exige sondagem?", "Nem sempre. A vistoria indica se é necessário investigar o subsolo para a análise de estabilidade e para o projeto de contenção."),
          ("Vocês atendem fora da Bahia?", "Sim. A Vertente atende o Espírito Santo, o leste de Minas Gerais e todo o Brasil.")]},
 {"slug": "investigacao-geotecnica-e-sondagem", "curto": "Investigação geotécnica e sondagem",
  "titulo": "Investigação geotécnica e sondagem SPT para obras na Bahia, no Espírito Santo e em Minas Gerais",
  "desc": "Programação e acompanhamento de sondagens SPT, caracterização do solo e apoio ao projeto de fundações. Sede em Porto Seguro (BA).",
  "intro": "A investigação do subsolo é a base do projeto de fundações e de contenções. A Vertente programa a campanha de sondagens, acompanha a execução em campo e interpreta os resultados para o projetista e a construtora.",
  "faz": ["Programação da quantidade e da posição dos furos de sondagem", "Acompanhamento técnico de sondagens SPT e a trado", "Caracterização do solo e identificação do nível d'água", "Relatório geotécnico para apoio ao projeto de fundações", "Acompanhamento da execução de fundações, como estaca raiz"],
  "quando": "Edificações, galpões, condomínios, pontes, muros de contenção e qualquer obra que precise de fundação dimensionada com segurança.",
  "fontes": "ABNT NBR 8036 (Programação de sondagens); NBR 6484 (Sondagem SPT); NBR 6122 (Fundações).",
  "faq": [("Quantos furos de sondagem minha obra precisa?", "A quantidade depende da área e da forma da construção. A ABNT NBR 8036 traz os critérios mínimos para a programação."),
          ("Sondagem a trado substitui a SPT?", "Não. A sondagem a trado ajuda no reconhecimento do solo raso, mas não fornece a resistência à penetração usada no projeto de fundações."),
          ("Por que acompanhar a sondagem em campo?", "O acompanhamento garante que a descrição das amostras, o nível d'água e a profundidade dos furos atendam ao que o projeto precisa.")]},
 {"slug": "analise-de-agua-de-poco", "curto": "Monitoramento da potabilidade da água",
  "titulo": "Análise e monitoramento da potabilidade da água de poço no sul da Bahia e região",
  "desc": "Coleta técnica e monitoramento da potabilidade da água de poço para condomínios, escolas, hotéis e espaços públicos. Portaria GM/MS nº 888/2021. Raio de 500 km.",
  "intro": "A água de poço que abastece pessoas precisa ser monitorada. A Vertente faz a coleta técnica das amostras, encaminha as análises ao laboratório e organiza o monitoramento ao longo do tempo.",
  "faz": ["Coleta para análise química, com frasco ambientado com a própria água do poço", "Coleta para análise microbiológica, com frasco estéril e sem contato interno", "Preservação e envio refrigerado das amostras ao laboratório", "Interpretação dos resultados e orientação sobre as próximas etapas", "Plano de monitoramento conforme o tipo de abastecimento"],
  "quando": "Condomínios, escolas, hotéis, pousadas, centros comunitários, indústrias e propriedades que usam água de poço para consumo humano. Um poço que atende o público é uma solução alternativa coletiva, e a frequência mínima das análises é definida pela Portaria GM/MS nº 888/2021, conforme o tipo de abastecimento.",
  "fontes": "Portaria GM/MS nº 888/2021 (Ministério da Saúde).",
  "faq": [("Um laudo só é suficiente?", "Não. A qualidade da água pode variar, por isso o monitoramento é periódico, com a frequência mínima definida pela Portaria GM/MS nº 888/2021 para cada tipo de abastecimento."),
          ("Por que a coleta precisa ser técnica?", "Erros de coleta, como encostar no interior do frasco ou não refrigerar a amostra, alteram o resultado da análise."),
          ("A Vertente faz manutenção do poço?", "Não. A Vertente faz a coleta, o monitoramento e a orientação técnica.")]},
 {"slug": "caracterizacao-de-terreno-para-loteamento", "curto": "Caracterização de terreno",
  "titulo": "Caracterização de terreno para loteamentos e empreendimentos: mapas de restrição e aptidão",
  "desc": "Mapas de declividade, relevo, APP, vegetação, restrições e aptidão e estudo de corte e aterro para loteamentos e empreendimentos. Sede em Porto Seguro.",
  "intro": "Antes do projeto, o terreno precisa ser lido. A Vertente produz os mapas que mostram onde ocupar, onde preservar e onde a obra exige cuidado, a partir do levantamento planialtimétrico e de dados ambientais.",
  "faz": ["Mapa de altitude (hipsometria) e de declividade", "Mapa de formas do relevo: topos, encostas e vales", "Hidrografia e faixas de Área de Preservação Permanente", "Carta de restrições e aptidão à ocupação", "Estudo de corte e aterro do projeto de terraplenagem"],
  "quando": "Loteamentos, condomínios, empreendimentos turísticos e projetos que precisam definir a implantação antes do licenciamento. A Lei nº 6.766/1979, art. 3º, restringe o parcelamento em terrenos com declividade igual ou superior a 30%, salvo exigências específicas atendidas, e a Lei nº 12.651/2012, art. 4º, define as APP.",
  "fontes": "Lei nº 6.766/1979, art. 3º; Lei nº 12.651/2012, art. 4º.",
  "faq": [("Quais mapas um loteamento precisa?", "Em geral, altitude, declividade, formas do relevo, hidrografia e APP, vegetação, carta de restrições e aptidão e o estudo de corte e aterro."),
          ("Por que fazer os mapas antes do projeto?", "Porque eles evitam ocupar áreas íngremes ou de preservação e reduzem a movimentação de terra, o que diminui custos e pedidos de ajuste no licenciamento."),
          ("De que dados vocês precisam?", "Do levantamento planialtimétrico da área e dos dados ambientais disponíveis, como o inventário florestal.")]},
 {"slug": "mapeamento-geologico-e-geoprocessamento", "curto": "Mapeamento geológico e geoprocessamento",
  "titulo": "Mapeamento geológico, prospecção mineral e geoprocessamento na Bahia, no Espírito Santo e em Minas Gerais",
  "desc": "Mapeamento geológico, apoio à pesquisa e prospecção mineral, relatórios para a ANM e geoprocessamento. Sede em Porto Seguro (BA).",
  "intro": "O mapeamento geológico e o geoprocessamento organizam a informação do terreno para decisões de mineração, de uso da água e de ocupação. A Vertente executa os levantamentos de campo e transforma os dados em mapas e relatórios técnicos.",
  "faz": ["Mapeamento geológico de campo", "Apoio a projetos de pesquisa e prospecção mineral", "Relatórios técnicos à ANM, como o Relatório Anual de Lavra (RAL)", "Geoprocessamento e bases cartográficas para projetos", "Mapas temáticos para licenciamento e planejamento"],
  "quando": "Mineradoras, titulares de processos minerários, empresas de água mineral, projetistas e empreendimentos que precisam de base geológica e cartográfica confiável.",
  "fontes": "Agência Nacional de Mineração (ANM).",
  "faq": [("A Vertente atende processos minerários?", "Sim, com mapeamento geológico, apoio à pesquisa e relatórios técnicos exigidos pela ANM."),
          ("O que é geoprocessamento?", "É o tratamento de dados geográficos em sistemas de informação geográfica para produzir mapas e análises do terreno."),
          ("Vocês trabalham com dados de drone?", "Os mapas podem usar modelos digitais de terreno de levantamentos topográficos e aerofotogramétricos fornecidos ou contratados para o projeto.")]},
]

REGIOES = [
 {"slug": "bahia", "nome": "Bahia",
  "titulo": "Geologia, geotecnia e meio ambiente na Bahia: sul, extremo sul, sudoeste e Salvador",
  "desc": "Geotecnia, outorga de água e licenciamento na Bahia: Porto Seguro, Eunápolis, Teixeira de Freitas, Ilhéus, Itabuna, Vitória da Conquista e Salvador.",
  "cidades": ["Porto Seguro", "Santa Cruz Cabrália", "Eunápolis", "Itamaraju", "Teixeira de Freitas", "Ilhéus", "Itabuna", "Vitória da Conquista", "Jequié", "Valença", "Santo Antônio de Jesus", "Salvador", "Camaçari", "Feira de Santana"],
  "orgaos": "Na Bahia, o INEMA (Instituto do Meio Ambiente e Recursos Hídricos) concede a outorga de uso de recursos hídricos e conduz o licenciamento ambiental estadual. Atividades de impacto local podem ser licenciadas pelo município, conforme a Lei Complementar nº 140/2011.",
  "contexto": "Com sede em Porto Seguro, a Vertente atende todo o território baiano. No litoral sul e extremo sul, são frequentes os tabuleiros e as falésias, a pressão de ocupação turística e as restrições de APP e de vegetação de Mata Atlântica, que tornam a caracterização do terreno e o licenciamento etapas decisivas do projeto."},
 {"slug": "espirito-santo", "nome": "Espírito Santo",
  "titulo": "Geologia, geotecnia e meio ambiente no Espírito Santo: São Mateus, Linhares, Colatina e Grande Vitória",
  "desc": "Consultoria em geotecnia, outorga de água e licenciamento ambiental no Espírito Santo: São Mateus, Linhares, Colatina, Serra, Vitória e Vila Velha.",
  "cidades": ["São Mateus", "Linhares", "Colatina", "Serra", "Vitória", "Vila Velha"],
  "orgaos": "No Espírito Santo, a AGERH (Agência Estadual de Recursos Hídricos) concede a outorga de uso de recursos hídricos, e o IEMA (Instituto Estadual de Meio Ambiente e Recursos Hídricos) conduz o licenciamento ambiental estadual. Atividades de impacto local podem ser licenciadas pelo município, conforme a Lei Complementar nº 140/2011.",
  "contexto": "A Vertente atende o norte capixaba e a Grande Vitória com estudos de estabilidade de encostas, investigação geotécnica, outorga de água subterrânea e licenciamento ambiental."},
 {"slug": "minas-gerais", "nome": "Minas Gerais",
  "titulo": "Geologia, geotecnia e meio ambiente no leste de Minas Gerais: Teófilo Otoni, Governador Valadares e Vale do Aço",
  "desc": "Geotecnia, mapeamento geológico, outorga de água e licenciamento ambiental no leste de Minas: Nanuque, Teófilo Otoni, Governador Valadares e Ipatinga.",
  "cidades": ["Nanuque", "Teófilo Otoni", "Governador Valadares", "Ipatinga"],
  "orgaos": "Em Minas Gerais, o IGAM (Instituto Mineiro de Gestão das Águas) concede a outorga de uso de recursos hídricos, e o licenciamento ambiental estadual é conduzido pelo Sistema Estadual de Meio Ambiente (SEMAD). Atividades de impacto local podem ser licenciadas pelo município, conforme a Lei Complementar nº 140/2011.",
  "contexto": "A Vertente atende o leste mineiro, incluindo os vales do Mucuri e do Rio Doce, com mapeamento geológico, apoio a processos minerários, estabilidade de taludes, outorga de água e licenciamento ambiental."},
]

CSS = """@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=DM+Sans:wght@400;500;600&display=swap');
:root{--brown:#4B3621;--green:#466A3A;--blue:#70C9F0;--sand:#C9A86C;--dark:#1A1208;--text:#2D2D2D;--light:#666}
*{margin:0;padding:0;box-sizing:border-box}body{font-family:'DM Sans',sans-serif;color:var(--text);background:#fff;line-height:1.7}
a{color:var(--green)}h1,h2,h3{font-family:'Cormorant Garamond',serif;color:var(--brown);line-height:1.15}
.wrap{max-width:860px;margin:0 auto;padding:0 20px}
header{border-bottom:1px solid #eee;background:#fff}header .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 20px;max-width:1100px}
header img{height:44px}.btn{display:inline-block;background:var(--brown);color:#fff;text-decoration:none;font-weight:600;font-size:.9rem;padding:10px 18px;border-radius:4px}
.hero{background:linear-gradient(135deg,#f6f1e7,#eef3ea);padding:48px 0 36px}.eyebrow{font-size:.75rem;letter-spacing:.18em;text-transform:uppercase;color:var(--green);font-weight:600}
h1{font-size:clamp(2rem,5vw,2.9rem);margin:10px 0 16px}.hero p{font-size:1.08rem;color:#444}
main section{padding:30px 0 6px}h2{font-size:1.9rem;margin-bottom:12px}ul.lst{padding-left:20px}ul.lst li{margin:6px 0}
.faq h3{font-size:1.3rem;margin:16px 0 4px}.fontes{font-size:.88rem;color:var(--light)}
.cta{background:var(--green);color:#fff;border-radius:8px;padding:28px;margin:36px 0}.cta h2{color:#fff}.cta a{color:#fff;font-weight:700}
.links{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}.links a{border:1px solid #ddd;border-radius:20px;padding:6px 14px;font-size:.88rem;text-decoration:none}
footer{background:var(--dark);color:rgba(255,255,255,.6);font-size:.85rem;padding:28px 0;margin-top:40px}footer a{color:var(--blue)}"""


def e(t):
    return html.escape(t, quote=True)


def pagina(caminho, titulo_tag, desc, corpo, ld):
    url = URL + caminho
    prof = caminho.count("/")
    base = "../" * prof
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(titulo_tag)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><link rel="icon" type="image/png" sizes="192x192" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="robots" content="index, follow"><meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Vertente Geotecnia e Meio Ambiente"><meta property="og:title" content="{e(titulo_tag)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{URL}projeto-geologia-1.jpeg">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{CSS}</style></head><body>
<header><div class="wrap"><a href="{base}index.html"><img src="{base}logo-vertente.png" alt="Logo da Vertente Geotecnia e Meio Ambiente"></a><a class="btn" href="{WHATS}" target="_blank" rel="noopener">Solicitar orçamento</a></div></header>
{corpo}
<footer><div class="wrap">Vertente Geotecnia e Meio Ambiente · Sede em Porto Seguro (BA) · Atendimento em todo o Brasil · <a href="tel:+5573936180464">(73) 93618-0464</a><br>
<a href="{base}index.html">Página inicial</a> · <a href="{base}servicos/index.html">Serviços</a> · <a href="{base}regioes/index.html">Regiões atendidas</a> · <a href="{base}artigos/">Artigos</a></div></footer></body></html>"""
    destino = os.path.join(RAIZ, caminho)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    open(destino, "w", encoding="utf-8").write(doc)
    return url


def trilha(*itens):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(itens)]}


def cta(base):
    return f"""<div class="cta"><h2>Solicite uma avaliação técnica</h2><p>Informe a cidade, o estado e o tipo de obra ou de uso pelo WhatsApp <a href="{WHATS}" target="_blank" rel="noopener">(73) 93618-0464</a>. Atendimento no {e(REGIAO)}.</p></div>"""


def artigos():
    """Gera site/artigos/<slug>.html a partir de conteudo/artigos/*.json e o índice site/artigos/index.html."""
    pasta = os.path.join(RAIZ, "..", "conteudo", "artigos")
    lista = []
    for n in sorted(os.listdir(pasta)) if os.path.isdir(pasta) else []:
        if n.endswith(".json"):
            lista.append(json.load(open(os.path.join(pasta, n), encoding="utf-8")))
    lista.sort(key=lambda a: a["data"], reverse=True)
    urls = []
    for a in lista:
        cam = f"artigos/{a['slug']}.html"
        sec = ""
        for x in a["secoes"]:
            fig = (f'<figure style="margin:16px 0"><img src="img/{x["img"]}" alt="{e(x["alt"])}" loading="lazy" style="width:100%;max-width:520px;border-radius:8px;display:block;margin:0 auto"></figure>' if x.get("img") else "")
            sec += f"<section><h2>{e(x['h2'])}</h2>" + "".join(f"<p>{e(t)}</p>" for t in x["p"]) + fig + "</section>"
        links = "".join(f'<a href="{u}">{e(t)}</a>' for t, u in a.get("links", []))
        dt = "/".join(reversed(a["data"].split("-")))
        corpo = f"""<div class="hero"><div class="wrap"><div class="eyebrow">Artigos · {dt}</div><h1>{e(a['titulo'])}</h1><p>{e(a['intro'])}</p></div></div>
<main class="wrap">{sec}<section><h2>Conclusão</h2>{''.join(f'<p>{e(t)}</p>' for t in a['fecho'])}</section>
<section><p class="fontes">Fontes: {e(a['fontes'])} Conteúdo informativo; não substitui a análise técnica do caso.</p></section>
{cta('../')}<section><h2>Saiba mais</h2><div class="links">{links}<a href="index.html">Todos os artigos</a></div></section></main>"""
        img = URL + "artigos/img/" + a["secoes"][0]["img"] if a["secoes"][0].get("img") else URL + "projeto-geologia-1.jpeg"
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "Article", "headline": a["titulo"], "description": a["desc"], "datePublished": a["data"], "dateModified": a["data"],
             "image": img, "author": {"@type": "Organization", "name": ORG["name"], "url": URL},
             "publisher": {"@type": "Organization", "name": ORG["name"], "logo": {"@type": "ImageObject", "url": URL + "logo-vertente.png"}},
             "mainEntityOfPage": URL + cam, "inLanguage": "pt-BR"},
            trilha(("Início", URL), ("Artigos", URL + "artigos/"), (a["titulo"], URL + cam))]}
        urls.append(pagina(cam, a["title_tag"].replace(" | Vertente Geotecnia e Meio Ambiente", " | Vertente"), a["desc"], corpo, ld))
    itens = "".join(f'<li><a href="{a["slug"]}.html"><b>{e(a["titulo"])}</b></a><br>{e(a["resumo"])}</li>' for a in lista)
    urls.append(pagina("artigos/index.html", "Artigos de geologia, geotecnia e meio ambiente | Vertente",
        "Artigos da Vertente sobre geologia, geotecnia, água subterrânea e meio ambiente, com casos reais na Bahia, no Espírito Santo e em Minas Gerais.",
        f'<div class="hero"><div class="wrap"><div class="eyebrow">Vertente</div><h1>Artigos</h1><p>Geologia, geotecnia, água subterrânea e meio ambiente, com casos reais e orientações técnicas.</p></div></div><main class="wrap"><section><ul class="lst">{itens}</ul></section>{cta("../")}</main>',
        {"@context": "https://schema.org", "@graph": [ORG]}).replace("index.html", ""))
    return urls


def main():
    urls = [URL]
    for s in SERVICOS:
        cam = f"servicos/{s['slug']}.html"
        outros = "".join(f'<a href="{o["slug"]}.html">{e(o["curto"])}</a>' for o in SERVICOS if o is not s)
        regs = "".join(f'<a href="../regioes/{r["slug"]}.html">{e(r["nome"])}</a>' for r in REGIOES)
        faq = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in s["faq"])
        corpo = f"""<div class="hero"><div class="wrap"><div class="eyebrow">Serviços · Vertente</div><h1>{e(s['titulo'])}</h1><p>{e(s['intro'])}</p></div></div>
<main class="wrap"><section><h2>O que a Vertente faz</h2><ul class="lst">{''.join(f'<li>{e(x)}</li>' for x in s['faz'])}</ul></section>
<section><h2>Quando é necessário</h2><p>{e(s['quando'])}</p></section>
<section><h2>Região atendida</h2><p>Atendemos o {e(REGIAO)}. Entre as cidades atendidas: {e(', '.join(CIDADES))}.</p><div class="links">{regs}</div></section>
<section class="faq"><h2>Perguntas frequentes</h2>{faq}</section>
<section><p class="fontes">Referências: {e(s['fontes'])} Conteúdo informativo; não substitui a análise técnica do caso.</p></section>
{cta('../')}<section><h2>Outros serviços</h2><div class="links">{outros}</div></section></main>"""
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "Service", "name": s["curto"], "serviceType": s["curto"], "description": s["desc"],
             "provider": ORG, "areaServed": [AREA, {"@type": "State", "name": "Bahia"}, {"@type": "State", "name": "Espírito Santo"}, {"@type": "State", "name": "Minas Gerais"}],
             "url": URL + cam},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]},
            trilha(("Início", URL), ("Serviços", URL + "servicos/"), (s["curto"], URL + cam))]}
        urls.append(pagina(cam, f"{s['curto']} | Vertente (BA, ES e MG)", s["desc"], corpo, ld))
    for r in REGIOES:
        cam = f"regioes/{r['slug']}.html"
        servs = "".join(f'<li><a href="../servicos/{s["slug"]}.html">{e(s["curto"])}</a></li>' for s in SERVICOS)
        corpo = f"""<div class="hero"><div class="wrap"><div class="eyebrow">Regiões atendidas · Vertente</div><h1>{e(r['titulo'])}</h1><p>{e(r['contexto'])}</p></div></div>
<main class="wrap"><section><h2>Serviços {EM[r['nome']]}</h2><ul class="lst">{servs}</ul></section>
<section><h2>Órgãos ambientais e de recursos hídricos</h2><p>{e(r['orgaos'])}</p></section>
<section><h2>Cidades atendidas</h2><p>{e(', '.join(r['cidades']))} e demais municípios num raio de 500 km de Porto Seguro. Atendimento em todo o Brasil.</p></section>
{cta('../')}</main>"""
        ld = {"@context": "https://schema.org", "@graph": [dict(ORG, description=r["desc"], areaServed=[{"@type": "State", "name": r["nome"]}] + [{"@type": "City", "name": c} for c in r["cidades"]]),
              trilha(("Início", URL), ("Regiões atendidas", URL + "regioes/"), (r["nome"], URL + cam))]}
        urls.append(pagina(cam, f"Geotecnia e meio ambiente {EM[r['nome']]} | Vertente", r["desc"], corpo, ld))
    # índices
    li = "".join(f'<li><a href="{s["slug"]}.html">{e(s["curto"])}</a>: {e(s["desc"])}</li>' for s in SERVICOS)
    urls.append(pagina("servicos/index.html", "Serviços de geologia, geotecnia e meio ambiente | Vertente",
        "Serviços da Vertente: outorga de água, licenciamento ambiental, taludes, sondagem, potabilidade, caracterização de terreno e mapeamento geológico.",
        f'<div class="hero"><div class="wrap"><div class="eyebrow">Vertente</div><h1>Serviços de geologia, geotecnia e meio ambiente</h1><p>Atendimento no {e(REGIAO)}.</p></div></div><main class="wrap"><section><ul class="lst">{li}</ul></section>{cta("../")}</main>',
        {"@context": "https://schema.org", "@graph": [ORG]}).replace("index.html", ""))
    lr = "".join(f'<li><a href="{r["slug"]}.html">{e(r["nome"])}</a>: {e(", ".join(r["cidades"]))}</li>' for r in REGIOES)
    urls.append(pagina("regioes/index.html", "Regiões atendidas | Vertente Geotecnia e Meio Ambiente",
        "A Vertente atende num raio de 500 km de Porto Seguro (BA): Bahia, Espírito Santo e leste de Minas Gerais, e em todo o Brasil.",
        f'<div class="hero"><div class="wrap"><div class="eyebrow">Vertente</div><h1>Regiões atendidas</h1><p>Sede em Porto Seguro (BA). Atendimento num raio de 500 km e em todo o Brasil.</p></div></div><main class="wrap"><section><ul class="lst">{lr}</ul></section>{cta("../")}</main>',
        {"@context": "https://schema.org", "@graph": [ORG]}).replace("index.html", ""))
    # sitemap (mantém artigos já existentes)
    urls += artigos()
    sm = "".join(f"  <url><loc>{u}</loc><lastmod>{HOJE}</lastmod></url>\n" for u in dict.fromkeys(urls))
    open(os.path.join(RAIZ, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    print(len(urls), "URLs no sitemap")


if __name__ == "__main__":
    main()
