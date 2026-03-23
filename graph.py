from cmu_graphics import *
import math
import copy

################## CLASSES ##################
class Board:
    def __init__(self, boardSize, boardLeft, boardTop, minY, maxY, minX, maxX):
        self.size = boardSize
        self.left = boardLeft
        self.top = boardTop
        self.minY = minY
        self.minX = minX
        self.maxY = maxY
        self.maxX = maxX
        self.rows = self.maxY - self.minY
        self.cols = self.maxX - self.minX
        self.cellWidth = self.size/self.cols
        self.cellHeight = self.size/self.rows
        
        #Deterimines the line of x-axis
        if self.maxY >= 0:
            self.xAxis = self.rows - (self.rows - self.maxY)
            self.xAxisValue = self.top + self.xAxis*self.cellHeight #gives the CS Academy line for the x-axis
        else:
            self.xAxis = None
        
        #y-axis
        if self.maxX > 0:
            self.yAxis = self.cols - (self.cols + self.minX)
            self.yAxisValue = self.left + self.yAxis*self.cellWidth #gives the CS Academy line for the y-axis
        elif self.maxX == 0:
            self.yAxis = self.cols
            self.yAxisValue = self.left + self.yAxis*self.cellWidth
        else:
            self.yAxis = None
        
    def __repr__(self):
        return f'Size: {self.size}, Rows: {self.rows}, Cols: {self.cols}, Y-Range: {self.minY, self.maxY},X-Range: {self.minX, self.maxX}'
                        
    def __hash__(self):
        return hash(str(self))
        
    def __eq__(self, other):
        if isinstance(other, Board):
            return ((self.size == other.size) and (self.rows == other.rows) and (self.cols == other.cols)
                    and (self.minY == other.minY) and (self.maxY == self.maxY) and (self.minX == other.minX) and (self.maxX == self.maxX))
                    
    #draws the board
    # def draw(self, app):
    #     drawBoard(app, self.cellWidth, self.cellHeight)
        
class Line:
    def __init__(self, equation, color='red'):
        self.equation = equation #equation given
        self.color = color #color
        self.polynomial = splitParts(self.equation) #splits the equation into a,b,c with the signs
        self.points = []
        
    def __repr__(self):
        return f'{self.equation}'
        
    def __eq__(self, other):
        if isinstance(other, Line):
            return (self.equation == other.equation)
        return False
        
    def __hash__(self):
        return hash(str(self))
            
    def drawLine(self, app, board):
        x = float(app.board.minX)
        while x < float(app.board.maxX) + 0.1:
            x0 = pythonRound(x, 2)
            x1 = pythonRound(x + 0.1, 2)
            y0 = evalPolynomial(self.polynomial, x0)
            y1 = evalPolynomial(self.polynomial, x1)
            xCord0, yCord0 = convertToGraphPoints(app, x0, y0, board)
            xCord1, yCord1 = convertToGraphPoints(app, x1, y1, board)
            self.points.append((x0,y0))
            if (250 <= pythonRound(xCord0, 2) <= 550) and (250 <= pythonRound(xCord1,2) <= 550) and (30 <= pythonRound(yCord0,2) <= 330) and (30 <= pythonRound(yCord1,2) <= 330):
                drawLine(xCord0, yCord0, xCord1, yCord1, fill=self.color, lineWidth = 3)
                if y0 == 0:
                    drawCircle(xCord0, yCord0, 5, fill=self.color, border='black')
                if x0 == 0:
                    drawCircle(xCord0, yCord0, 5, fill=self.color, border='black')
            x += 0.1
        
class Button:
    def __init__(self, btnName, left, top, width, height, color):
        self.name = btnName
        self.top = top
        self.left = left
        self.width = width
        self.height = height
        self.color = color
    
    def __repr__(self):
        return f'{self.name}'
        
    def draw(self, app):
        drawRect(self.left, self.top, self.width, self.height, fill=self.color, border = 'black', opacity = 25)
        drawLabel(self.name, self.left + self.width/2, self.top + self.height/2, bold=True)

################## FUNCTIONS ##################
###drawing board

def drawBoard(app, board):
    cW, cH = board.cellWidth, board.cellHeight
    for row in range(board.rows):
        #drawing the x-axis
        if row == board.xAxis:
            yVal = getCellTopLeft(app, row, 0, board)[1]
            drawLine(225, yVal, 575, yVal, lineWidth = 3, arrowStart = True, arrowEnd = True)
        for col in range(board.cols + 1):
            #drawing y-axis
            if col == board.yAxis and row==0:
                xVal = getCellTopLeft(app, row, col, board)[0]
                drawLine(xVal, 5, xVal, 355, lineWidth = 3, arrowStart = True, arrowEnd = True)
            #find a way to fix this; it layers ontop of each other
            if col < board.cols:
                drawCell(app, row, col, board)

