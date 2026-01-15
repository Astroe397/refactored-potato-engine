import classes as c
import discord
import yaml 
from discord.ext import commands

player = c.playerStats()

BOT_TOKEN = "" # insert token code here
CHANNEL_ID = 1388493591403561011

bot = commands.Bot(command_prefix="!",intents=discord.Intents.all())
try:
    with open("ztreasure.yaml","r") as f:
        data = yaml.safe_load(f)
        for x in range(0,len(data),1):
            player.treasure[x] = data[x]
        f.close()

    with open("zplanets.yaml","r") as f:
        data = yaml.safe_load(f)
        for x in range(0,len(data),1):
            temppp = len(player.planets)
            player.planets.append(0)
            player.planets[temppp] = c.planet()
            player.planets[temppp].name = data[x][0]
            for y in range(0,len(data[x][1]),1):
                temppp2 = len(player.planets[temppp].facilities)
                player.planets[temppp].facilities.append(0)
                player.planets[temppp].facilities[temppp2] = c.facREAL()
                for z in range(0,len(data[x][1][y]),1):
                    """print(data[x][1][y][z])
                    print(z)"""
                    if z == 0:
                        player.planets[temppp].facilities[temppp2].name = data[x][1][y][z]
                        """print(data[x][1][y][z])"""
                    if z == 1:
                        for l in range(0,len(data[x][1][y][z]),1):
                            player.planets[temppp].facilities[temppp2].addP(data[x][1][y][z][l][0],data[x][1][y][z][l][1])
                    elif z ==2:
                        for l in range(0,len(data[x][1][y][z]),1):
                            """print(data[x][1][y][z][l])"""
                            player.planets[temppp].facilities[temppp2].addL(data[x][1][y][z][l][0],data[x][1][y][z][l][1])
        f.close()

    with open("zbuildingfac.yaml","r") as f:
        data = yaml.safe_load(f)
        for x in range(0,len(data),1):
            """print(data[x])"""
            temppp = len(player.buildingfac)
            player.buildingfac.append(0)
            player.buildingfac[temppp] = c.facTrack(data[x][0],data[x][1],data[x][2])
        f.close()

    with open("zrecipies.yaml","r") as f:
        data = yaml.safe_load(f)
        for x in range(0,len(data),1):
            """print(data[x])"""
            temppp = len(player.recipies)
            player.recipies.append(0)
            player.recipies[temppp] = c.facStats()
            player.recipies[temppp].name = data[x][0]
            player.recipies[temppp].time = data[x][1]
            for y in range(0,len(data[x]),1):
                if y == 2:
                    """print(data[x][y])"""
                    for z in range(0,len(data[x][y]),1):
                        """print(data[x][y][z])"""
                        player.recipies[temppp].addPORES(data[x][y][z][0],data[x][y][z][1])
                if y == 3:
                    for z in range(0,len(data[x][y]),1):
                        player.recipies[temppp].addLORES(data[x][y][z][0],data[x][y][z][1])
                if y == 4:
                    for z in range(0,len(data[x][y]),1):
                        player.recipies[temppp].addCORES(data[x][y][z][0],data[x][y][z][1])
        f.close()

    with open("zshiprecipies.yaml","r")as f:
        data = yaml.safe_load(f)
        for x in range(0,len(data),1):
            """print(data[x])"""
            temppp = len(player.shiprecipies)
            player.shiprecipies.append(0)
            corecarry=[]
            
                        
            player.shiprecipies[temppp] = c.shiprec(data[x][0],data[x][1],data[x][2])
            for y in range(0,len(data[x]),1):
                if y == 3:
                    for z in range(0,len(data[x][y]),1):
                        player.shiprecipies[temppp].cores.append(c.doublejoint(data[x][y][z][0],data[x][y][z][1]))
        f.close()

    with open("zbuildingship.yaml","r") as f:
        data = yaml.safe_load(f)
        for x in range(0,len(data),1):
            player.buildingship.append(c.shiptrack(data[x][1],data[x][2],data[x][0]))
        f.close()

    with open("zships.yaml","r") as f:
        data = yaml.safe_load(f)
        for x in range(0,len(data),1):
            print(data[x])
            temppp = len(player.ships)
            player.ships.append(c.ship)
            player.ships[temppp].name = data[x][0]
            player.ships[temppp].mhealth=data[x][1]
            player.ships[temppp].health =data[x][2]
            player.ships[temppp].attrition =data[x][3]
        f.close()
