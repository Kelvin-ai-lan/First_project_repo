class Priviledges:
    def __init__(self):
        self.priviledges = ['can add post', 'can delete post', 'can ban user', 'can recreate rules']
    
    def show_priviledges(self):
        print(f'These are the list of priviledges that the admin can do in a group')
        for self.priv in self.priviledges:
            print(self.priv)
        
    
    


class Admin:
    def __init__(self):
        self.priviledge = Priviledges()
   