def drawCell(app, row, col, board):
    cellLeft, cellTop = getCellTopLeft(app, row, col, board)
    cellWidth, cellHeight = getCellSize(app, board)
    drawRect(cellLeft, cellTop, cellWidth, cellHeight, fill=None, border = 'black', borderWidth=1)
    drawRect(board.left, board.top, board.size, board.size, fill=None, border='black', borderWidth=2)
          
def getCellTopLeft(app, row, col, board):
    cellWidth, cellHeight = getCellSize(app, board)
    cellLeft = board.left + (col*cellWidth)
    cellTop = board.top + (row*cellHeight)
    return cellLeft, cellTop

def getCellSize(app, board):
    cellWidth = board.size/board.cols
    cellHeight = board.size/board.rows
    return cellWidth, cellHeight
    
###drawing board

      
###updating board  

def changeMaxY(newMax, board): #newMax = int(app.maxY)
    board.maxY = newMax #int(app.maxY)
    if board.maxY < board.minY:
        board.maxY, board.minY = board.minY, board.maxY
    elif board.maxY == board.minY:
        board.maxY = (board.minY + 1)
    board.rows = board.maxY - board.minY
    board.cellHeight = board.size/board.rows
    board.xAxis = board.rows - (board.rows - board.maxY)
    board.xAxisValue = board.top + board.xAxis*board.cellHeight
    

def changeMinY(newMin, board):
    board.minY = newMin
    if board.maxY < board.minY:
        board.maxY, board.minY = board.minY, board.maxY
    elif board.maxY == board.minY:
        board.minY = (board.maxY - 1)
    board.rows = board.maxY - board.minY
    board.cellHeight = board.size/board.rows
    board.xAxis = board.rows - (board.rows - board.maxY)
    board.xAxisValue = board.top + board.xAxis*board.cellHeight
    
    
def changeMaxX(newMax, board):
    board.maxX = newMax
    if board.maxX < board.minX:
        board.maxX, board.minX = board.minX, board.maxX
    elif board.maxX == board.minX:
        board.maxX = (board.minX + 1)
    board.cols = board.maxX - board.minX
    board.cellWidth = board.size/board.cols
    board.yAxis = board.cols - (board.cols + board.minX)
    board.yAxisValue = board.left + board.yAxis*board.cellWidth
    
    
def changeMinX(newMin, board):
    board.minX = newMin
    if board.maxX < board.minX:
        board.maxX, board.minX = board.minX, board.maxX
    elif board.maxX == board.minX:
        board.maxX = (board.minX + 1)
    board.cols = board.maxX - board.minX
    board.cellWidth = board.size/board.cols
    board.yAxis = board.cols - (board.cols + board.minX)
    board.yAxisValue = board.left + board.yAxis*board.cellWidth
    

def resetAxis(app, board):
    changeMaxY(5, board)
    changeMaxX(5, board)
    changeMinY(-5, board)
    changeMinX(-5, board)
    app.maxY = str(board.maxY) 
    app.maxX = str(board.maxX)
    app.minY = str(board.minY)
    app.minX = str(board.minX)
    
def convertToGraphPoints(app, xCord, yCord, board): #changes the x-value on the graph to the actual location in cs academy; EX: 1 --> 430 (xAxis + cellWitdth)
    xAxis, yAxis, cW, cH = board.xAxisValue, board.yAxisValue, board.cellWidth, board.cellHeight
    xLoc, yLoc = yAxis + (xCord*cW), xAxis - (yCord*cH)
    return (xLoc, yLoc)
    
def clearEquations(app):
    app.lines.clear()
    
def getMax(line):
        points = line.points
        currentMax = points[0]
        for p in range(1, len(points)):
            if points[p][1] > currentMax[1]:
                currentMax = points[p]
    
# def getInterceptions(d):
#     intercepts = []
#     d2 = copy.copy(d)
#     for line in d:
#         for l in d2:
#             if d[line] == d2[l]:
#                 continue
            
#             intercepts.append(d[line].points & d2[l].points)
#     return intercepts
    
###updating board  

