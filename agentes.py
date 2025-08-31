from flask import Blueprint, request, jsonify
from src.models.agente import db, Agente, Campanha, Tarefa, Resultado
from datetime import datetime
import json

agentes_bp = Blueprint('agentes', __name__)

@agentes_bp.route('/agentes', methods=['GET'])
def listar_agentes():
    """Lista todos os agentes cadastrados"""
    agentes = Agente.query.all()
    return jsonify([agente.to_dict() for agente in agentes])

@agentes_bp.route('/agentes', methods=['POST'])
def criar_agente():
    """Cria um novo agente"""
    data = request.get_json()
    
    if not data or 'nome' not in data or 'tipo' not in data:
        return jsonify({'erro': 'Nome e tipo são obrigatórios'}), 400
    
    agente = Agente(
        nome=data['nome'],
        tipo=data['tipo'],
        configuracao=json.dumps(data.get('configuracao', {}))
    )
    
    db.session.add(agente)
    db.session.commit()
    
    return jsonify(agente.to_dict()), 201

@agentes_bp.route('/agentes/<int:agente_id>', methods=['PUT'])
def atualizar_agente(agente_id):
    """Atualiza um agente existente"""
    agente = Agente.query.get_or_404(agente_id)
    data = request.get_json()
    
    if 'nome' in data:
        agente.nome = data['nome']
    if 'status' in data:
        agente.status = data['status']
    if 'configuracao' in data:
        agente.configuracao = json.dumps(data['configuracao'])
    
    agente.atualizado_em = datetime.utcnow()
    db.session.commit()
    
    return jsonify(agente.to_dict())

@agentes_bp.route('/campanhas', methods=['GET'])
def listar_campanhas():
    """Lista todas as campanhas"""
    campanhas = Campanha.query.all()
    return jsonify([campanha.to_dict() for campanha in campanhas])

@agentes_bp.route('/campanhas', methods=['POST'])
def criar_campanha():
    """Cria uma nova campanha"""
    data = request.get_json()
    
    if not data or 'nome' not in data or 'objetivo' not in data:
        return jsonify({'erro': 'Nome e objetivo são obrigatórios'}), 400
    
    campanha = Campanha(
        nome=data['nome'],
        objetivo=data['objetivo'],
        tema_principal=data.get('tema_principal'),
        palavras_chave=json.dumps(data.get('palavras_chave', []))
    )
    
    db.session.add(campanha)
    db.session.commit()
    
    return jsonify(campanha.to_dict()), 201

@agentes_bp.route('/campanhas/<int:campanha_id>/executar', methods=['POST'])
def executar_campanha(campanha_id):
    """Inicia a execução de uma campanha"""
    campanha = Campanha.query.get_or_404(campanha_id)
    
    if campanha.status != 'planejamento':
        return jsonify({'erro': 'Campanha deve estar em planejamento para ser executada'}), 400
    
    # Atualiza status da campanha
    campanha.status = 'em_andamento'
    campanha.atualizado_em = datetime.utcnow()
    
    # Cria tarefas para cada agente na sequência correta
    agentes_ordem = ['estrategista', 'redator', 'midia_social', 'analista']
    
    for i, tipo_agente in enumerate(agentes_ordem):
        agente = Agente.query.filter_by(tipo=tipo_agente, status='ativo').first()
        if agente:
            tarefa = Tarefa(
                agente_id=agente.id,
                campanha_id=campanha.id,
                tipo=tipo_agente,
                entrada=json.dumps({
                    'objetivo': campanha.objetivo,
                    'tema_principal': campanha.tema_principal,
                    'palavras_chave': json.loads(campanha.palavras_chave) if campanha.palavras_chave else [],
                    'ordem': i
                })
            )
            db.session.add(tarefa)
    
    db.session.commit()
    
    return jsonify({
        'mensagem': 'Campanha iniciada com sucesso',
        'campanha': campanha.to_dict()
    })

@agentes_bp.route('/campanhas/<int:campanha_id>/status', methods=['GET'])
def status_campanha(campanha_id):
    """Retorna o status detalhado de uma campanha"""
    campanha = Campanha.query.get_or_404(campanha_id)
    tarefas = Tarefa.query.filter_by(campanha_id=campanha_id).all()
    resultados = Resultado.query.filter_by(campanha_id=campanha_id).all()
    
    return jsonify({
        'campanha': campanha.to_dict(),
        'tarefas': [tarefa.to_dict() for tarefa in tarefas],
        'resultados': [resultado.to_dict() for resultado in resultados]
    })

@agentes_bp.route('/tarefas/pendentes', methods=['GET'])
def tarefas_pendentes():
    """Lista tarefas pendentes para processamento"""
    tarefas = Tarefa.query.filter_by(status='pendente').order_by(Tarefa.criado_em).all()
    return jsonify([tarefa.to_dict() for tarefa in tarefas])

@agentes_bp.route('/tarefas/<int:tarefa_id>/processar', methods=['POST'])
def processar_tarefa(tarefa_id):
    """Marca uma tarefa como processando e retorna seus dados"""
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    
    if tarefa.status != 'pendente':
        return jsonify({'erro': 'Tarefa não está pendente'}), 400
    
    tarefa.status = 'processando'
    tarefa.iniciado_em = datetime.utcnow()
    db.session.commit()
    
    return jsonify(tarefa.to_dict())

@agentes_bp.route('/tarefas/<int:tarefa_id>/concluir', methods=['POST'])
def concluir_tarefa(tarefa_id):
    """Marca uma tarefa como concluída e salva o resultado"""
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    data = request.get_json()
    
    if tarefa.status != 'processando':
        return jsonify({'erro': 'Tarefa não está sendo processada'}), 400
    
    tarefa.status = 'concluida'
    tarefa.concluido_em = datetime.utcnow()
    tarefa.saida = json.dumps(data.get('resultado', {}))
    
    db.session.commit()
    
    return jsonify(tarefa.to_dict())

@agentes_bp.route('/dashboard', methods=['GET'])
def dashboard():
    """Retorna dados para o dashboard"""
    total_agentes = Agente.query.count()
    agentes_ativos = Agente.query.filter_by(status='ativo').count()
    campanhas_ativas = Campanha.query.filter_by(status='em_andamento').count()
    tarefas_pendentes = Tarefa.query.filter_by(status='pendente').count()
    
    return jsonify({
        'total_agentes': total_agentes,
        'agentes_ativos': agentes_ativos,
        'campanhas_ativas': campanhas_ativas,
        'tarefas_pendentes': tarefas_pendentes
    })

