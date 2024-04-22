from flask import Blueprint, jsonify, current_app, request

bp = Blueprint('notifications', __name__, url_prefix='/notifications')

@bp.route('/sendNotification', methods=['POST'])
def send_notifications():
    data = request.get_json()
    raise Exception(data)