###evalPolynomial
def splitParts(formula): #BREAKS UP STRING EQUATION --> LIST; args: String
    mathOperators = '+-' #math operations for the graph
    #BASE
    if formula == '':
        return []
    #RECURSIVE
    else:
        #checks if the first character is a math operator
        if formula[0] not in mathOperators:
            formula = '+' + formula #if not, it assumes the first character is positive, adds a '+' at the beginning
        
        origFormula = formula[1:] #basically the old formula w/o the '+'; splits the sign from the original formula
        
        for char in origFormula: #goes through the characters
        
            if char in mathOperators: #if the character is the next math operator, recursive case starts; 
            
                i = origFormula.index(char) #index of operator is stored in i; EX: 2x+3, it gets the index of the '+' which is 2
                #formula gets split
                begin = origFormula[:i] #string before the operator
                rest = origFormula[i:] #string with operator and remaining string
                L = [formula[0], begin] #L[0] holds the starting operator then beginning
                
                return L + splitParts(rest) #recursively adds rest
                
        #when we get to the end of the string, rest is automatically empty; still recursively adds the end;        
        rest = ''
        return [formula[0], origFormula] #+ splitParts(rest) --> going to see if this was unnecessary
        
def setForm(txt, x): #set the form; Args: String, Integer
    #initialize all the values; a,b, and power are empty rn, and xLoc is set to 1 for reasons
    a = b = power = 0
    xLoc = 1
    
    if 'x' in txt:
        xLoc = txt.find('x') #sets xLoc to the index of x
        
    if txt[0] == 'x': #if x is at the start of the text, a is set to 1
        a = 1
    else:
        a = int(txt[0:xLoc]) #otherwise, it's set to the value at the start
        
    if '^' in txt: #finds the power
        power = txt.find('^') #index of the power
        b = int(txt[power + 1]) #b is set to the exponent 
    elif 'x' in txt:
        b = 1 #otherwise sets b to 1
    
    return a*x**b #ax^b; 
    
def evalPolynomial(polynomial, x): #evaluates the polynomial with the x value given; args: List, Integer

    sign = 1 #sign (positive or negative)
    result = 0 #result is set to nothing
    
    for p in polynomial: #goes through the list items
    
        if p == '+': #if item is a plus sign, the sign is made positive
            sign = abs(sign) #done just in case the sign is negative from a previous instance and continues with loop
            continue
        
        if p == '-': #if item is a - sign, the sign is made negative
            sign = -1
            continue
        
        result += setForm(p,x)*sign #adds the result multiplied by the sign
        
    return result 

###evalPolynomial


################## CMU GRAPHICS ##################

#####Model#####
def onAppStart(app):
    app.width = 800
    app.height = 500
    app.board = Board(300, 250, 30, -5, 5, -5, 5)
    app.maxY = str(app.board.maxY)
    app.minY = str(app.board.minY)
    app.maxX = str(app.board.maxX)
    app.minX = str(app.board.minX)
    app.resetBTN = Button('Reset Axes', 350, 400, 100, 40, 'grey')
    app.clearBTN = Button('Clear', 40, 400, 100, 40, 'grey')
    app.changeMaxY = False
    app.changeMaxX = False
    app.changeMinY = False
    app.changeMinX = False
    app.writeEquation = False
    app.equation = ''
    app.lines = dict()
    app.colors = ['red', 'blue', 'green', 'purple', 'cyan', 'orange']

#####View#####
def redrawAll(app):

###buttons
    app.clearBTN.draw(app)
    app.resetBTN.draw(app)
    drawBoard(app, app.board)

###enter equation (left side)
    drawLine(180, 0, 180, app.height, fill='black', lineWidth = 3)
    drawLabel('GraphApp', 90, 30, size=24, fill='black', bold=True)
    drawLabel("Enter a polynomial in 'ax^n' form", 90, 60, size=11, fill='black', bold=True)
    drawRect(10, 80, 160, 40, fill=None, border='grey')
    if app.writeEquation == True:
        drawRect(10, 80, 160, 40, fill='yellow', border='grey', opacity = 25)
    drawLabel(app.equation, 90, 100, size=20)
    lines = list(app.lines.keys())
    
    if len(lines) != 0:
        for i in range(len(lines)):
            drawLabel(f'{lines[i]}', 90, 140 + (30*i), size=20)
    
###max y box
    drawRect(190, 30, 36, 24, fill=None, border = 'black')
    if app.changeMaxY == True:
        drawRect(190, 30, 36, 24, fill='lightBlue', border = 'grey', opacity=50)
    drawLabel('Max Y', 208, 20)
    drawLabel(f'{app.maxY}', 208, 42)
    
###min y box
    drawRect(190, 306, 36, 24, fill=None, border = 'black')
    if app.changeMinY == True:
        drawRect(190, 306, 36, 24, fill='lightBlue', border = 'grey', opacity=50)
    drawLabel(f'{app.minY}', 208, 318)
    drawLabel('Min Y', 208, 340)
    
