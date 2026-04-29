from flask import Flask

from near_flask import NearFlask, current_near_account, require_near_account

app = Flask(__name__)
NearFlask(app)


@app.get("/me")
@require_near_account
def me():
    return {"near_account_id": current_near_account()}


if __name__ == "__main__":
    app.run(debug=True)