except:
    print("loading failed")
@bot.command()
async def uhh(ctx):
    thing = ctx.author.roles
    vibecheck = False
    for x in thing:
        if x.name == "god":
            vibecheck = True
    if vibecheck == True:
        await ctx.send("""---- List of commands ----
!st (show treasurey)
!sp (show planets)
!ss (show ships)                       
!sr (show recipies)
!ssr (show ship recipies)
!br (build recipie)
!bsr (build ship recipie)


---- Admin commands ----
!ap name (add planet)
!ar name time (add recipie)
!asr name time health (add ship recipie)
!esr (edit ship recipie)
!er (edit recipie)                          
!nt (next turn)                           
""")
    else:
        await ctx.send("""---- List of commands ----
!st (show treasurey)
!sp (show planets)
!ss (show ships)                       
!sr (show recipies)
!ssr (show ship recipies)
!br (build recipie)
!bsr (build ship recipie)

                   
""")
        pass

@bot.command()
async def ss(ctx):
    payload=""
    for x in range(0,len(player.ships),1):
        payload+="ID "+str(x)+"/ Name : "+player.ships[x].name+" / Health : "+str(player.ships[x].health)+"/"+str(player.ships[x].mhealth)+" attrition : "+str(player.ships[x].attrition)+"\n"
    payload+="\n"
    payload+="---- \n ss1 (to see ship data) \n !ss2 id (destroy ship)"
    await ctx.send(payload)

@bot.command()
async def st(ctx):
    payload=""
    for x in range(0,len(player.treasure),1):
        payload+=c.orename[x]+" "+str(player.treasure[x])+"\n"
    await ctx.send(payload)

@bot.command()
async def sp(ctx):
    payload=""
    for x in range(0,len(player.planets),1):
        payload+=str(x)+" "+player.planets[x].name
        payload+="\n"
    payload+="----\n"
    payload+="sp1 (shows planets with facilities)"
    await ctx.send(payload)

@bot.command()
async def sp1(ctx):
    payload= ""
    for x in range(0,len(player.planets),1):
        payload+=str(x)+" "+player.planets[x].name+"\n"
        payload+="---- facilities ----"+"\n"
        for y in range(0,len(player.planets[x].facilities),1):
            payload+=str(y)+" "+player.planets[x].facilities[y].name+"\n"
            if len(player.planets[x].facilities[y].pores) >=1:
                payload+="Produces : "
                for z in range(0,len(player.planets[x].facilities[y].pores),1):
                    pointsval = int(player.planets[x].facilities[y].pores[z].one)
                    payload+=str(player.planets[x].facilities[y].pores[z].two)+" "+c.orename[pointsval]+" "
            payload+="\n"
            if len(player.planets[x].facilities[y].lores) >= 1:
                payload+="Consumes : "
                for z in range(0,len(player.planets[x].facilities[y].lores),1):
                    pointsval = int(player.planets[x].facilities[y].lores[z].one)
                    payload+=str(player.planets[x].facilities[y].lores[z].two)+" "+c.orename[pointsval]+" "
            payload+="\n"
            payload+="\n"
    payload+="\n\n"
    payload+="!rf id planetID (removes facility)"
    await ctx.send(payload)

@bot.command()
async def asr(ctx,name,time,mhealth):
    x = len(player.shiprecipies)
    player.shiprecipies.append(x)
    player.shiprecipies[x] = c.shiprec(name,int(time),int(mhealth))