###min x box
    drawRect(250, 354, 36, 24, fill=None, border = 'black')
    drawLabel(f'{app.minX}', 268, 366)
    if app.changeMinX == True:
        drawRect(250, 354, 36, 24, fill='lightBlue', border = 'grey', opacity=50)
    drawLabel('Min X', 268, 388)
    
###max x box
    drawRect(514, 354, 36, 24, fill=None, border = 'black')
    if app.changeMaxX == True:
        drawRect(514, 354, 36, 24, fill='lightBlue', border = 'grey', opacity=50)
    drawLabel(f'{app.maxX}', 532, 366)
    drawLabel('Max X', 532, 388)
    
###drawing lines
    for line in app.lines:
        app.lines[line].drawLine(app, app.board)
            
###label graphs     
    for row in range(app.board.rows + 1):
        drawLabel(f'{row-5}', 240, 330 - app.board.cellHeight*row)
        
    for col in range(app.board.cols + 1):
        drawLabel(f'{col - 5}', 250 + app.board.cellWidth*col, 340, rotateAngle = 45)
   
#####Controllers#####
def onKeyPress(app, key):
    operators = set(['+','-','^'])
    if app.writeEquation:
        if key=='backspace':
            app.equation = app.equation[:len(app.equation)-1]
        elif key.isdigit() or key=='x' or key in operators:
            app.equation += key
        elif key=='enter':
            colorIndex = len(app.lines)%6
            app.lines[app.equation] = Line(app.equation, color=app.colors[colorIndex])
            app.equation = ''
            app.writeEquation = False
    
    if app.changeMaxY:
        original = app.maxY
        if key=='backspace':
            app.maxY = ''
        elif key.isdigit() or key=='-':
            app.maxY += key
        elif key=='enter':
            if app.maxY == '':
                app.maxY = original
            elif int(app.maxY) > 30:
                changeMaxY(30, app.board)
                app.changeMaxY = False
            else:
                changeMaxY(int(app.maxY), app.board)
                app.changeMaxY = False
                
    elif app.changeMaxX:
        original = app.maxX
        if key=='backspace':
            # app.maxY = app.maxY[:len(app.maxY)-1]
            app.maxX = ''
        elif key.isdigit() or key=='-':
            app.maxX += key
        elif key=='enter':
            if app.maxX == '':
                app.maxX = original
            elif int(app.maxX) > 30:
                changeMaxX(30, app.board)
                app.changeMaxX = False
            else:
                changeMaxX(int(app.maxX), app.board)
                app.changeMaxX = False
                
    elif app.changeMinY:
        original = app.minY
        if key=='backspace':
            app.minY = ''
        elif key.isdigit() or key=='-':
            app.minY += key
        elif key=='enter':
            if app.minY == '':
                app.minY = original
            elif int(app.minY) > 30:
                changeMinY(30, app.board)
                app.changeMinY = False
            else:
                changeMinY(int(app.minY), app.board)
                app.changeMinY = False
        
    elif app.changeMinX:
        original = app.minX
        if key=='backspace':
            app.minX = ''
        elif key.isdigit() or key=='-':
            app.minX += key
        elif key=='enter':
            if app.minX == '':
                app.minX = original
            elif int(app.minX) > 30:
                changeMinX(30, app.board)
                app.changeMinX = False
            else:
                changeMinX(int(app.minX), app.board)
                app.changeMinX = False
        
def onMousePress(app, mouseX, mouseY):
    #equation box
    if (10<mouseX<170) and (80<mouseY<120):
        app.writeEquation = True
    
    #max y
    if (200 < mouseX < 236) and (30 < mouseY < 54):
        app.changeMaxY = True
    #max x
    elif (514 < mouseX < 550) and (354 < mouseY < 378):
        app.changeMaxX = True
    #minY
    elif (190 < mouseX < 226) and (306 < mouseY < 330):
        app.changeMinY = True
    #minX
    elif (250 < mouseX < 286) and (354 < mouseY < 378):
        app.changeMinX = True
    else:
        app.changeMaxY = app.changeMaxX = app.changeMinY = app.changeMinX = False
        
    if (app.resetBTN.left < mouseX < app.resetBTN.left + app.resetBTN.width) and (app.resetBTN.top < mouseY < app.resetBTN.top + app.resetBTN.height):
        resetAxis(app, app.board)
        
    if (app.clearBTN.left < mouseX < app.clearBTN.left + app.clearBTN.width) and (app.clearBTN.top < mouseY < app.clearBTN.top + app.clearBTN.height):
        clearEquations(app)

def main():
    runApp()
    
main()