from flask import request

ALLOWED_MODULES = ["", "2", "3"]
INVALID_MODULE_MSG = "Invalid module"

@app.route('/')
def index():
    module = request.args.get("module")
    if module not in ALLOWED_MODULES:
        raise ValueError(INVALID_MODULE_MSG)
    exec("import urllib%s as urllib" % module)
    
@app.route('/')
def index2():
    module = request.args.get("module")
    if module not in ALLOWED_MODULES:
        raise ValueError(INVALID_MODULE_MSG)
    exec("import urllib%s as urllib" % module)
    
@app.route('/')
def index3():
    module = request.args.get("module")
    if module not in ALLOWED_MODULES:
        raise ValueError(INVALID_MODULE_MSG)
    exec("import urllib%s as urllib" % module)


@app.route('/')
def index4():
    module = request.args.get("module")
    if module not in ALLOWED_MODULES:
        raise ValueError(INVALID_MODULE_MSG)
    exec("import urllib%s as urllib" % module)

@app.route('/')
def index5():
    module = request.args.get("module")
    if module not in ALLOWED_MODULES:
        raise ValueError(INVALID_MODULE_MSG)
    exec("import urllib%s as urllib" % module)

@app.route('/')
def index6():
    module = request.args.get("module")
    if module not in ALLOWED_MODULES:
        raise ValueError(INVALID_MODULE_MSG)
    exec("import urllib%s as urllib" % module)