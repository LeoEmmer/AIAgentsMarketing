import asyncio
import json
import requests
from typing import Dict, Any, List
from src.core.agentes.base import AgenteBase

class AgenteEstrategista(AgenteBase):
    """
    Agente responsável por análise de tendências e definição de estratégia de conteúdo
    """
    
    def __init__(self):
        super().__init__("Agente Estrategista", "estrategista")
        self.configuracao = {
            'max_palavras_chave': 10,
            'min_volume_busca': 100,
            'idioma': 'pt-BR'
        }
    
    async def executar(self, entrada: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executa análise estratégica e define tema do conteúdo
        
        Entrada esperada:
        - objetivo: Objetivo da campanha
        - tema_principal: Tema principal (opcional)
        - palavras_chave: Lista de palavras-chave iniciais (opcional)
        """
        self.log_inicio(entrada)
        
        # Validação da entrada
        if not self.validar_entrada(entrada, ['objetivo']):
            raise ValueError("Entrada inválida para Agente Estrategista")
        
        try:
            # 1. Análise do objetivo
            objetivo = entrada['objetivo']
            tema_sugerido = entrada.get('tema_principal', '')
            
            # 2. Pesquisa de tendências
            tendencias = await self.pesquisar_tendencias(objetivo, tema_sugerido)
            
            # 3. Análise de palavras-chave
            palavras_chave = await self.analisar_palavras_chave(objetivo, tendencias)
            
            # 4. Definição do tema final
            tema_final = await self.definir_tema_final(objetivo, tendencias, palavras_chave)
            
            # 5. Criação do briefing estratégico
            briefing = await self.criar_briefing_estrategico(
                objetivo, tema_final, palavras_chave, tendencias
            )
            
            resultado = {
                'tema_final': tema_final,
                'palavras_chave_principais': palavras_chave[:5],
                'palavras_chave_secundarias': palavras_chave[5:],
                'tendencias_identificadas': tendencias,
                'briefing_estrategico': briefing,
                'recomendacoes': await self.gerar_recomendacoes(tema_final, palavras_chave),
                'metricas_alvo': await self.definir_metricas_alvo(objetivo)
            }
            
            self.log_sucesso(resultado)
            return resultado
            
        except Exception as e:
            self.log_erro(str(e))
            raise
    
    async def pesquisar_tendencias(self, objetivo: str, tema_sugerido: str) -> List[Dict[str, Any]]:
        """
        Pesquisa tendências relacionadas ao objetivo da campanha
        """
        # Simula pesquisa de tendências (em produção, usaria APIs reais)
        tendencias_mock = [
            {
                'termo': 'automação inteligente',
                'volume_busca': 5400,
                'crescimento': '+25%',
                'relevancia': 0.9
            },
            {
                'termo': 'produtividade remota',
                'volume_busca': 3200,
                'crescimento': '+18%',
                'relevancia': 0.8
            },
            {
                'termo': 'ferramentas colaborativas',
                'volume_busca': 2800,
                'crescimento': '+12%',
                'relevancia': 0.7
            }
        ]
        
        # Filtra tendências relevantes baseadas no objetivo
        tendencias_relevantes = []
        for tendencia in tendencias_mock:
            if any(palavra in objetivo.lower() for palavra in tendencia['termo'].split()):
                tendencias_relevantes.append(tendencia)
        
        return tendencias_relevantes[:3]  # Retorna top 3
    
    async def analisar_palavras_chave(self, objetivo: str, tendencias: List[Dict]) -> List[str]:
        """
        Analisa e sugere palavras-chave baseadas no objetivo e tendências
        """
        palavras_base = []
        
        # Extrai palavras do objetivo
        palavras_objetivo = [palavra.strip().lower() for palavra in objetivo.split() 
                           if len(palavra) > 3]
        palavras_base.extend(palavras_objetivo[:3])
        
        # Adiciona palavras das tendências
        for tendencia in tendencias:
            palavras_base.extend(tendencia['termo'].split())
        
        # Palavras-chave complementares baseadas no contexto
        palavras_complementares = [
            'marketing digital', 'estratégia', 'inovação', 'tecnologia',
            'eficiência', 'resultados', 'crescimento', 'otimização'
        ]
        
        # Combina e remove duplicatas
        todas_palavras = list(set(palavras_base + palavras_complementares))
        
        return todas_palavras[:self.configuracao['max_palavras_chave']]
    
    async def definir_tema_final(self, objetivo: str, tendencias: List[Dict], 
                               palavras_chave: List[str]) -> str:
        """
        Define o tema final do conteúdo baseado na análise
        """
        if tendencias:
            tendencia_principal = tendencias[0]['termo']
            tema = f"Como {tendencia_principal} pode revolucionar {objetivo.lower()}"
        else:
            tema = f"Guia completo para {objetivo.lower()}"
        
        return tema
    
    async def criar_briefing_estrategico(self, objetivo: str, tema: str, 
                                       palavras_chave: List[str], 
                                       tendencias: List[Dict]) -> Dict[str, Any]:
        """
        Cria um briefing estratégico completo
        """
        return {
            'objetivo_campanha': objetivo,
            'tema_principal': tema,
            'publico_alvo': 'Profissionais e empresas interessados em produtividade',
            'tom_comunicacao': 'Profissional, educativo e inspirador',
            'pontos_principais': [
                'Benefícios práticos da solução',
                'Casos de uso reais',
                'Implementação passo a passo',
                'Resultados esperados'
            ],
            'call_to_action': 'Experimente nossa solução gratuitamente',
            'canais_distribuicao': ['Blog', 'LinkedIn', 'Twitter'],
            'timing_publicacao': 'Terça-feira, 10h (horário de pico profissional)'
        }
    
    async def gerar_recomendacoes(self, tema: str, palavras_chave: List[str]) -> List[str]:
        """
        Gera recomendações estratégicas para a campanha
        """
        return [
            'Incluir dados estatísticos para aumentar credibilidade',
            'Adicionar exemplos práticos e casos de sucesso',
            'Usar imagens que representem produtividade e tecnologia',
            'Criar conteúdo em formato de lista para facilitar leitura',
            'Incluir CTA claro no final do artigo'
        ]
    
    async def definir_metricas_alvo(self, objetivo: str) -> Dict[str, Any]:
        """
        Define métricas alvo para a campanha
        """
        return {
            'visualizacoes_blog': 1000,
            'tempo_leitura_medio': '3 minutos',
            'taxa_engajamento_social': '5%',
            'cliques_cta': 50,
            'conversoes_esperadas': 10
        }

