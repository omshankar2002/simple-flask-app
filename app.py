from flask import Flask

app = Flask(__name__)

@app.route("/")
def main():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Welcome | Flask App</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
                font-family: 'Segoe UI', sans-serif;
            }

            body {
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                background: linear-gradient(135deg, #141e30, #243b55);
                color: white;
            }

            .container {
                text-align: center;
                background: rgba(255, 255, 255, 0.08);
                padding: 60px 45px;
                border-radius: 20px;
                backdrop-filter: blur(12px);
                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
                max-width: 550px;
                width: 90%;
            }

            .icon {
                font-size: 55px;
                margin-bottom: 20px;
            }

            h1 {
                font-size: 38px;
                margin-bottom: 15px;
            }

            p {
                color: #cbd5e1;
                font-size: 17px;
                line-height: 1.6;
                margin-bottom: 30px;
            }

            a {
                display: inline-block;
                padding: 13px 28px;
                background: #38bdf8;
                color: #0f172a;
                text-decoration: none;
                border-radius: 8px;
                font-weight: bold;
                transition: 0.3s;
            }

            a:hover {
                background: #7dd3fc;
                transform: translateY(-3px);
            }

            .footer {
                margin-top: 35px;
                font-size: 13px;
                color: #94a3b8;
            }
        </style>
    </head>

    <body>
        <div class="container">
            <div class="icon">🚀</div>

            <h1>Welcome!</h1>

            <p>
                Your Flask application is running successfully.
                Explore the application and discover what's possible.
            </p>

            <a href="/how-are-you">Say Hello</a>

            <div class="footer">
                Powered by Python Flask | Port 5000
            </div>
        </div>
    </body>
    </html>
    """


@app.route("/how-are-you")
def hello():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>How Are You?</title>
        <style>
            body {
                background: linear-gradient(135deg, #141e30, #243b55);
                color: white;
                font-family: Arial, sans-serif;
                text-align: center;
                padding-top: 150px;
            }

            .card {
                background: rgba(255,255,255,0.1);
                display: inline-block;
                padding: 50px;
                border-radius: 20px;
            }

            h1 {
                font-size: 35px;
            }

            p {
                color: #cbd5e1;
                font-size: 20px;
            }

            a {
                color: #38bdf8;
                text-decoration: none;
            }
        </style>
    </head>

    <body>
        <div class="card">
            <h1>😊 I Am Good!</h1>
            <p>I am good, how about you?</p>
            <a href="/">← Back to Home</a>
        </div>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
