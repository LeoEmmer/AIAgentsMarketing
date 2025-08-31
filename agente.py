from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Agente(db.Model):
    __tablename__ = 'agentes'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)  # estrategista, redator, midia_social, analista
    status = db.Column(db.String(20), default='inativo')  # ativo, inativo, processando
    configuracao = db.Column(db.Text)  # JSON com configurações específicas
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    atualizado_em = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relacionamentos
    tarefas = db.relationship('Tarefa', backref='agente', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'tipo': self.tipo,
            'status': self.status,
            'configuracao': json.loads(self.configuracao) if self.configuracao else {},
            'criado_em': self.criado_em.isoformat(),
            'atualizado_em': self.atualizado_em.isoformat()
        }

class Campanha(db.Model):
    __tablename__ = 'campanhas'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(200), nullable=False)
    objetivo = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='planejamento')  # planejamento, em_andamento, concluida, pausada
    tema_principal = db.Column(db.String(300))
    palavras_chave = db.Column(db.Text)  # JSON array
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    atualizado_em = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relacionamentos
    tarefas = db.relationship('Tarefa', backref='campanha', lazy=True)
    resultados = db.relationship('Resultado', backref='campanha', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'objetivo': self.objetivo,
            'status': self.status,
            'tema_principal': self.tema_principal,
            'palavras_chave': json.loads(self.palavras_chave) if self.palavras_chave else [],
            'criado_em': self.criado_em.isoformat(),
            'atualizado_em': self.atualizado_em.isoformat()
        }

class Tarefa(db.Model):
    __tablename__ = 'tarefas'
    
    id = db.Column(db.Integer, primary_key=True)
    agente_id = db.Column(db.Integer, db.ForeignKey('agentes.id'), nullable=False)
    campanha_id = db.Column(db.Integer, db.ForeignKey('campanhas.id'), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)  # pesquisa, redacao, publicacao, analise
    status = db.Column(db.String(20), default='pendente')  # pendente, processando, concluida, erro
    entrada = db.Column(db.Text)  # JSON com dados de entrada
    saida = db.Column(db.Text)  # JSON com dados de saída
    erro = db.Column(db.Text)  # Mensagem de erro se houver
    iniciado_em = db.Column(db.DateTime)
    concluido_em = db.Column(db.DateTime)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'agente_id': self.agente_id,
            'campanha_id': self.campanha_id,
            'tipo': self.tipo,
            'status': self.status,
            'entrada': json.loads(self.entrada) if self.entrada else {},
            'saida': json.loads(self.saida) if self.saida else {},
            'erro': self.erro,
            'iniciado_em': self.iniciado_em.isoformat() if self.iniciado_em else None,
            'concluido_em': self.concluido_em.isoformat() if self.concluido_em else None,
            'criado_em': self.criado_em.isoformat()
        }

class Resultado(db.Model):
    __tablename__ = 'resultados'
    
    id = db.Column(db.Integer, primary_key=True)
    campanha_id = db.Column(db.Integer, db.ForeignKey('campanhas.id'), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)  # blog, social_media, analytics
    plataforma = db.Column(db.String(50))  # twitter, linkedin, blog, etc
    metricas = db.Column(db.Text)  # JSON com métricas coletadas
    url_conteudo = db.Column(db.String(500))
    coletado_em = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'campanha_id': self.campanha_id,
            'tipo': self.tipo,
            'plataforma': self.plataforma,
            'metricas': json.loads(self.metricas) if self.metricas else {},
            'url_conteudo': self.url_conteudo,
            'coletado_em': self.coletado_em.isoformat()
        }