@bot.command()
async def ssr(ctx):
    payload=""
    for x in range(0,len(player.shiprecipies),1):
        payload+="ID "+str(x)+" / name : "+player.shiprecipies[x].name+" / health : "+str(player.shiprecipies[x].mhealth)+"\n"
        payload+="Costs "
        for y in range(0,len(player.shiprecipies[x].cores),1):
            payload+=str(player.shiprecipies[x].cores[y].two)+" "+c.orename[player.shiprecipies[x].cores[y].one]+" "
    await ctx.send(payload)

@bot.command()
async def esr(ctx):
    payload=""
    for x in range(0,len(player.shiprecipies),1):
        payload+=str(x)+" "+player.shiprecipies[x].name
    payload+="\n----\n!esr1 id (select ship to edit)\n!esr2 oretype howmuch (add ore) \n !esr3 (clears)"
    await ctx.send(payload)
@bot.command()
async def esr1(ctx,id):
    id = int(id)
    player.playerRMEM1= id

@bot.command()
async def esr2(ctx,type,howmuch):
    type = int(type)
    howmuch = int(howmuch)
    dontdo = False
    for x in range(0,len(player.shiprecipies[player.playerRMEM1].cores),1):
        if player.shiprecipies[player.playerRMEM1].cores[x].one == type:
            player.shiprecipies[player.playerRMEM1].cores[x].two+= howmuch
            dontdo = True
    if dontdo == False:
        x= len(player.shiprecipies[player.playerRMEM1].cores)
        player.shiprecipies[player.playerRMEM1].cores.append(x)
        player.shiprecipies[player.playerRMEM1].cores[x] = c.doublejoint(type,howmuch)

@bot.command()
async def esr3(ctx):
    for x in range(0,len(player.shiprecipies[player.playerRMEM1].cores),1):
        if player.shiprecipies[player.playerRMEM1].cores[x].two == 0:
            player.shiprecipies[player.playerRMEM1].cores.pop(x)
            break

@bot.command()
async def rf(ctx,id,planetid):
    player.planets[int(planetid)].facilities.pop(int(id))
    await ctx.send("Removed facility")

@bot.command()
async def bsr(ctx):
    payload=""
    for x in range(0,len(player.shiprecipies),1):
        payload+=str(x)+" "+player.shiprecipies[x].name+"\n"

    payload+="----\n!bsr1 id (builds selected recipie)\n!bsr2 (shows building ships)\n!bsr3 id (cancels ship from build list)"
    await ctx.send(payload)

@bot.command()
async def bsr1(ctx,id):
    id = int(id)
    vibecheckpass=True
    for x in range(0,len(player.shiprecipies[id].cores),1):
        if player.treasure[player.shiprecipies[id].cores[x].one] > player.shiprecipies[id].cores[x].two:
            vibecheckpass = True
        else:
            vibecheckpass = False
    if vibecheckpass == True:
        time = player.shiprecipies[id].time
        name = player.shiprecipies[id].name
        x = len(player.buildingship)
        player.buildingship.append(x)
        player.buildingship[x] = c.shiptrack(id,time,name)
        for x in range(0,len(player.shiprecipies[id].cores),1):
            player.treasure[player.shiprecipies[id].cores[x].one]-=player.shiprecipies[id].cores[x].two
        await ctx.send(f"building {name}")
    else:
        await ctx.send("fucl you. not enough resources")

@bot.command()
async def bsr2(ctx):
    payload=""
    for x in range(0,len(player.buildingship),1):
        payload+=str(x)+" "+player.buildingship[x].name+" will be built in "+str(player.buildingship[x].time)+"\n"
    await ctx.send(payload)
    if len(player.buildingship) == 0:
        await ctx.send("Nothing building")

