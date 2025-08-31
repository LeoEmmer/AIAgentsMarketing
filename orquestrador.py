import asyncio
import json
import logging
from datetime import datetime
from typing import Dict, Any, List
from src.models.agente import db, Agente, Tarefa, Campanha, Resultado
from src.core.agentes.estrategista import AgenteEstrategista
from src.core.agentes.redator import AgenteRedator
from src.core.agentes.midia_social import AgenteMidiaSocial
from src.core.agentes.analista import AgenteAnalista

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OrquestradorAgentes:
    """
    Classe responsável por orquestrar a execução dos agentes de marketing
    """
    
    def __init__(self):
        self.agentes = {
            'estrategista': AgenteEstrategista(),
            'redator': AgenteRedator(),
            'midia_social': AgenteMidiaSocial(),
            'analista': AgenteAnalista()
        }
        self.executando = False
    
    async def iniciar_processamento(self):
        """Inicia o loop de processamento de tarefas"""
        self.executando = True
        logger.info("Orquestrador iniciado")
        
        while self.executando:
            try:
                await self.processar_tarefas_pendentes()
                await asyncio.sleep(5)  # Aguarda 5 segundos antes da próxima verificação
            except Exception as e:
                logger.error(f"Erro no processamento: {e}")
                await asyncio.sleep(10)
    
    def parar_processamento(self):
        """Para o loop de processamento"""
        self.executando = False
        logger.info("Orquestrador parado")
    
    async def processar_tarefas_pendentes(self):
        """Processa todas as tarefas pendentes"""
        # Busca tarefas pendentes ordenadas por prioridade
        tarefas = Tarefa.query.filter_by(status='pendente').order_by(Tarefa.criado_em).all()
        
        for tarefa in tarefas:
            try:
                await self.processar_tarefa(tarefa)
            except Exception as e:
                logger.error(f"Erro ao processar tarefa {tarefa.id}: {e}")
                self.marcar_tarefa_erro(tarefa, str(e))
    
    async def processar_tarefa(self, tarefa: Tarefa):
        """Processa uma tarefa específica"""
        logger.info(f"Processando tarefa {tarefa.id} do tipo {tarefa.tipo}")
        
        # Marca tarefa como processando
        tarefa.status = 'processando'
        tarefa.iniciado_em = datetime.utcnow()
        db.session.commit()
        
        # Obtém o agente responsável
        agente = self.agentes.get(tarefa.tipo)
        if not agente:
            raise ValueError(f"Agente do tipo {tarefa.tipo} não encontrado")
        
        # Prepara dados de entrada
        entrada = json.loads(tarefa.entrada) if tarefa.entrada else {}
        
        # Verifica se há dependências (tarefas anteriores)
        if tarefa.tipo != 'estrategista':
            tarefa_anterior = self.obter_tarefa_anterior(tarefa)
            if tarefa_anterior and tarefa_anterior.saida:
                entrada['entrada_anterior'] = json.loads(tarefa_anterior.saida)
        
        # Executa o agente
        resultado = await agente.executar(entrada)
        
        # Salva o resultado
        tarefa.saida = json.dumps(resultado)
        tarefa.status = 'concluida'
        tarefa.concluido_em = datetime.utcnow()
        db.session.commit()
        
        logger.info(f"Tarefa {tarefa.id} concluída com sucesso")
        
        # Verifica se é a última tarefa da campanha
        if tarefa.tipo == 'analista':
            self.finalizar_campanha(tarefa.campanha_id)
    
    def obter_tarefa_anterior(self, tarefa: Tarefa) -> Tarefa:
        """Obtém a tarefa anterior na sequência da campanha"""
        ordem_agentes = ['estrategista', 'redator', 'midia_social', 'analista']
        indice_atual = ordem_agentes.index(tarefa.tipo)
        
        if indice_atual > 0:
            tipo_anterior = ordem_agentes[indice_atual - 1]
            return Tarefa.query.filter_by(
                campanha_id=tarefa.campanha_id,
                tipo=tipo_anterior,
                status='concluida'
            ).first()
        
        return None
    
    def marcar_tarefa_erro(self, tarefa: Tarefa, erro: str):
        """Marca uma tarefa como erro"""
        tarefa.status = 'erro'
        tarefa.erro = erro
        tarefa.concluido_em = datetime.utcnow()
        db.session.commit()
        
        # Marca a campanha como pausada
        campanha = Campanha.query.get(tarefa.campanha_id)
        if campanha:
            campanha.status = 'pausada'
            db.session.commit()
    
    def finalizar_campanha(self, campanha_id: int):
        """Finaliza uma campanha quando todas as tarefas estão concluídas"""
        campanha = Campanha.query.get(campanha_id)
        if not campanha:
            return
        
        # Verifica se todas as tarefas estão concluídas
        tarefas_pendentes = Tarefa.query.filter_by(
            campanha_id=campanha_id,
            status='pendente'
        ).count()
        
        tarefas_processando = Tarefa.query.filter_by(
            campanha_id=campanha_id,
            status='processando'
        ).count()
        
        if tarefas_pendentes == 0 and tarefas_processando == 0:
            campanha.status = 'concluida'
            campanha.atualizado_em = datetime.utcnow()
            db.session.commit()
            logger.info(f"Campanha {campanha_id} finalizada")
    
    def obter_estatisticas(self) -> Dict[str, Any]:
        """Retorna estatísticas do sistema"""
        return {
            'agentes_disponiveis': len(self.agentes),
            'executando': self.executando,
            'tarefas_pendentes': Tarefa.query.filter_by(status='pendente').count(),
            'tarefas_processando': Tarefa.query.filter_by(status='processando').count(),
            'campanhas_ativas': Campanha.query.filter_by(status='em_andamento').count()
        }

# Instância global do orquestrador
orquestrador = OrquestradorAgentes()

