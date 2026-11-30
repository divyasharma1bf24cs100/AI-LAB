def is_var(x):
    return isinstance(x, str) and x[0].islower()

def occurs(var, x, subst):
    if var == x:
        return True
    if is_var(x) and x in subst:
        return occurs(var, subst[x], subst)
    if isinstance(x, list):
        return any(occurs(var, arg, subst) for arg in x[1:])
    return False

def unify(x, y, subst=None):
    if subst is None: subst = {}
    if subst is None or x == y:
        return subst

    if is_var(x):
        if x in subst: return unify(subst[x], y, subst)
        if occurs(x, y, subst): return None
        subst[x] = y
        return subst

    if is_var(y):
        return unify(y, x, subst)

    if isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        for a, b in zip(x, y):
            subst = unify(a, b, subst)
            if subst is None: return None
        return subst

    return None

e1 = ['Knows', 'John', 'x']
e2 = ['Knows', 'y', ['Mother', 'y']]

print("MGU:",unify(e1, e2)) 
