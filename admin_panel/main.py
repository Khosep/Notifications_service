from admin_panel.src import create_app
from flask import request, Response

app = create_app()


@app.route('/api/events', methods=['POST'])
def api_url():
    data = request.get_json()
    print(f"Я получил запрос с данными {data}")

    return Response(status=200)



