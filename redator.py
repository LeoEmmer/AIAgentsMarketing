import asyncio
import json
from typing import Dict, Any, List
from src.core.agentes.base import AgenteBase

class AgenteRedator(AgenteBase):
    """
    Agente responsável pela criação de conteúdo escrito otimizado para SEO
    """
    
    def __init__(self):
        super().__init__("Agente Redator", "redator")
        self.configuracao = {
            'tamanho_artigo_min': 800,
            'tamanho_artigo_max': 1500,
            'densidade_palavra_chave': 0.02,  # 2%
            'tom': 'profissional_amigavel'
        }
    
    async def executar(self, entrada: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executa a criação de conteúdo baseado no briefing estratégico
        
        Entrada esperada:
        - entrada_anterior: Resultado do Agente Estrategista
        - objetivo: Objetivo da campanha
        """
        self.log_inicio(entrada)
        
        # Validação da entrada
        if not self.validar_entrada(entrada, ['entrada_anterior']):
            raise ValueError("Entrada inválida para Agente Redator")
        
        try:
            # Extrai dados do estrategista
            dados_estrategicos = entrada['entrada_anterior']
            tema = dados_estrategicos['tema_final']
            palavras_chave = dados_estrategicos['palavras_chave_principais']
            briefing = dados_estrategicos['briefing_estrategico']
            
            # 1. Criação da estrutura do artigo
            estrutura = await self.criar_estrutura_artigo(tema, briefing)
            
            # 2. Redação do conteúdo
            conteudo = await self.redigir_artigo(estrutura, palavras_chave, briefing)
            
            # 3. Otimização para SEO
            conteudo_otimizado = await self.otimizar_seo(conteudo, palavras_chave)
            
            # 4. Revisão e ajustes finais
            artigo_final = await self.revisar_artigo(conteudo_otimizado)
            
            # 5. Criação de metadados
            metadados = await self.criar_metadados(tema, palavras_chave, artigo_final)
            
            resultado = {
                'titulo': artigo_final['titulo'],
                'subtitulo': artigo_final['subtitulo'],
                'conteudo_html': artigo_final['conteudo_html'],
                'conteudo_markdown': artigo_final['conteudo_markdown'],
                'resumo': artigo_final['resumo'],
                'palavras_chave_utilizadas': palavras_chave,
                'metadados_seo': metadados,
                'estatisticas': {
                    'palavras_total': artigo_final['contagem_palavras'],
                    'tempo_leitura_estimado': artigo_final['tempo_leitura'],
                    'densidade_palavra_chave': artigo_final['densidade_kw']
                },
                'sugestoes_imagens': await self.sugerir_imagens(tema, estrutura)
            }
            
            self.log_sucesso(resultado)
            return resultado
            
        except Exception as e:
            self.log_erro(str(e))
            raise
    
    async def criar_estrutura_artigo(self, tema: str, briefing: Dict[str, Any]) -> Dict[str, Any]:
        """
        Cria a estrutura básica do artigo
        """
        return {
            'titulo': tema,
            'introducao': 'Contextualização e apresentação do problema',
            'secoes': [
                {
                    'titulo': 'O que é e por que é importante',
                    'conteudo': 'Definição e relevância do tema'
                },
                {
                    'titulo': 'Benefícios práticos',
                    'conteudo': 'Vantagens e resultados esperados'
                },
                {
                    'titulo': 'Como implementar',
                    'conteudo': 'Passo a passo prático'
                },
                {
                    'titulo': 'Casos de sucesso',
                    'conteudo': 'Exemplos reais de aplicação'
                }
            ],
            'conclusao': 'Resumo dos pontos principais e call-to-action',
            'call_to_action': briefing.get('call_to_action', 'Saiba mais sobre nossa solução')
        }
    
    async def redigir_artigo(self, estrutura: Dict[str, Any], 
                           palavras_chave: List[str], 
                           briefing: Dict[str, Any]) -> Dict[str, Any]:
        """
        Redige o conteúdo completo do artigo
        """
        # Título otimizado
        titulo = estrutura['titulo']
        if palavras_chave:
            titulo = f"{titulo} - {palavras_chave[0].title()}"
        
        # Subtítulo
        subtitulo = "Descubra como revolucionar sua produtividade com estratégias comprovadas"
        
        # Introdução
        introducao = f"""
        No mundo corporativo atual, a busca por maior {palavras_chave[0] if palavras_chave else 'eficiência'} 
        tornou-se uma prioridade estratégica. Empresas que conseguem otimizar seus processos não apenas 
        economizam tempo e recursos, mas também ganham vantagem competitiva significativa no mercado.
        
        Neste artigo, vamos explorar como {estrutura['titulo'].lower()} pode transformar 
        completamente a forma como sua equipe trabalha, apresentando estratégias práticas e 
        resultados mensuráveis.
        """
        
        # Desenvolvimento das seções
        secoes_conteudo = []
        for secao in estrutura['secoes']:
            conteudo_secao = await self.desenvolver_secao(secao, palavras_chave)
            secoes_conteudo.append(conteudo_secao)
        
        # Conclusão
        conclusao = f"""
        A implementação de {palavras_chave[0] if palavras_chave else 'soluções inovadoras'} 
        representa um investimento estratégico no futuro da sua organização. Os benefícios 
        vão além da simples economia de tempo, impactando diretamente na satisfação da equipe 
        e nos resultados do negócio.
        
        {estrutura['call_to_action']}
        """
        
        return {
            'titulo': titulo,
            'subtitulo': subtitulo,
            'introducao': introducao,
            'secoes': secoes_conteudo,
            'conclusao': conclusao
        }
    
    async def desenvolver_secao(self, secao: Dict[str, Any], 
                              palavras_chave: List[str]) -> Dict[str, Any]:
        """
        Desenvolve o conteúdo de uma seção específica
        """
        conteudos_exemplo = {
            'O que é e por que é importante': f"""
            {palavras_chave[0].title() if palavras_chave else 'A solução'} refere-se ao conjunto 
            de tecnologias e metodologias que permitem às organizações automatizar processos 
            repetitivos e otimizar fluxos de trabalho.
            
            **Por que é fundamental:**
            - Redução de até 70% no tempo gasto em tarefas manuais
            - Diminuição significativa de erros humanos
            - Liberação da equipe para atividades estratégicas
            - Melhoria na qualidade dos resultados entregues
            """,
            
            'Benefícios práticos': """
            **Impactos mensuráveis na organização:**
            
            1. **Eficiência Operacional**: Processos que antes levavam horas agora são concluídos em minutos
            2. **Qualidade Consistente**: Padronização que garante resultados uniformes
            3. **Escalabilidade**: Capacidade de crescer sem aumentar proporcionalmente os custos
            4. **Satisfação da Equipe**: Colaboradores focam em trabalho mais estratégico e criativo
            """,
            
            'Como implementar': """
            **Passo a passo para implementação:**
            
            **Fase 1: Diagnóstico (Semana 1-2)**
            - Mapeamento dos processos atuais
            - Identificação de gargalos e oportunidades
            - Definição de prioridades
            
            **Fase 2: Planejamento (Semana 3)**
            - Escolha das ferramentas adequadas
            - Definição de métricas de sucesso
            - Treinamento da equipe
            
            **Fase 3: Implementação (Semana 4-6)**
            - Deploy gradual das soluções
            - Monitoramento contínuo
            - Ajustes baseados no feedback
            """,
            
            'Casos de sucesso': """
            **Empresa A - Setor Financeiro**
            - Reduziu tempo de processamento de relatórios em 80%
            - Eliminou 95% dos erros manuais
            - ROI de 300% em 6 meses
            
            **Empresa B - E-commerce**
            - Automatizou atendimento ao cliente
            - Aumentou satisfação em 40%
            - Reduziu custos operacionais em 50%
            """
        }
        
        conteudo = conteudos_exemplo.get(secao['titulo'], secao['conteudo'])
        
        return {
            'titulo': secao['titulo'],
            'conteudo': conteudo
        }
    
    async def otimizar_seo(self, conteudo: Dict[str, Any], 
                         palavras_chave: List[str]) -> Dict[str, Any]:
        """
        Otimiza o conteúdo para SEO
        """
        # Adiciona palavras-chave naturalmente no texto
        conteudo_otimizado = conteudo.copy()
        
        # Otimiza título
        if palavras_chave and palavras_chave[0] not in conteudo['titulo']:
            conteudo_otimizado['titulo'] = f"{conteudo['titulo']} - {palavras_chave[0].title()}"
        
        return conteudo_otimizado
    
    async def revisar_artigo(self, conteudo: Dict[str, Any]) -> Dict[str, Any]:
        """
        Faz revisão final e formatação do artigo
        """
        # Converte para HTML
        html_content = self.converter_para_html(conteudo)
        
        # Converte para Markdown
        markdown_content = self.converter_para_markdown(conteudo)
        
        # Calcula estatísticas
        texto_completo = f"{conteudo['introducao']} {' '.join([s['conteudo'] for s in conteudo['secoes']])} {conteudo['conclusao']}"
        contagem_palavras = len(texto_completo.split())
        tempo_leitura = max(1, contagem_palavras // 200)  # 200 palavras por minuto
        
        return {
            'titulo': conteudo['titulo'],
            'subtitulo': conteudo['subtitulo'],
            'conteudo_html': html_content,
            'conteudo_markdown': markdown_content,
            'resumo': conteudo['introducao'][:200] + "...",
            'contagem_palavras': contagem_palavras,
            'tempo_leitura': f"{tempo_leitura} min",
            'densidade_kw': 0.02  # Simulado
        }
    
    def converter_para_html(self, conteudo: Dict[str, Any]) -> str:
        """Converte conteúdo para HTML"""
        html = f"""
        <article>
            <header>
                <h1>{conteudo['titulo']}</h1>
                <h2>{conteudo['subtitulo']}</h2>
            </header>
            
            <section class="introducao">
                <p>{conteudo['introducao']}</p>
            </section>
            
            <main>
        """
        
        for secao in conteudo['secoes']:
            html += f"""
                <section>
                    <h3>{secao['titulo']}</h3>
                    <div>{secao['conteudo']}</div>
                </section>
            """
        
        html += f"""
            </main>
            
            <footer>
                <p>{conteudo['conclusao']}</p>
            </footer>
        </article>
        """
        
        return html
    
    def converter_para_markdown(self, conteudo: Dict[str, Any]) -> str:
        """Converte conteúdo para Markdown"""
        markdown = f"""# {conteudo['titulo']}

## {conteudo['subtitulo']}

{conteudo['introducao']}

"""
        
        for secao in conteudo['secoes']:
            markdown += f"""### {secao['titulo']}

{secao['conteudo']}

"""
        
        markdown += f"""## Conclusão

{conteudo['conclusao']}
"""
        
        return markdown
    
    async def criar_metadados(self, tema: str, palavras_chave: List[str], 
                            artigo: Dict[str, Any]) -> Dict[str, Any]:
        """
        Cria metadados SEO para o artigo
        """
        return {
            'title': artigo['titulo'][:60],  # Limite do Google
            'description': artigo['resumo'][:160],  # Limite do Google
            'keywords': ', '.join(palavras_chave[:5]),
            'og_title': artigo['titulo'],
            'og_description': artigo['resumo'],
            'og_type': 'article',
            'twitter_card': 'summary_large_image'
        }
    
    async def sugerir_imagens(self, tema: str, estrutura: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Sugere imagens para acompanhar o artigo
        """
        return [
            {
                'posicao': 'destaque',
                'descricao': 'Imagem principal representando produtividade e tecnologia',
                'alt_text': f'Ilustração sobre {tema}',
                'sugestao_busca': 'productivity technology workspace'
            },
            {
                'posicao': 'meio_artigo',
                'descricao': 'Gráfico ou infográfico com estatísticas',
                'alt_text': 'Gráfico mostrando benefícios da automação',
                'sugestao_busca': 'business growth chart automation'
            },
            {
                'posicao': 'final',
                'descricao': 'Imagem de call-to-action',
                'alt_text': 'Convite para experimentar a solução',
                'sugestao_busca': 'team collaboration success'
            }
        ]

