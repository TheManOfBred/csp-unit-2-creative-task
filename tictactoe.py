from cmu_graphics import *
# Fill me in!
app.player = 1
app.square1 = 0
app.square1Value = None
app.square2 = 0
app.square2Value = None
app.square3 = 0
app.square3Value = None
app.square4 = 0
app.square4Value = None
app.square5 = 0
app.square5Value = None
app.square6 = 0
app.square6Value = None
app.square7 = 0
app.square7Value = None
app.square8 = 0
app.square8Value = None
app.square9 = 0
app.square9Value = None

#draw board
app.boardVisible = True
board= Line(130, 0, 130, 400, visible = app.boardVisible),
Line(260, 0, 260, 400, visible = app.boardVisible),
Line(0, 130, 400, 130, visible = app.boardVisible),
Line(0, 260, 400, 260, visible = app.boardVisible),
def drawCross(crossX, crossY):
    Line(crossX-50, crossY, crossX+50, crossY, fill = 'red', rotateAngle=45, lineWidth = 5)
    Line(crossX-50, crossY, crossX+50, crossY, fill = 'red', rotateAngle= -45, lineWidth = 5)

def drawO(oX, oY):
    Circle(oX, oY, 48, fill = None, border = 'blue', borderWidth = 5)

def onMousePress(mouseX, mouseY):
    #drawing in square 1
    if (app.square1 == 0)&(mouseX<130)&(mouseY<130):
        app.square1+=1
        if app.player ==1:
            drawCross(60, 60)
            app.player+=1
            app.square1Value = 'x'
        elif app.player ==2:
            drawO(60, 60)
            app.player -=1
            app.square1Value = 'o'
        
    #drawing in square 2
    if (app.square2 ==0)&(130<mouseX<260)&(mouseY<130):
        app.square2+=1
        if app.player ==1:
            drawCross(195, 60)
            app.player+=1
            app.square2Value = 'x'
        elif app.player ==2:
            drawO(195, 60)
            app.player -=1
            app.square2Value = 'o'
    #drawing in square 3
    if (app.square3 == 0)&(260<mouseX)&(mouseY<130):
        app.square3+=1
        if app.player ==1:
            drawCross(330, 60)
            app.player+=1
            app.square3Value = 'x'
        elif app.player ==2:
            drawO(330, 60)
            app.player -=1
            app.square3Value = 'o'
    #drawing square 4
    if (app.square4 == 0)&(mouseX<130)&(130<mouseY<260):
        app.square4+=1
        if app.player ==1:
            drawCross(60, 190)
            app.player+=1
            app.square4Value = 'x'
        elif app.player ==2:
            drawO(60, 190)
            app.player -=1
            app.square4Value = 'o'
    #drawing square 5
    if (app.square5 == 0)&(130<mouseX<260)&(130<mouseY<260):
        app.square5+=1
        if app.player ==1:
            drawCross(195, 190)
            app.player+=1
            app.square5Value = 'x'
        elif app.player ==2:
            drawO(195, 190)
            app.player -=1
            app.square5Value = 'o'
    #drawing square 6
    if (app.square6 == 0)&(mouseX>260)&(130<mouseY<260):
        app.square6+=1
        if app.player ==1:
            drawCross(330, 190)
            app.player+=1
            app.square6Value = 'x'
        elif app.player ==2:
            drawO(330, 190)
            app.player -=1
            app.square6Value = 'o'
    #drawing square 7
    if (app.square7 == 0)&(mouseX<130)&(mouseY>260):
        app.square7+=1
        if app.player ==1:
            drawCross(60, 330)
            app.player+=1
            app.square7Value = 'x'
        elif app.player ==2:
            drawO(60, 330)
            app.player -=1
            app.square7Value = 'o'
    #drawing square 8
    if (app.square8 == 0)&(130<mouseX<260)&(mouseY>260):
        app.square8+=1
        if app.player ==1:
            drawCross(195, 330)
            app.player+=1
            app.square8Value = 'x'
        elif app.player ==2:
            drawO(195, 330)
            app.player -=1
            app.square8Value = 'o'
    #drawing square 9
    if (app.square9 == 0)&(mouseX>260)&(mouseY>260):
        app.square9+=1
        if app.player ==1:
            drawCross(330, 330)
            app.player+=1
            app.square9Value = 'x'
        elif app.player ==2:
            drawO(330, 330)
            app.player -=1
            app.square9Value = 'o'
    #x win conditions
    if (app.square1Value == app.square2Value == app.square3Value == 'x'):
        xWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('X WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif (app.square4Value == app.square5Value == app.square6Value == 'x'):
        xWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('X WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif (app.square7Value == app.square8Value == app.square9Value == 'x'):
        xWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('X WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif(app.square1Value == app.square4Value == app.square7Value == 'x'):
        xWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('X WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif(app.square2Value == app.square5Value == app.square8Value == 'x'):
        xWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('X WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif(app.square3Value == app.square6Value == app.square9Value == 'x'):
        xWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('X WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif(app.square1Value == app.square5Value == app.square9Value == 'x'):
        xWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('X WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif(app.square3Value == app.square5Value == app.square7Value == 'x'):
        xWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('X WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    #o win conditions
    if (app.square1Value == app.square2Value == app.square3Value == 'o'):
        oWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('O WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif (app.square4Value == app.square5Value == app.square6Value == 'o'):
        oWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('O WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif (app.square7Value == app.square8Value == app.square9Value == 'o'):
        oWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('O WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif(app.square1Value == app.square4Value == app.square7Value == 'o'):
        oWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('O WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif(app.square2Value == app.square5Value == app.square8Value == 'o'):
        oWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('O WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif(app.square3Value == app.square6Value == app.square9Value == 'o'):
        oWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('O WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif(app.square1Value == app.square5Value == app.square9Value == 'o'):
        oWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('O WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    elif(app.square3Value == app.square5Value == app.square7Value == 'o'):
        oWinScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('O WINS!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
    #draw conditions
    if (app.square1Value!=None)&(app.square2Value!=None)&(app.square3Value!=None)&(app.square4Value!=None)&(app.square5Value!=None)&(app.square6Value!=None)&(app.square7Value!=None)&(app.square8Value!=None)&(app.square9Value!=None):
        drawScreen = Rect(0, 0, 400, 400, fill = 'white'), Label('DRAW!', 200, 200, bold = True, font = 'Comic Sans', size = 50)
            
            
            
            
            
            
            
            
            
            
            
            
cmu_graphics.run()            