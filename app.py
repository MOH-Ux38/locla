from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/geo', methods=['GET'])
def get_geo_location():
    headers = {
        'authority': 'geolocation.onetrust.com',
        'accept': 'application/json',
        'accept-language': 'ar-IQ,ar;q=0.9,en-US;q=0.8,en;q=0.7',
        'origin': 'https://www.netflix.com',
        'referer': 'https://www.netflix.com/',
        'sec-ch-ua': '"Not-A.Brand";v="99", "Chromium";v="124"',
        'sec-ch-ua-mobile': '?1',
        'sec-ch-ua-platform': '"Android"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'cross-site',
        'user-agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36',
    }

    try:
        response = requests.get(
            'https://geolocation.onetrust.com/cookieconsentpub/v1/geo/location',
            headers=headers,
            timeout=10
        )

        if response.status_code == 200:
            return jsonify({
                "status": "success",
                "from": "Netflix Geo Check",
                "data": response.json()
            })
        else:
            return jsonify({
                "status": "error",
                "details": f"HTTP Error: {response.status_code}"
            }), response.status_code

    except Exception as e:
        return jsonify({
            "status": "error",
            "details": str(e)
        }), 500


@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "message": "Welcome to GeoLocation API",
        "usage": "Use /geo to get location info from Netflix system",
        "example": "/geo"
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)