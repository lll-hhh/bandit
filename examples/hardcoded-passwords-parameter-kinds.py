# Possible hardcoded password: 'kwonly_secret'
# Severity: Low   Confidence: Medium
def kwonly_default(user, *, password="kwonly_secret"):
    pass


# Possible hardcoded password: 'posonly_secret'
# Severity: Low   Confidence: Medium
def posonly_default(password="posonly_secret", /):
    pass


# Possible hardcoded password: 'mixed_secret'
# Severity: Low   Confidence: Medium
def mixed_posonly_default(user="admin", /, password="mixed_secret"):
    pass


# ... but not:
def mixed_posonly_none(user="admin", /, password=None):
    pass


def kwonly_none(user, *, password=None):
    pass


def kwonly_no_default(user, *, password):
    pass
