from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# O endpoint do Contatos será /contatos/resource
@app.route('/contatos/resource', methods=['POST'])
def contatos_resource():
    """
    Endpoint que simula a interação com o Google Contatos via MCP.
    """
    
    # Simulação de autenticação (simplificada)
    auth_header = request.headers.get('X-API-Key')
    if not auth_header or auth_header != 'DEMO_KEY':
        return jsonify({"status": "error", "message": "Autenticação falhou."}), 401
    
    if request.method == 'POST':
        data = request.get_json()
        
        if data and data.get('action') == 'add_contact':
            # Em um servidor real, você usaria a API do Google People (Contatos) aqui.
            name = data.get('name', 'Contato Desconhecido')
            email = data.get('email', 'sem@email.com')
            
            # Simulação de sucesso
            return jsonify({
                "status": "success",
                "message": f"Contato '{name}' ({email}) adicionado com sucesso.",
                "contact_id": "new_contact_id"
            })
            
        return jsonify({"status": "error", "message": "Ação POST não suportada ou formato inválido."}), 400

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint simples para verificar se o servidor está rodando."""
    return "OK", 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=os.environ.get('PORT', 5000))

