from flask import Flask, render_template, request
import requests
import time

app = Flask(__name__)


@app.route('/', methods=['GET'])
def home():

    # =========================
    # INPUT USER
    # =========================

    user_input = request.args.get(
        'coin',
        'BTC'
    ).lower()

    # =========================
    # MAPPING COIN
    # =========================

    coin_mapping = {

        "bitcoin": "BTC",
        "btc": "BTC",

        "ethereum": "ETH",
        "eth": "ETH",

        "solana": "SOL",
        "sol": "SOL",

        "dogecoin": "DOGE",
        "doge": "DOGE",

        "xrp": "XRP",

        "sui": "SUI",

        "pepe": "PEPE",

        "bnb": "BNB"
    }

    # ubah input jadi symbol
    coin = coin_mapping.get(

        user_input,

        user_input.upper()
    )

    # =========================
    # API HYPERLIQUID
    # =========================

    url = "https://api.hyperliquid.xyz/info"

    payload = {
        "type": "allMids"
    }

    try:

        # hitung response time
        start = time.time()

        response = requests.post(

            url,

            json=payload
        )

        end = time.time()

        response_time = round(

            (end - start) * 1000,

            2
        )

        data = response.json()

        # ambil harga coin
        price = data.get(

            coin,

            None
        )

        # =========================
        # FORMAT HARGA INDONESIA
        # =========================

        if price is not None:

            formatted_price = f"{float(price):,.2f}"

            # format US -> Indonesia
            formatted_price = formatted_price.replace(",", "X")
            formatted_price = formatted_price.replace(".", ",")
            formatted_price = formatted_price.replace("X", ".")

            price = formatted_price

        else:

            price = "Coin Not Found"

        api_status = "Connected ✅"

    except Exception as e:

        print("Error:", e)

        price = "N/A"

        api_status = "Disconnected ❌"

        response_time = "Error"

    # =========================
    # RENDER HTML
    # =========================

    return render_template(

        'index.html',

        coin=coin,

        price=price,

        api_status=api_status,

        response_time=response_time
    )


if __name__ == '__main__':

    app.run(debug=True)