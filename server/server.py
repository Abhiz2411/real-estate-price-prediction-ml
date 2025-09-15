from flask import Flask, request, jsonify
import util

app = Flask(__name__)

@app.route('/get_location_names', methods=['GET'])
def get_location_names():
    response = jsonify({
        'locations': util.get_location_names()
    })
    response.headers.add('Access-Control-Allow-Origin', '*')

    return response

# @app.route('/predict_home_price', methods=['GET', 'POST'])
# def predict_home_price():
#     total_sqft = float(request.form['total_sqft'])
#     location = request.form['location']
#     bhk = int(request.form['bhk'])
#     bath = int(request.form['bath'])

#     response = jsonify({
#         'estimated_price': util.get_estimated_price(location,total_sqft,bhk,bath)
#     })
#     response.headers.add('Access-Control-Allow-Origin', '*')

#     return response

# @app.route('/predict_home_price', methods=['POST'])
# def predict_home_price():
#     data = request.get_json()
#     total_sqft = float(data['total_sqft'])
#     location = data['location']
#     bhk = int(data['bhk'])
#     bath = int(data['bath'])

#     response = jsonify({
#         'estimated_price': util.get_estimated_price(location, total_sqft, bhk, bath)
#     })
#     response.headers.add('Access-Control-Allow-Origin', '*')
#     return response
# @app.route('/predict_home_price', methods=['POST'])
# def predict_home_price():
#     print("Headers:", request.headers)
#     print("Raw data:", request.data)
#     data = request.get_json()
#     total_sqft = float(data['total_sqft'])
#     location = data['location']
#     bhk = int(data['bhk'])
#     bath = int(data['bath'])
#     print("Headers:", request.headers)
#     print("Raw data:", request.data)
#     response = jsonify({
#         'estimated_price': util.get_estimated_price(location, total_sqft, bhk, bath)
#     })
#     response.headers.add('Access-Control-Allow-Origin', '*')
#     print("Headers:", request.headers)
#     print("Raw data:", request.data)
#     return response

@app.route('/predict_home_price', methods=['POST'])
def predict_home_price():
    # Accept JSON **or** x-www-form-urlencoded
    payload = request.get_json(silent=True)
    if payload is None or not isinstance(payload, dict):
        # fall back to form data
        payload = request.form.to_dict(flat=True)

    try:
        total_sqft = float(payload.get('total_sqft'))
        bhk = int(payload.get('bhk'))
        bath = int(payload.get('bath'))
        location = payload.get('location')
        if location is None:
            raise KeyError("location")
    except (TypeError, ValueError, KeyError) as e:
        return jsonify({"error": "Invalid payload", "details": str(e)}), 400

    estimated = util.get_estimated_price(location, total_sqft, bhk, bath)
    response = jsonify({"estimated_price": estimated})
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response



if __name__ == "__main__":
    print("Starting Python Flask Server For Home Price Prediction...")
    util.load_saved_artifacts()
    app.run()