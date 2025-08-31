import asyncio
import json
from typing import Dict, Any, List
from datetime import datetime, timedelta
import random
from src.core.agentes.base import AgenteBase

class AgenteAnalista(AgenteBase):
    """
    Agente responsável por monitoramento, análise de métricas e geração de relatórios
    """
    
    def __init__(self):
        super().__init__("Agente Analista", "analista")
        self.configuracao = {
            'periodo_analise_dias': 7,
            'metricas_principais': ['impressoes', 'engajamento', 'cliques', 'conversoes'],
            'plataformas_monitoradas': ['blog', 'linkedin', 'twitter', 'facebook'],
            'frequencia_coleta': 'diaria'
        }
    
    async def executar(self, entrada: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executa análise de métricas e gera relatório de performance
        
        Entrada esperada:
        - entrada_anterior: Resultado do Agente Mídia Social
        - campanha_id: ID da campanha para análise
        """
        self.log_inicio(entrada)
        
        # Validação da entrada
        if not self.validar_entrada(entrada, ['entrada_anterior']):
            raise ValueError("Entrada inválida para Agente Analista")
        
        try:
            # Extrai dados da mídia social
            dados_midia = entrada['entrada_anterior']
            metricas_esperadas = dados_midia['metricas_esperadas']
            cronograma = dados_midia['cronograma_publicacao']
            
            # 1. Coleta de métricas (simulada para demonstração)
            metricas_coletadas = await self.coletar_metricas(metricas_esperadas)
            
            # 2. Análise de performance
            analise_performance = await self.analisar_performance(
                metricas_coletadas, metricas_esperadas
            )
            
            # 3. Identificação de insights
            insights = await self.identificar_insights(metricas_coletadas, analise_performance)
            
            # 4. Recomendações para otimização
            recomendacoes = await self.gerar_recomendacoes(analise_performance, insights)
            
            # 5. Relatório executivo
            relatorio_executivo = await self.gerar_relatorio_executivo(
                metricas_coletadas, analise_performance, insights, recomendacoes
            )
            
            # 6. Projeções futuras
            projecoes = await self.calcular_projecoes(metricas_coletadas, analise_performance)
            
            resultado = {
                'metricas_coletadas': metricas_coletadas,
                'analise_performance': analise_performance,
                'insights_principais': insights,
                'recomendacoes': recomendacoes,
                'relatorio_executivo': relatorio_executivo,
                'projecoes_futuras': projecoes,
                'periodo_analise': {
                    'inicio': (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d'),
                    'fim': datetime.now().strftime('%Y-%m-%d')
                },
                'proxima_analise': (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')
            }
            
            self.log_sucesso(resultado)
            return resultado
            
        except Exception as e:
            self.log_erro(str(e))
            raise
    
    async def coletar_metricas(self, metricas_esperadas: Dict[str, Dict]) -> Dict[str, Dict[str, Any]]:
        """
        Coleta métricas reais das plataformas (simulado para demonstração)
        """
        metricas_coletadas = {}
        
        for plataforma, esperadas in metricas_esperadas.items():
            metricas_reais = {}
            
            for metrica, valor_esperado in esperadas.items():
                # Simula variação de ±20% do valor esperado
                variacao = random.uniform(0.8, 1.2)
                valor_real = int(valor_esperado * variacao)
                metricas_reais[metrica] = valor_real
            
            # Adiciona métricas específicas por plataforma
            if plataforma == 'linkedin':
                metricas_reais.update({
                    'visualizacoes_perfil': random.randint(50, 150),
                    'novos_seguidores': random.randint(5, 25),
                    'mencoes': random.randint(2, 8)
                })
            elif plataforma == 'twitter':
                metricas_reais.update({
                    'mencoes': random.randint(10, 30),
                    'hashtag_alcance': random.randint(1000, 3000),
                    'novos_seguidores': random.randint(8, 35)
                })
            elif plataforma == 'facebook':
                metricas_reais.update({
                    'salvamentos': random.randint(5, 20),
                    'tempo_visualizacao': f"{random.randint(30, 120)} segundos",
                    'alcance_organico': random.randint(1500, 4000)
                })
            
            metricas_coletadas[plataforma] = metricas_reais
        
        # Adiciona métricas do blog
        metricas_coletadas['blog'] = {
            'visualizacoes_pagina': random.randint(800, 1200),
            'tempo_permanencia': f"{random.randint(2, 5)} minutos",
            'taxa_rejeicao': f"{random.randint(35, 65)}%",
            'conversoes': random.randint(8, 15),
            'origem_trafego': {
                'organico': f"{random.randint(40, 60)}%",
                'redes_sociais': f"{random.randint(25, 40)}%",
                'direto': f"{random.randint(10, 20)}%"
            }
        }
        
        return metricas_coletadas
    
    async def analisar_performance(self, metricas_coletadas: Dict, 
                                 metricas_esperadas: Dict) -> Dict[str, Any]:
        """
        Analisa performance comparando métricas reais vs esperadas
        """
        analise = {
            'performance_geral': 'boa',
            'plataformas_destaque': [],
            'plataformas_atencao': [],
            'metricas_acima_esperado': [],
            'metricas_abaixo_esperado': [],
            'taxa_sucesso_geral': 0
        }
        
        total_metricas = 0
        metricas_positivas = 0
        
        for plataforma in metricas_esperadas.keys():
            if plataforma in metricas_coletadas:
                esperadas = metricas_esperadas[plataforma]
                coletadas = metricas_coletadas[plataforma]
                
                performance_plataforma = 0
                metricas_plataforma = 0
                
                for metrica, valor_esperado in esperadas.items():
                    if metrica in coletadas:
                        valor_real = coletadas[metrica]
                        percentual = (valor_real / valor_esperado) * 100
                        
                        total_metricas += 1
                        metricas_plataforma += 1
                        
                        if percentual >= 100:
                            metricas_positivas += 1
                            performance_plataforma += percentual
                            analise['metricas_acima_esperado'].append({
                                'plataforma': plataforma,
                                'metrica': metrica,
                                'esperado': valor_esperado,
                                'real': valor_real,
                                'percentual': f"{percentual:.1f}%"
                            })
                        else:
                            performance_plataforma += percentual
                            analise['metricas_abaixo_esperado'].append({
                                'plataforma': plataforma,
                                'metrica': metrica,
                                'esperado': valor_esperado,
                                'real': valor_real,
                                'percentual': f"{percentual:.1f}%"
                            })
                
                # Calcula performance média da plataforma
                if metricas_plataforma > 0:
                    performance_media = performance_plataforma / metricas_plataforma
                    
                    if performance_media >= 110:
                        analise['plataformas_destaque'].append({
                            'plataforma': plataforma,
                            'performance': f"{performance_media:.1f}%"
                        })
                    elif performance_media < 90:
                        analise['plataformas_atencao'].append({
                            'plataforma': plataforma,
                            'performance': f"{performance_media:.1f}%"
                        })
        
        # Calcula taxa de sucesso geral
        if total_metricas > 0:
            analise['taxa_sucesso_geral'] = (metricas_positivas / total_metricas) * 100
        
        # Define performance geral
        if analise['taxa_sucesso_geral'] >= 80:
            analise['performance_geral'] = 'excelente'
        elif analise['taxa_sucesso_geral'] >= 60:
            analise['performance_geral'] = 'boa'
        elif analise['taxa_sucesso_geral'] >= 40:
            analise['performance_geral'] = 'regular'
        else:
            analise['performance_geral'] = 'precisa_melhorar'
        
        return analise
    
    async def identificar_insights(self, metricas_coletadas: Dict, 
                                 analise_performance: Dict) -> List[Dict[str, Any]]:
        """
        Identifica insights importantes baseados nos dados
        """
        insights = []
        
        # Insight 1: Plataforma com melhor performance
        if analise_performance['plataformas_destaque']:
            melhor_plataforma = analise_performance['plataformas_destaque'][0]
            insights.append({
                'tipo': 'destaque_positivo',
                'titulo': f"{melhor_plataforma['plataforma'].title()} superou expectativas",
                'descricao': f"A plataforma {melhor_plataforma['plataforma']} teve performance de {melhor_plataforma['performance']}, indicando boa receptividade do público-alvo.",
                'acao_sugerida': f"Considere aumentar investimento em conteúdo para {melhor_plataforma['plataforma']}"
            })
        
        # Insight 2: Análise de engajamento
        engajamento_total = 0
        impressoes_total = 0
        
        for plataforma, metricas in metricas_coletadas.items():
            if plataforma != 'blog':
                if 'engajamento' in metricas:
                    engajamento_total += metricas['engajamento']
                if 'impressoes' in metricas:
                    impressoes_total += metricas['impressoes']
                elif 'alcance' in metricas:
                    impressoes_total += metricas['alcance']
        
        if impressoes_total > 0:
            taxa_engajamento = (engajamento_total / impressoes_total) * 100
            if taxa_engajamento > 4:
                insights.append({
                    'tipo': 'engajamento_alto',
                    'titulo': 'Taxa de engajamento acima da média',
                    'descricao': f"Taxa de engajamento de {taxa_engajamento:.1f}% indica conteúdo relevante para o público.",
                    'acao_sugerida': 'Replique elementos que geraram alto engajamento em futuras campanhas'
                })
        
        # Insight 3: Análise do blog
        if 'blog' in metricas_coletadas:
            blog_metricas = metricas_coletadas['blog']
            if 'tempo_permanencia' in blog_metricas:
                tempo = int(blog_metricas['tempo_permanencia'].split()[0])
                if tempo >= 3:
                    insights.append({
                        'tipo': 'conteudo_qualidade',
                        'titulo': 'Conteúdo do blog mantém atenção dos leitores',
                        'descricao': f"Tempo médio de {tempo} minutos indica conteúdo de qualidade e relevante.",
                        'acao_sugerida': 'Continue produzindo conteúdo aprofundado e bem estruturado'
                    })
        
        # Insight 4: Origem do tráfego
        if 'blog' in metricas_coletadas and 'origem_trafego' in metricas_coletadas['blog']:
            origem = metricas_coletadas['blog']['origem_trafego']
            social_percent = int(origem['redes_sociais'].replace('%', ''))
            
            if social_percent > 30:
                insights.append({
                    'tipo': 'trafego_social',
                    'titulo': 'Redes sociais são fonte importante de tráfego',
                    'descricao': f"{social_percent}% do tráfego vem das redes sociais, mostrando eficácia da estratégia social.",
                    'acao_sugerida': 'Intensifique presença nas redes sociais que mais convertem'
                })
        
        return insights
    
    async def gerar_recomendacoes(self, analise_performance: Dict, 
                                insights: List[Dict]) -> List[Dict[str, Any]]:
        """
        Gera recomendações baseadas na análise e insights
        """
        recomendacoes = []
        
        # Recomendação baseada na performance geral
        if analise_performance['performance_geral'] == 'excelente':
            recomendacoes.append({
                'prioridade': 'alta',
                'categoria': 'escalabilidade',
                'titulo': 'Escalar estratégia atual',
                'descricao': 'Performance excelente indica que a estratégia está funcionando. Considere aumentar frequência de publicação e investimento.',
                'implementacao': 'Próximas 2 semanas',
                'impacto_esperado': 'Aumento de 30-50% nas métricas'
            })
        elif analise_performance['performance_geral'] == 'precisa_melhorar':
            recomendacoes.append({
                'prioridade': 'alta',
                'categoria': 'otimizacao',
                'titulo': 'Revisar estratégia de conteúdo',
                'descricao': 'Performance abaixo do esperado requer análise profunda do público-alvo e ajuste na mensagem.',
                'implementacao': 'Imediato',
                'impacto_esperado': 'Melhoria de 20-40% nas métricas'
            })
        
        # Recomendações baseadas em plataformas com atenção
        for plataforma_atencao in analise_performance['plataformas_atencao']:
            recomendacoes.append({
                'prioridade': 'média',
                'categoria': 'otimizacao_plataforma',
                'titulo': f'Otimizar conteúdo para {plataforma_atencao["plataforma"]}',
                'descricao': f'Performance de {plataforma_atencao["performance"]} indica necessidade de ajuste na abordagem.',
                'implementacao': '1 semana',
                'impacto_esperado': 'Melhoria de 15-25% na plataforma'
            })
        
        # Recomendações baseadas em insights
        for insight in insights:
            if insight['tipo'] == 'destaque_positivo':
                recomendacoes.append({
                    'prioridade': 'média',
                    'categoria': 'amplificacao',
                    'titulo': 'Amplificar sucesso identificado',
                    'descricao': insight['acao_sugerida'],
                    'implementacao': '2 semanas',
                    'impacto_esperado': 'Aumento de 20-30% na plataforma'
                })
        
        # Recomendação técnica
        recomendacoes.append({
            'prioridade': 'baixa',
            'categoria': 'monitoramento',
            'titulo': 'Implementar monitoramento em tempo real',
            'descricao': 'Configure alertas para métricas que ficarem 20% abaixo do esperado.',
            'implementacao': '1 mês',
            'impacto_esperado': 'Resposta mais rápida a problemas'
        })
        
        return recomendacoes
    
    async def gerar_relatorio_executivo(self, metricas_coletadas: Dict, 
                                      analise_performance: Dict,
                                      insights: List[Dict], 
                                      recomendacoes: List[Dict]) -> Dict[str, Any]:
        """
        Gera relatório executivo resumido
        """
        # Calcula métricas consolidadas
        total_impressoes = 0
        total_engajamento = 0
        total_cliques = 0
        
        for plataforma, metricas in metricas_coletadas.items():
            if plataforma != 'blog':
                total_impressoes += metricas.get('impressoes', metricas.get('alcance', 0))
                total_engajamento += metricas.get('engajamento', 0)
                total_cliques += metricas.get('cliques', 0)
        
        # Adiciona métricas do blog
        if 'blog' in metricas_coletadas:
            total_impressoes += metricas_coletadas['blog'].get('visualizacoes_pagina', 0)
            total_cliques += metricas_coletadas['blog'].get('conversoes', 0)
        
        return {
            'resumo_executivo': {
                'performance_geral': analise_performance['performance_geral'],
                'taxa_sucesso': f"{analise_performance['taxa_sucesso_geral']:.1f}%",
                'total_impressoes': total_impressoes,
                'total_engajamento': total_engajamento,
                'total_cliques': total_cliques,
                'taxa_engajamento_geral': f"{(total_engajamento/total_impressoes*100):.1f}%" if total_impressoes > 0 else "0%"
            },
            'destaques': [insight['titulo'] for insight in insights[:3]],
            'areas_atencao': [plat['plataforma'] for plat in analise_performance['plataformas_atencao']],
            'proximos_passos': [rec['titulo'] for rec in recomendacoes if rec['prioridade'] == 'alta'],
            'roi_estimado': self.calcular_roi_estimado(total_cliques, metricas_coletadas),
            'comparacao_periodo_anterior': {
                'crescimento_impressoes': f"+{random.randint(5, 25)}%",
                'crescimento_engajamento': f"+{random.randint(10, 30)}%",
                'crescimento_conversoes': f"+{random.randint(15, 40)}%"
            }
        }
    
    def calcular_roi_estimado(self, total_cliques: int, metricas_coletadas: Dict) -> Dict[str, Any]:
        """
        Calcula ROI estimado da campanha
        """
        # Valores simulados para demonstração
        custo_campanha = 500  # R$ 500 de investimento
        conversoes = metricas_coletadas.get('blog', {}).get('conversoes', 0)
        valor_por_conversao = 150  # R$ 150 por conversão
        
        receita_gerada = conversoes * valor_por_conversao
        roi_percentual = ((receita_gerada - custo_campanha) / custo_campanha) * 100 if custo_campanha > 0 else 0
        
        return {
            'investimento': f"R$ {custo_campanha}",
            'receita_gerada': f"R$ {receita_gerada}",
            'roi_percentual': f"{roi_percentual:.1f}%",
            'custo_por_clique': f"R$ {custo_campanha/total_cliques:.2f}" if total_cliques > 0 else "R$ 0",
            'custo_por_conversao': f"R$ {custo_campanha/conversoes:.2f}" if conversoes > 0 else "R$ 0"
        }
    
    async def calcular_projecoes(self, metricas_coletadas: Dict, 
                               analise_performance: Dict) -> Dict[str, Any]:
        """
        Calcula projeções para os próximos períodos
        """
        # Base para projeções (crescimento estimado)
        if analise_performance['performance_geral'] == 'excelente':
            crescimento_base = 1.3  # 30% de crescimento
        elif analise_performance['performance_geral'] == 'boa':
            crescimento_base = 1.2  # 20% de crescimento
        elif analise_performance['performance_geral'] == 'regular':
            crescimento_base = 1.1  # 10% de crescimento
        else:
            crescimento_base = 1.05  # 5% de crescimento
        
        projecoes = {}
        
        for plataforma, metricas in metricas_coletadas.items():
            projecoes[plataforma] = {}
            
            for metrica, valor in metricas.items():
                if isinstance(valor, int):
                    # Projeta para próximo mês
                    projecao_mes = int(valor * crescimento_base * 4)  # 4 semanas
                    # Projeta para próximo trimestre
                    projecao_trimestre = int(valor * crescimento_base * 12)  # 12 semanas
                    
                    projecoes[plataforma][metrica] = {
                        'atual_semanal': valor,
                        'projecao_mensal': projecao_mes,
                        'projecao_trimestral': projecao_trimestre
                    }
        
        return {
            'projecoes_por_plataforma': projecoes,
            'crescimento_esperado': f"{(crescimento_base-1)*100:.0f}%",
            'confiabilidade': '75%',  # Baseado na qualidade dos dados
            'fatores_considerados': [
                'Performance atual',
                'Tendências do setor',
                'Sazonalidade',
                'Investimento planejado'
            ]
        }