@bot.command()
async def sr(ctx):
    payload=""
    if len(player.recipies) > 0 :
        payload+="---- Recipies ----\n"
        for x in range(0,len(player.recipies),1):
            payload+="ID "+str(x)+" | Name : "+player.recipies[x].name+" | Time taken to build : "
            payload+=str(player.recipies[x].time)+"\n"
            if len(player.recipies[x].pores) > 0:
                payload+="Produces ---- "
                for y in range(0,len(player.recipies[x].pores),1):
                    payload+=c.orename[player.recipies[x].pores[y].one]+" "+str(player.recipies[x].pores[y].two)
                    payload+=" "
            payload+="\n"
            if len(player.recipies[x].lores) > 0:
                payload+="Consumes ---- "
                for y in range(0,len(player.recipies[x].lores),1):
                    print(player.recipies[x].lores[y].one)
                    print()
                    payload+=c.orename[player.recipies[x].lores[y].one]+" "+str(player.recipies[x].lores[y].two)
                    payload+=" "
            payload+="\n"
            if len(player.recipies[x].cores) > 0:
                payload+="Cost ---- "
                for y in range(0,len(player.recipies[x].cores),1):
                    print(player.recipies[x].cores[y].one)
                    print()
                    payload+=c.orename[player.recipies[x].cores[y].one]+" "+str(player.recipies[x].cores[y].two)
                    payload+=" "
            payload+="\n"
            payload+="\n"
        await ctx.send(payload)
    else:
        await ctx.send("No recipies")

@bot.command()
async def ap(ctx,setto):
    roles = ctx.author.roles
    for x in roles:
        if x.name == "god":
            player.addplanet(setto)

@bot.command()
async def ar(ctx,nameto,timeto):
    roles = ctx.author.roles
    for x in roles:
        if x.name == "god":
            player.addrecipie(nameto,timeto)

@bot.command()
async def er(ctx):
    payload=""
    for x in range(0,len(player.recipies),1):
        payload+=str(x)
        payload+=" "
        payload+=player.recipies[x].name
        payload+=" \n"
    payload+="---- Awaiting commands ----\n"
    payload+="!oi (shows number to symbolize ore type)\n"
    payload+="!er1 id (sets mem1 to edit specified id)\n"
    payload+="!er2 oretype howmuch (add a produce)\n"
    payload+="!er3 oretype howmuch (add a consumption)\n"
    payload+="!er4 oretype howmuch (add a cost)\n"
    payload+="!er5 (cheks all)"
    await ctx.send(payload)

@bot.command()
async def oi(ctx):
    payload=""
    for x in range(0,len(c.orename),1):
        payload+=str(x)+" "+c.orename[x]+"\n"
    await ctx.send(payload)

@bot.command()
async def er1(ctx,id):
    id = int(id)
    player.playerRMEM1 = id

@bot.command()
async def er2(ctx,oretype,howmuch):
    oretype = int(oretype)
    howmuch = int(howmuch)
    do = True
    for x in range(0,len(player.recipies[player.playerRMEM1].pores),1):
        if player.recipies[player.playerRMEM1].pores[x].one == oretype:
            player.recipies[player.playerRMEM1].pores[x].two += howmuch
            do = False
    if do == True:
        player.recipies[player.playerRMEM1].addPORES(oretype,howmuch)

@bot.command()
async def er3(ctx,oretype,howmuch):
    oretype = int(oretype)
    howmuch = int(howmuch)
    do = True
    for x in range(0,len(player.recipies[player.playerRMEM1].lores),1):
        if player.recipies[player.playerRMEM1].lores[x].one == oretype:
            player.recipies[player.playerRMEM1].lores[x].two += howmuch
            do = False
    if do == True:
        player.recipies[player.playerRMEM1].addLORES(oretype,howmuch)

@bot.command()
async def er4(ctx,oretype,howmuch):
    oretype = int(oretype)
    howmuch = int(howmuch)
    do = True
    for x in range(0,len(player.recipies[player.playerRMEM1].cores),1):
        if player.recipies[player.playerRMEM1].cores[x].one == oretype:
            player.recipies[player.playerRMEM1].cores[x].two += howmuch
            do = False
    if do == True:
        player.recipies[player.playerRMEM1].addCORES(oretype,howmuch)

@bot.command()
async def er5(ctx):
    for x in range(0,len(player.recipies[player.playerRMEM1].pores),1):
        if player.recipies[player.playerRMEM1].pores[x].two == 0:
            player.recipies[player.playerRMEM1].pores.pop(x)
            break

