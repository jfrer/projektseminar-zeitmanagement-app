from projektApp import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True) #debug=True: bei jeder Änderung wird Webserver automatisch neugestartet
    #host='0.0.0.0'