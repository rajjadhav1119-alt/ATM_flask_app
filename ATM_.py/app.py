class ATM:
    def __init__(self):
        self.pin=1908
        self.balance=5000
    def login(self,enter_pin):
        return enter_pin== self.pin

    def check_balance(self):
        return self.balance

    def deposit(self,amount):
        
        if amount>0:
            self.balance +=amount
            return"Money Deposited:"
        else:
            return"Invalid amount:"

    def withdraw(self,amount):
        
        if amount<=0:
            return"Invalid amoount:"
        elif amount>self.balance:
            return"Insufficent amount:"
        else:
            self.balance-=amount
            return"please collect your cash:"

from flask import Flask ,render_template,request,session,redirect

app=Flask(__name__)
app.secret_key ="secret123"
atm=ATM()
@app.route("/",methods=["GET","POST"])
def login():
    if "attempts" not in session:
        session["attempts"]=0

    if session["attempts"]>=3:
        return "ATM access blocked this session"
    if request.method =="POST":
        pin=int(request.form["pin"])
        if atm.login(pin):
            session["attempts"]=0
            session["logged_in"]=True
            return redirect("/menu")
        else:
            session["attempts"]+=1
            left=3-session["attempts"]
            return render_template("login.html",msg=f"Invalid pin.Attempts left:{left}")
    return render_template("login.html",msg="")

@app.route("/menu")
def menu():
    if not session.get("logged_in"):
        return redirect("/")
    return render_template("menu.html")

@app.route("/balance")
def balance():
    if not session.get("logged_in"):
        return redirect("/")
    return f"Balance: {atm.check_balance()} <br><a href='/menu'>Back</a>"

@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    if not session.get("logged_in"):
        return redirect("/")
    msg = ""
    if request.method == "POST":
        amount = int(request.form["amount"])
        msg = atm.deposit(amount)
    return render_template("amount.html", title="Deposit", msg=msg)

@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    if not session.get("logged_in"):
        return redirect("/")
    msg = ""
    if request.method == "POST":
        amount = int(request.form["amount"])
        msg = atm.withdraw(amount)
    return render_template("amount.html", title="Withdraw", msg=msg)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True,port=5001)






            
                  