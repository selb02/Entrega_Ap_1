from flask import Blueprint, request, jsonify
from controllers.funcionario_controller import criar_funcionario, listar_funcionarios, get_funcionario, atualizar_funcionario, deletar_funcionario

funcionario_bp = Blueprint('funcionario_bp', __name__)

@funcionario_bp.route('', methods=['POST'])
def criar():
    """Descrição: criar — , methods=[\n\n    Descreva aqui o propósito desta rota.\n    """
    data = request.get_json() or {}
    res = criar_funcionario(data)
    if isinstance(res, tuple) and hasattr(res[0], '__class__') and res[1]==201:
        f = res[0]
        return jsonify({'id':f.id, 'nome':f.nome}), 201
    return jsonify(res[0]), res[1]

@funcionario_bp.route('', methods=['GET'])
def listar():
    """Descrição: listar — , methods=[\n\n    Descreva aqui o propósito desta rota.\n    """
    fs = listar_funcionarios()
    return jsonify([{'id':f.id, 'nome':f.nome, 'cargo':f.cargo} for f in fs])

@funcionario_bp.route('/<int:fid>', methods=['GET'])
def get_one(fid):
    """Descrição: get_one — /<int:fid>\n\n    Descreva aqui o propósito desta rota.\n    """
    f = get_funcionario(fid)
    if not f:
        return jsonify({'error':'não encontrado'}), 404
    return jsonify({'id':f.id, 'nome':f.nome, 'cargo':f.cargo, 'cpf':f.cpf})

@funcionario_bp.route('/<int:fid>', methods=['PUT'])
def atualizar(fid):
    """Descrição: atualizar — /<int:fid>\n\n    Descreva aqui o propósito desta rota.\n    """
    data = request.get_json() or {}
    res = atualizar_funcionario(fid, data)
    if isinstance(res, tuple) and hasattr(res[0], '__class__'):
        f = res[0]; status = res[1]
        return jsonify({'id':f.id, 'nome':f.nome, 'cargo':f.cargo}), status
    return jsonify(res[0]), res[1]

@funcionario_bp.route('/<int:fid>', methods=['DELETE'])
def deletar(fid):
    """Descrição: deletar — /<int:fid>\n\n    Descreva aqui o propósito desta rota.\n    """
    res = deletar_funcionario(fid)
    return jsonify(res[0]), res[1]