@bot.command()
async def br(ctx):
    payload = ""
    payload+="---- Commands ----\n!sr (see recipies)\n!sp (show planets) \n!br1 recipieID planetID (builds indicated recipie on indicated planet)\n!br2 (shows currently building factoreis)\n!cb id (canceles building of recipie)"
    await ctx.send(payload)

@bot.command()
async def br1(ctx,rid,pid):
    rid = int(rid)
    pid = int(pid)
    vibecheck = False
    if len(player.recipies[rid].cores) > 0:
        for x in range(0,len(player.recipies[rid].cores),1):
            if player.treasure[player.recipies[rid].cores[x].one]-player.recipies[rid].cores[x].two >= 0:
                vibecheck = True
            else:
                vibecheck = False
                await ctx.send("fuck you. not enough resources")
                break
        if vibecheck == True:
            for x in range(0,len(player.recipies[rid].cores),1):
                player.treasure[player.recipies[rid].cores[x].one]-=player.recipies[rid].cores[x].two
            player.buildFAC(rid,pid)
            await ctx.send(f"Building {player.recipies[rid].name} on planet {player.planets[pid].name}")
    else:
        player.buildFAC(rid,pid)
        await ctx.send(f"Building {player.recipies[rid].name} on planet {player.planets[pid].name}")

@bot.command()
async def br2(ctx):
    payload=""
    for x in range(0,len(player.buildingfac),1):
        payload+=str(x)+" "+player.recipies[player.buildingfac[x].dupeid].name+" | Time left to build : "+str(player.buildingfac[x].time)+" "+"\n"
    if len(player.buildingfac) == 0:
        payload+="Nothing Building"
    await ctx.send(payload)

@bot.command()
async def cb(ctx,id):
    player.buildingfac.pop(int(id))
    await ctx.send("Canceled")

@bot.command()
async def ass(ctx,name,mhealth,health,attrition):
    x = len(player.ships)
    player.ships.append(c.ship())
    player.ships[x].name = name
    mhealth = int(mhealth)
    health = int(health)
    attrition = int(attrition)
    player.ships[x].mhealth = mhealth
    player.ships[x].health = health
    if attrition== 0:
        player.ships[x].attrition = False
    else:
        player.ships[x].attrition = True


