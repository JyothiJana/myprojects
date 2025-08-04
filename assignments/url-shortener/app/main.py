from flask import Flask, jsonify, request, redirect
from app.models import save_url, get_url, increment_clicks
from app.utils import generate_short_code, is_valid_url
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get('url')

    if not original_url or not is_valid_url(original_url):
        return jsonify({"error": "Invalid URL"}), 400

    short_code = generate_short_code()
    save_url(short_code, original_url)

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }), 201  # return 201 CREATED

@app.route('/<short_code>')
def redirect_short_url(short_code):
    url_data = get_url(short_code)
    if url_data:
        increment_clicks(short_code)
        return redirect(url_data['url'])
    else:
        return jsonify({"error": "URL not found"}), 404

@app.route('/api/stats/<short_code>')
def url_stats(short_code):
    url_data = get_url(short_code)
    if url_data:
        # Return only the required keys
        return jsonify({
            "url": url_data["url"],
            "clicks": url_data["clicks"],
            "created_at": url_data["created_at"]
        }), 200
    else:
        return jsonify({"error": "URL not found"}), 404

@app.route('/')
def health_check():
    return jsonify({"status": "healthy", "service": "URL Shortener API"})

@app.route('/api/health')
def api_health():
    return jsonify({"status": "ok", "message": "URL Shortener API is running"})

if __name__ == '__main__':
    app.run(debug=True)
