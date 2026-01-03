import imported_admin as ia

msg = ia.Admin()
msg.priviledge.show_priviledges()

msn = ia.User('john', 'connor', 'male', '12/07/2090')
msn.describe_user()
msn.greet_user()