@bot.command()
async def nt(ctx):
    print("next turn")
    passvibe = True
    roles = ctx.author.roles
    temppp = 0
    redo = True
    for x in roles:
        if x.name == "god":
            while redo == True:
                print("redoing")
                redo = False
                for p in range(0,len(player.buildingfac),1):
                    player.buildingfac[p].time-=1
                    if player.buildingfac[p].time <= 0:
                        lenghttt = len(player.planets[player.buildingfac[p].loc].facilities)
                        player.planets[player.buildingfac[p].loc].facilities.append(c.facREAL())
                        player.planets[player.buildingfac[p].loc].facilities[lenghttt].name = player.recipies[player.buildingfac[p].dupeid].name
                        for r in range(0,len(player.recipies[player.buildingfac[p].dupeid].pores),1):
                            print(player.recipies[player.buildingfac[p].dupeid].pores[r].one,player.recipies[player.buildingfac[p].dupeid].pores[r].two)
                            player.planets[player.buildingfac[p].loc].facilities[lenghttt].addP(player.recipies[player.buildingfac[p].dupeid].pores[r].one,player.recipies[player.buildingfac[p].dupeid].pores[r].two)
                        for r in range(0,len(player.recipies[player.buildingfac[p].dupeid].lores),1):
                            player.planets[player.buildingfac[p].loc].facilities[lenghttt].addL(player.recipies[player.buildingfac[p].dupeid].lores[r].one,player.recipies[player.buildingfac[p].dupeid].lores[r].two)
                        player.buildingfac.pop(p)
                        redo = True
                        break


                """for xx in range(0,len(player.buildingfac),1):
                    player.buildingfac[xx].time-=1
                    if player.buildingfac[xx].time == 0:
                        print(temppp)
                        temppp= len(player.planets[player.buildingfac[temppp].loc].facilities)
                        player.planets[player.buildingfac[xx].loc].facilities.append(temppp)
                        player.planets[player.buildingfac[xx].loc].facilities[temppp] = c.facREAL()
                        player.planets[player.buildingfac[xx].loc].facilities[temppp].name = player.recipies[player.buildingfac[xx].dupeid].name
                        for y in range(0,len(player.recipies[player.buildingfac[xx].dupeid].pores),1):
                            mem1=player.recipies[player.buildingfac[xx].dupeid].pores[y].one
                            mem2=player.recipies[player.buildingfac[xx].dupeid].pores[y].two
                            player.planets[player.buildingfac[xx].loc].facilities[temppp].addP(mem1,mem2)
                        for y in range(0,len(player.recipies[player.buildingfac[xx].dupeid].lores),1):
                            mem1=player.recipies[player.buildingfac[xx].dupeid].lores[y].one
                            mem2=player.recipies[player.buildingfac[xx].dupeid].lores[y].two
                            player.planets[player.buildingfac[xx].loc].facilities[temppp].addL(mem1,mem2)
                        player.buildingfac.pop(xx)
                        redo = True
                        break"""
            
            redo = True
            while redo == True:
                redo = False
                for xx in range(0,len(player.buildingship),1):
                    player.buildingship[xx].time-=1
                    if player.buildingship[xx].time == 0:
                        length = len(player.ships)
                        player.ships.append(length)
                        player.ships[length] = c.ship()
                        player.ships[length].name = player.buildingship[xx].name
                        player.ships[length].mhealth = player.shiprecipies[player.buildingship[xx].dupeid]
                        player.ships[length].health = player.ships[length].mhealth
                        player.buildingship.pop(xx)
                        redo = True
                        break
            payload=""
            for xx in range(0,len(player.planets),1):
                for y in range(0,len(player.planets[xx].facilities),1):
                    passvibe=True
                    for z in range(0,len(player.planets[xx].facilities[y].lores),1):
                        if player.planets[xx].facilities[y].lores[z].two > player.treasure[player.planets[xx].facilities[y].lores[z].one]:
                            passvibe=False
                            payload+="!! Facility : "+player.planets[xx].facilities[y].name+" on planet :" +player.planets[xx].name+" needs : "+str(player.planets[xx].facilities[y].lores[z].two)+" "+c.orename[player.planets[xx].facilities[y].lores[z].one]+" / You have : "+str(player.treasure[player.planets[xx].facilities[y].lores[z].one])+"\n"
                    if passvibe == True:
                        for z in range(0, len(player.planets[xx].facilities[y].pores),1):
                            player.treasure[player.planets[xx].facilities[y].pores[z].one]+=player.planets[xx].facilities[y].pores[z].two
                        for z in range(0,len(player.planets[xx].facilities[y].lores),1):
                            player.treasure[player.planets[xx].facilities[y].lores[z].one]-=player.planets[xx].facilities[y].lores[z].two
            if len(payload) > 0:
                await ctx.send(payload)

@bot.command()
async def oov(ctx):
    payload=""
    for x in range(0,len(player.planets),1):
        data =[]
        data2=[]
        for k in range(0,len(c.orename),1):
            data.append(0)
            data2.append(0)
        for y in range(0,len(player.planets[x].facilities),1):
            for z in range(0,len(player.planets[x].facilities[y].pores),1):
                data[player.planets[x].facilities[y].pores[z].one]+=player.planets[x].facilities[y].pores[z].two
            for z in range(0,len(player.planets[x].facilities[y].lores),1):
                data2[player.planets[x].facilities[y].lores[z].one]+=player.planets[x].facilities[y].lores[z].two
        payload+=player.planets[x].name+" Net income ----\n"
        for k in range(0,len(data),1):
            if data[k] != 0:
                payload+=str(data[k])+" "+c.orename[k]+"\n"
        payload+="Planet net loss ----\n"
        for k in range(0,len(data2),1):
            if data[k] != 0:
                payload+=str(data2[k])+" "+c.orename[k]+"\n"
    await ctx.send(payload)


