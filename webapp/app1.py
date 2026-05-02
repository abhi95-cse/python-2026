from flask import flask,reader_template, render_template,request,redirect

app=flask(__name__ )
@app.route("/")
def home():
     return render_template("index.html")
@app.route("/add")
def add():
     return render_template("add.html")




if __name__=="main__":
     app.run(debug=True)
