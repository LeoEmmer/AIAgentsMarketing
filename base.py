from abc import ABC, abstractmethod
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

class AgenteBase(ABC):
    """
    Classe base para todos os agentes de marketing
    """
    
    def __init__(self, nome: str, tipo: str):
        self.nome = nome
        self.tipo = tipo
        self.configuracao = {}
    
    @abstractmethod
    async def executar(self, entrada: Dict[str, Any]) -> Dict[str, Any]:
        """
        Método principal que executa a lógica do agente
        
        Args:
            entrada: Dicionário com dados de entrada para o agente
            
        Returns:
            Dicionário com o resultado da execução
        """
        pass
    
    def validar_entrada(self, entrada: Dict[str, Any], campos_obrigatorios: list) -> bool:
        """
        Valida se a entrada contém todos os campos obrigatórios
        
        Args:
            entrada: Dados de entrada
            campos_obrigatorios: Lista de campos que devem estar presentes
            
        Returns:
            True se válida, False caso contrário
        """
        for campo in campos_obrigatorios:
            if campo not in entrada:
                logger.error(f"Campo obrigatório '{campo}' não encontrado na entrada")
                return False
        return True
    
    def log_inicio(self, entrada: Dict[str, Any]):
        """Log do início da execução"""
        logger.info(f"[{self.nome}] Iniciando execução com entrada: {entrada}")
    
    def log_sucesso(self, resultado: Dict[str, Any]):
        """Log de sucesso na execução"""
        logger.info(f"[{self.nome}] Execução concluída com sucesso")
    
    def log_erro(self, erro: str):
        """Log de erro na execução"""
        logger.error(f"[{self.nome}] Erro na execução: {erro}")
    
    def configurar(self, configuracao: Dict[str, Any]):
        """
        Configura o agente com parâmetros específicos
        
        Args:
            configuracao: Dicionário com configurações do agente
        """
        self.configuracao.update(configuracao)
        logger.info(f"[{self.nome}] Configuração atualizada: {configuracao}")