@bot.command()
async def save(ctx):
    data = []
    porecarry=[]
    lorecarry=[]
    facarry=[]
    for x in range(0,len(player.planets),1):
        porecarry=[]
        lorecarry=[]
        facarry=[]
        for y in range(0,len(player.planets[x].facilities),1):
            for z in range(0,len(player.planets[x].facilities[y].pores),1):
                porecarry.append([player.planets[x].facilities[y].pores[z].one,player.planets[x].facilities[y].pores[z].two])
            for z in range(0,len(player.planets[x].facilities[y].lores),1):
                lorecarry.append([player.planets[x].facilities[y].lores[z].one,player.planets[x].facilities[y].lores[z].two])
            facarry.append([player.planets[x].facilities[y].name,porecarry,lorecarry])
        data.append([player.planets[x].name,facarry])
    print(data)

    with open("zplanets.yaml","w") as f:
        yaml.dump(data,f,default_flow_style=False,)
        f.close()
    
    data = []
    for x in range(0,len(player.treasure),1):
        data.append(player.treasure[x])
    with open("ztreasure.yaml","w") as f:
        yaml.dump(data,f,default_flow_style=False)
        f.close()

    data=[]
    porecarry=[]
    lorecarry=[]
    corecarry=[]
    for x in range(0,len(player.recipies),1):
        porecarry=[]
        lorecarry=[]
        corecarry=[]
        for y in range(0,len(player.recipies[x].pores),1):
            porecarry.append([player.recipies[x].pores[y].one,player.recipies[x].pores[y].two])
        for y in range(0,len(player.recipies[x].lores),1):
            lorecarry.append([player.recipies[x].lores[y].one,player.recipies[x].lores[y].two])
        for y in range(0,len(player.recipies[x].cores),1):
            corecarry.append([player.recipies[x].cores[y].one,player.recipies[x].cores[y].two])

        data.append([player.recipies[x].name,player.recipies[x].time,porecarry,lorecarry,corecarry])
    print(data)

    with open("zrecipies.yaml","w") as f:
        yaml.dump(data,f,default_flow_style=False)
        f.close()
    data=[]
    for x in range(0,len(player.buildingfac),1):
        data.append([player.buildingfac[x].dupeid,player.buildingfac[x].loc,player.buildingfac[x].time])
    print(data)

    with open("zbuildingfac.yaml","w") as f:
        yaml.dump(data,f,default_flow_style=False)
        f.close()
    data=[]

    for x in range(0,len(player.ships),1):
        data.append([player.ships[x].name,player.ships[x].mhealth,player.ships[x].health,player.ships[x].attrition])
    print(data)
    
    with open("zships.yaml","w") as f:
        yaml.dump(data,f,default_flow_style=False)
        f.close()
    data =[]
    corecarry=[]
    for x in range(0,len(player.shiprecipies),1):
        corecarry=[]
        for y in range(0,len(player.shiprecipies[x].cores),1):
            corecarry.append([player.shiprecipies[x].cores[y].one,player.shiprecipies[x].cores[y].two])
        data.append([player.shiprecipies[x].name,player.shiprecipies[x].time,player.shiprecipies[x].mhealth,corecarry])
    print(data)

    with open("zshiprecipies.yaml","w") as f:
        yaml.dump(data,f,default_flow_style=False)
        f.close()
    
    data=[]
    for x in range(0,len(player.buildingship),1):
        data.append([player.buildingship[x].name,player.buildingship[x].dupeid,player.buildingship[x].time])
    print(data)

    with open("zbuildingship.yaml","w") as f:
        yaml.dump(data,f,default_flow_style=False)
        f.close()

@bot.command()
async def hello(ctx):
    await ctx.send("fuck you")
bot.run(BOT_TOKEN)
