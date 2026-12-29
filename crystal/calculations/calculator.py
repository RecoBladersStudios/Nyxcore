import ast, math, operator
_BINARY={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.FloorDiv:operator.floordiv,ast.Mod:operator.mod,ast.Pow:operator.pow}
_UNARY={ast.UAdd:operator.pos,ast.USub:operator.neg}
_FUNCTIONS={"sqrt":math.sqrt,"sin":math.sin,"cos":math.cos,"tan":math.tan,"log":math.log,"log10":math.log10,"abs":abs,"round":round}
_CONSTANTS={"pi":math.pi,"e":math.e}
def calculate(expression:str):
    if len(expression)>200: raise ValueError("Expression is too long")
    try: result=_evaluate(ast.parse(expression,mode="eval").body)
    except (SyntaxError,ZeroDivisionError,OverflowError) as exc: raise ValueError("Invalid arithmetic expression") from exc
    if isinstance(result,(int,float)) and (not math.isfinite(result) or abs(result)>1e100): raise ValueError("Result outside supported range")
    return result
def _evaluate(node):
    if isinstance(node,ast.Constant) and isinstance(node.value,(int,float)) and not isinstance(node.value,bool): return node.value
    if isinstance(node,ast.Name) and node.id in _CONSTANTS: return _CONSTANTS[node.id]
    if isinstance(node,ast.BinOp) and type(node.op) in _BINARY:
        left,right=_evaluate(node.left),_evaluate(node.right)
        if isinstance(node.op,ast.Pow) and abs(right)>1000: raise ValueError("Exponent too large")
        return _BINARY[type(node.op)](left,right)
    if isinstance(node,ast.UnaryOp) and type(node.op) in _UNARY: return _UNARY[type(node.op)](_evaluate(node.operand))
    if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id in _FUNCTIONS and not node.keywords: return _FUNCTIONS[node.func.id](*[_evaluate(a) for a in node.args])
    raise ValueError("Only basic arithmetic and approved math functions are supported")
