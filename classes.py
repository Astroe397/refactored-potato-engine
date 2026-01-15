orename = ["Ore","Oil","Gravel","iron","copper","aluminium","uranium","enriched uranium","gold","plastic","fuel","nuclear fuel","food","consumer goods","electronics","Chips"]
"""for x in range(0,len(orename),1):
    print(f"{x} {orename[x]}")
"""

class doublejoint:
    def __init__(self,x,y):
        x = int(x)
        y = int(y)
        self.one = x
        self.two = y

class planet:
    def __init__(self):
        self.name=""
        self.pop=0
        self.facilities = []

class ship:
    def __init__(self):
        self.name=""
        self.mhealth=0
        self.health=0
        self.attrition=False

class shiprec:
    def __init__(self,x,y,m):
        self.name=x
        self.time=int(y)
        self.mhealth=m
        self.cores=[]

class shiptrack:
    def __init__(self,x,y,z):
        self.name = z
        self.dupeid=int(x)
        self.time = int(y)

class facStats:  #        also known as recipies
    def __init__(self):
        self.name=""
        self.pores = [] #produces
        self.lores = [] #uses
        self.cores = [] # costs
        self.time = 0
        
    def addPORES(self,z,y):
        x = len(self.pores)
        self.pores.append(x)
        self.pores[x] = doublejoint(z,y)
    def addLORES(self,z,y):
        x = len(self.lores)
        self.lores.append(x)
        self.lores[x] = doublejoint(z,y)
    def addCORES(self,z,y):
        x = len(self.cores)
        self.cores.append(x)
        self.cores[x] = doublejoint(z,y)

class facTrack:
    def __init__(self,x,y,z):
        self.dupeid = x
        self.loc = y
        self.time = z

class facREAL:
    def __init__(self):
        self.name=""
        self.pores=[]
        self.lores=[]
    def addP(self,z,y):
        z = int(z)
        y = int(y)
        x=len(self.pores)
        self.pores.append(x)
        self.pores[x] = doublejoint(z,y)
    def addL(self,z,y):
        x=len(self.lores)
        self.lores.append(x)
        self.lores[x] = doublejoint(z,y)


class playerStats:
    def __init__(self):
        self.planets = []#
        self.ships=[]#
        self.recipies = []#
        self.buildingfac=[]#
        self.shiprecipies = []#
        self.buildingship=[]
        self.treasure = []#
        for x in range(0,len(orename),1):
            self.treasure.append(0)
        self.playerRMEM1=0
    
    def addplanet(self,setname):
        x = len(self.planets)
        self.planets.append(x)
        self.planets[x] = planet()
        self.planets[x].name = setname

    def addrecipie(self,setname, timeto):
        x = len(self.recipies)
        self.recipies.append(0)
        self.recipies[x] = facStats()
        self.recipies[x].name = setname
        self.recipies[x].time = timeto

    def buildFAC(self, id , planetid):
        print("buildFAC intialized")
        mem1=self.recipies[id].time
        x = len(self.buildingfac)
        self.buildingfac.append(x)
        mem1 = int(mem1)
        id = int(id)
        planetid = int(planetid)
        self.buildingfac[x] = facTrack(id,planetid,mem1)
        
    