import asyncio
import json
from typing import Dict, Any, List
from datetime import datetime, timedelta
from src.core.agentes.base import AgenteBase

class AgenteMidiaSocial(AgenteBase):
    """
    Agente responsável pela criação e agendamento de conteúdo para redes sociais
    """
    
    def __init__(self):
        super().__init__("Agente Mídia Social", "midia_social")
        self.configuracao = {
            'plataformas': ['linkedin', 'twitter', 'facebook'],
            'posts_por_plataforma': 3,
            'hashtags_max': 5,
            'horarios_otimos': {
                'linkedin': ['09:00', '13:00', '17:00'],
                'twitter': ['08:00', '12:00', '18:00'],
                'facebook': ['10:00', '14:00', '19:00']
            }
        }
    
    async def executar(self, entrada: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executa a criação de conteúdo para redes sociais
        
        Entrada esperada:
        - entrada_anterior: Resultado do Agente Redator
        """
        self.log_inicio(entrada)
        
        # Validação da entrada
        if not self.validar_entrada(entrada, ['entrada_anterior']):
            raise ValueError("Entrada inválida para Agente Mídia Social")
        
        try:
            # Extrai dados do redator
            dados_artigo = entrada['entrada_anterior']
            titulo = dados_artigo['titulo']
            resumo = dados_artigo['resumo']
            palavras_chave = dados_artigo['palavras_chave_utilizadas']
            
            # 1. Criação de posts para cada plataforma
            posts_linkedin = await self.criar_posts_linkedin(titulo, resumo, palavras_chave)
            posts_twitter = await self.criar_posts_twitter(titulo, resumo, palavras_chave)
            posts_facebook = await self.criar_posts_facebook(titulo, resumo, palavras_chave)
            
            # 2. Geração de hashtags
            hashtags = await self.gerar_hashtags(palavras_chave)
            
            # 3. Agendamento otimizado
            cronograma = await self.criar_cronograma_publicacao()
            
            # 4. Sugestões de imagens para redes sociais
            sugestoes_imagens = await self.sugerir_imagens_sociais(titulo, palavras_chave)
            
            # 5. Métricas esperadas
            metricas_esperadas = await self.calcular_metricas_esperadas()
            
            resultado = {
                'posts_linkedin': posts_linkedin,
                'posts_twitter': posts_twitter,
                'posts_facebook': posts_facebook,
                'hashtags_sugeridas': hashtags,
                'cronograma_publicacao': cronograma,
                'sugestoes_imagens': sugestoes_imagens,
                'metricas_esperadas': metricas_esperadas,
                'url_artigo_placeholder': 'https://blog.empresa.com/artigo-placeholder',
                'configuracao_utilizada': self.configuracao
            }
            
            self.log_sucesso(resultado)
            return resultado
            
        except Exception as e:
            self.log_erro(str(e))
            raise
    
    async def criar_posts_linkedin(self, titulo: str, resumo: str, 
                                 palavras_chave: List[str]) -> List[Dict[str, Any]]:
        """
        Cria posts otimizados para LinkedIn (formato profissional)
        """
        posts = []
        
        # Post 1: Anúncio do artigo
        post1 = {
            'tipo': 'anuncio_artigo',
            'conteudo': f"""🚀 Novo artigo no blog!

{titulo}

{resumo[:150]}...

💡 Principais insights:
• Estratégias comprovadas para aumentar produtividade
• Casos reais de implementação
• Passo a passo prático

👉 Leia o artigo completo: [LINK]

#Produtividade #Inovação #Tecnologia""",
            'call_to_action': 'Leia mais',
            'formato': 'texto_com_link'
        }
        
        # Post 2: Insight específico
        post2 = {
            'tipo': 'insight',
            'conteudo': f"""💭 Reflexão da semana:

A {palavras_chave[0] if palavras_chave else 'inovação'} não é apenas sobre tecnologia - é sobre transformar a forma como trabalhamos.

Empresas que investem em otimização de processos veem:
📈 70% de redução no tempo de execução
🎯 95% menos erros operacionais
💰 ROI de 300% em 6 meses

Qual foi a última vez que você revisou seus processos?

#Eficiência #Gestão #Resultados""",
            'call_to_action': 'Compartilhe sua experiência',
            'formato': 'texto_reflexivo'
        }
        
        # Post 3: Pergunta engajadora
        post3 = {
            'tipo': 'pergunta',
            'conteudo': f"""❓ Pergunta para a rede:

Qual o maior desafio da sua equipe quando se trata de {palavras_chave[0] if palavras_chave else 'produtividade'}?

A) Falta de ferramentas adequadas
B) Processos mal definidos
C) Resistência à mudança
D) Falta de tempo para implementar melhorias

Compartilhe sua resposta nos comentários! 👇

#Produtividade #Desafios #Equipe""",
            'call_to_action': 'Vote e comente',
            'formato': 'enquete'
        }
        
        posts.extend([post1, post2, post3])
        return posts
    
    async def criar_posts_twitter(self, titulo: str, resumo: str, 
                                palavras_chave: List[str]) -> List[Dict[str, Any]]:
        """
        Cria posts otimizados para Twitter (formato conciso)
        """
        posts = []
        
        # Post 1: Thread principal
        thread = [
            f"🧵 THREAD: Como {palavras_chave[0] if palavras_chave else 'a inovação'} pode revolucionar sua produtividade (1/5)",
            f"💡 O problema: Muitas empresas ainda dependem de processos manuais que consomem tempo e geram erros (2/5)",
            f"🎯 A solução: Implementar automação inteligente pode reduzir em 70% o tempo gasto em tarefas repetitivas (3/5)",
            f"📊 Resultados reais: Empresas que adotaram essas práticas viram ROI de 300% em apenas 6 meses (4/5)",
            f"🚀 Quer saber como implementar? Leia nosso guia completo: [LINK] (5/5)"
        ]
        
        post1 = {
            'tipo': 'thread',
            'conteudo': thread,
            'call_to_action': 'RT se foi útil',
            'formato': 'thread_educativo'
        }
        
        # Post 2: Estatística impactante
        post2 = {
            'tipo': 'estatistica',
            'conteudo': f"""📊 DADO IMPRESSIONANTE:

70% das empresas que implementaram {palavras_chave[0] if palavras_chave else 'automação'} relataram aumento significativo na satisfação da equipe.

Por quê? Colaboradores passam a focar em trabalho estratégico, não em tarefas repetitivas.

#Produtividade #RH #Inovação""",
            'call_to_action': 'Compartilhe',
            'formato': 'estatistica_visual'
        }
        
        # Post 3: Dica rápida
        post3 = {
            'tipo': 'dica',
            'conteudo': f"""💡 DICA RÁPIDA:

Antes de implementar qualquer solução de {palavras_chave[0] if palavras_chave else 'produtividade'}:

1️⃣ Mapeie seus processos atuais
2️⃣ Identifique gargalos
3️⃣ Defina métricas de sucesso
4️⃣ Comece pequeno e escale

Qual passo você faria primeiro?

#DicaDoDia #Gestão""",
            'call_to_action': 'Responda',
            'formato': 'dica_pratica'
        }
        
        posts.extend([post1, post2, post3])
        return posts
    
    async def criar_posts_facebook(self, titulo: str, resumo: str, 
                                 palavras_chave: List[str]) -> List[Dict[str, Any]]:
        """
        Cria posts otimizados para Facebook (formato storytelling)
        """
        posts = []
        
        # Post 1: História de transformação
        post1 = {
            'tipo': 'historia',
            'conteudo': f"""🌟 HISTÓRIA DE TRANSFORMAÇÃO

Imagine uma empresa que gastava 8 horas por semana apenas organizando relatórios...

Depois de implementar {palavras_chave[0] if palavras_chave else 'soluções inteligentes'}, esse tempo foi reduzido para 30 minutos! ⏰

O resultado? A equipe pôde focar no que realmente importa: estratégia e inovação.

✨ Essa transformação é possível para qualquer empresa. Quer saber como?

👉 Leia nosso novo artigo: "{titulo}"

#TransformaçãoDigital #Produtividade #Sucesso""",
            'call_to_action': 'Leia mais',
            'formato': 'storytelling'
        }
        
        # Post 2: Benefícios visuais
        post2 = {
            'tipo': 'beneficios',
            'conteudo': f"""🎯 OS 4 PILARES DA PRODUTIVIDADE MODERNA:

🚀 VELOCIDADE
Processos 70% mais rápidos

🎯 PRECISÃO  
95% menos erros

💰 ECONOMIA
ROI de 300% em 6 meses

😊 SATISFAÇÃO
Equipe mais motivada

Qual pilar é mais importante para sua empresa?

Conte nos comentários! 👇

#Produtividade #Resultados #Equipe""",
            'call_to_action': 'Comente',
            'formato': 'lista_beneficios'
        }
        
        # Post 3: Call-to-action direto
        post3 = {
            'tipo': 'cta',
            'conteudo': f"""🔥 ÚLTIMA CHANCE!

Se você chegou até aqui, é porque se importa com a produtividade da sua equipe.

Nosso novo guia sobre {palavras_chave[0] if palavras_chave else 'otimização de processos'} está disponível GRATUITAMENTE!

📖 Você vai aprender:
• Estratégias comprovadas
• Casos reais de sucesso  
• Implementação passo a passo

👉 Acesse agora: [LINK]

#GuiaGratuito #Produtividade #Crescimento""",
            'call_to_action': 'Acesse grátis',
            'formato': 'oferta_conteudo'
        }
        
        posts.extend([post1, post2, post3])
        return posts
    
    async def gerar_hashtags(self, palavras_chave: List[str]) -> Dict[str, List[str]]:
        """
        Gera hashtags relevantes para cada plataforma
        """
        hashtags_base = []
        
        # Converte palavras-chave em hashtags
        for palavra in palavras_chave[:3]:
            hashtag = '#' + palavra.replace(' ', '').title()
            hashtags_base.append(hashtag)
        
        # Hashtags complementares por plataforma
        return {
            'linkedin': hashtags_base + ['#Produtividade', '#Inovação', '#Liderança', '#Gestão', '#Tecnologia'],
            'twitter': hashtags_base + ['#Produtividade', '#Tech', '#Startup', '#Eficiência', '#Automação'],
            'facebook': hashtags_base + ['#Produtividade', '#Negócios', '#Sucesso', '#Crescimento', '#Inovação']
        }
    
    async def criar_cronograma_publicacao(self) -> List[Dict[str, Any]]:
        """
        Cria cronograma otimizado de publicação
        """
        cronograma = []
        data_base = datetime.now()
        
        # LinkedIn - Posts profissionais nos melhores horários
        for i, horario in enumerate(self.configuracao['horarios_otimos']['linkedin']):
            data_publicacao = data_base + timedelta(days=i)
            cronograma.append({
                'plataforma': 'linkedin',
                'data': data_publicacao.strftime('%Y-%m-%d'),
                'horario': horario,
                'post_numero': i + 1,
                'tipo_conteudo': ['anuncio_artigo', 'insight', 'pergunta'][i]
            })
        
        # Twitter - Posts mais frequentes
        for i, horario in enumerate(self.configuracao['horarios_otimos']['twitter']):
            data_publicacao = data_base + timedelta(hours=i*8)
            cronograma.append({
                'plataforma': 'twitter',
                'data': data_publicacao.strftime('%Y-%m-%d'),
                'horario': horario,
                'post_numero': i + 1,
                'tipo_conteudo': ['thread', 'estatistica', 'dica'][i]
            })
        
        # Facebook - Posts com storytelling
        for i, horario in enumerate(self.configuracao['horarios_otimos']['facebook']):
            data_publicacao = data_base + timedelta(days=i+1)
            cronograma.append({
                'plataforma': 'facebook',
                'data': data_publicacao.strftime('%Y-%m-%d'),
                'horario': horario,
                'post_numero': i + 1,
                'tipo_conteudo': ['historia', 'beneficios', 'cta'][i]
            })
        
        return sorted(cronograma, key=lambda x: f"{x['data']} {x['horario']}")
    
    async def sugerir_imagens_sociais(self, titulo: str, 
                                    palavras_chave: List[str]) -> List[Dict[str, Any]]:
        """
        Sugere imagens específicas para redes sociais
        """
        return [
            {
                'plataforma': 'linkedin',
                'tipo': 'post_profissional',
                'dimensoes': '1200x627',
                'descricao': 'Imagem clean com estatísticas ou infográfico',
                'elementos': ['Logo da empresa', 'Estatística principal', 'Cores corporativas'],
                'sugestao_busca': 'professional business infographic productivity'
            },
            {
                'plataforma': 'twitter',
                'tipo': 'card_visual',
                'dimensoes': '1200x675',
                'descricao': 'Imagem impactante com texto sobreposto',
                'elementos': ['Título do artigo', 'Elemento visual forte', 'Branding sutil'],
                'sugestao_busca': 'modern workspace technology automation'
            },
            {
                'plataforma': 'facebook',
                'tipo': 'storytelling',
                'dimensoes': '1200x630',
                'descricao': 'Imagem que conta uma história visual',
                'elementos': ['Pessoas trabalhando', 'Ambiente colaborativo', 'Tecnologia'],
                'sugestao_busca': 'team collaboration success story workplace'
            },
            {
                'plataforma': 'stories',
                'tipo': 'vertical',
                'dimensoes': '1080x1920',
                'descricao': 'Formato vertical para stories',
                'elementos': ['Texto grande', 'Cores vibrantes', 'Call-to-action'],
                'sugestao_busca': 'mobile first design productivity tips'
            }
        ]
    
    async def calcular_metricas_esperadas(self) -> Dict[str, Dict[str, Any]]:
        """
        Calcula métricas esperadas para cada plataforma
        """
        return {
            'linkedin': {
                'impressoes': 2500,
                'engajamento': 125,  # 5%
                'cliques': 50,  # 2%
                'compartilhamentos': 15,
                'comentarios': 10
            },
            'twitter': {
                'impressoes': 5000,
                'engajamento': 200,  # 4%
                'retweets': 25,
                'curtidas': 150,
                'cliques': 75
            },
            'facebook': {
                'alcance': 3000,
                'engajamento': 180,  # 6%
                'curtidas': 120,
                'compartilhamentos': 20,
                'comentarios': 40
            }
        }

