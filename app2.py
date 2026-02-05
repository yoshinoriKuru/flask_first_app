from flask import Flask, render_template, request


app = Flask("__name__")

# @app.route('login/')
# def login(foo):
#     return render_template('login')


# @app.get("/login")
# def _login_get():
#     if request.method == "GET":
#         return """
#             <form action="/login" method="POST">
#                 Password: <input type="text" /><br>
#                 <input type="submit" value="Login">
#             </form>
#         """
    
# @app.post("/login")
# def _login_post():
#     return "Logged in successfull!!"

@app.route("/login", methods=["GET", "POST"])
def login():
    print(request.method)
    if request.method == "GET":
        return """
        <form action="/login" method="POST">
            Password: <input type="text" /><br>
            <input type="submit" value="Login">
        </form>
        """
    else:
        return "Logged in! successfull"


if __name__ == '__main__':
    app.run(port=8000, debug=True)  
