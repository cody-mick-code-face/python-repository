import other
#put important varible into the big O maker so you program knows when to stop 
def readfile(name):
    return open(name,"r").read()

def writefile(name,WRITE):
    other_ = open(name,"w")
    other_.write(WRITE)
    other_.close()


def find_varibled(name):
    t = readfile(name).split("\n")

    list_ = []

    for d in range(len(t)):
        if " = " in t[d] and "[" not in t[d]:
            t[d] = (t[d].strip()).split(" = ")[0]
            list_.append(t[d])

    list_ = list(set(list_))

    return list_

def get_ride_of_empty(code):
    new_ = []
    for d in range(len(code)):
        if len(code[d].strip()) != 0:
            new_.append(code[d])
    
    return new_


def indentation_level_line(line):
    level = 0
    for d in range(len(line)):
        if line[d] != " ":
            break
        else:
            level = level+1
    
    return level



def finding_parts(gap):
    parts_postions = []
    for d in range(len(gap)):
        if gap[d] == 0:
            parts_postions.append(d)
    parts_postions.append(d+1)
    return parts_postions


def put_code_into_sections(code,parts_pos):
    code_organised = []
    while len(parts_pos) >= 2:
        code_organised.append(code[parts_pos[0]:parts_pos[1]])
        parts_pos.pop(0)
    return code_organised

def find_varibles(code_organised):
    varibles = []
    found = []
    for d in range(len(code_organised)):
        for dd in range(len(code_organised[d])):
            if "for " not in code_organised[d][dd]:
                if " = " in code_organised[d][dd]:
                    if "+" not in code_organised[d][dd]:
                        if "-" not in code_organised[d][dd]:
                            if "/" not in code_organised[d][dd]:
                                if "*" not in code_organised[d][dd]:
                                        varibles.append(code_organised[d][dd].split(" = "))
                                        found.append([d,code_organised[d][dd].split(" = ")[0]])
    return varibles,found

def varible_type(varibles,found):
    import ast

    for d in range(len(varibles)):
        if type(ast.literal_eval(varibles[d][1])) in (type(list()),type(set()),type(dict())): 
            found[d].append(str(type(ast.literal_eval(varibles[d][1]))))
            varibles[d][1] = str(type(ast.literal_eval(varibles[d][1])))
        else:
            varibles[d] = "@@@"
            found[d] = "@@@"
    
    while "@@@" in varibles:
        varibles.remove("@@@")
        found.remove("@@@")


    return varibles,found

def finding_varible_type(code_organised):
    varibles,found = find_varibles(code_organised)
    varibles_name_type,found = varible_type(varibles,found)
    return varibles_name_type,found

def code_into_varible_type_labled(code_organised,varibles_name_type,found):

    for d in range(len(code_organised)):
        code_organised[d] = "@@@".join(code_organised[d])


    for i in range(len(found)):
        for d in range(len(code_organised)):
            if d >= found[i][0]:
                code_organised[d] = code_organised[d].replace(" "+found[i][1]+" "," "+found[i][2]+" ")
                code_organised[d] = code_organised[d].replace(found[i][1]+".",found[i][2]+".")
                code_organised[d] = code_organised[d].replace(found[i][1]+" ",found[i][2]+" ")
                code_organised[d] = code_organised[d].replace(found[i][1]+":",found[i][2]+":")

    return code_organised

def unnessesary_data_remover(code_organised):
    code_organised_new = []
    important_words = ["if","for","while","in",".append",".pop",".insert",".remove","x in list","x in set","x in dict","dict.get","dict.update","sorted","min","max","sum","len","<class'dict'>","<class'set'>","<class'list'>"]
    for d in range(len(code_organised)):
        for dd in range(len(code_organised)):
            code_organised[d] = code_organised[d].replace("  ","").replace("<class ","<class")
        code_organised[d] = code_organised[d].split("@@@")
        list = []
        for ddd in range(len(code_organised[d])):
            code_organised[d][ddd] = code_organised[d][ddd].split(" ")
            for dddd in range(len(code_organised[d][ddd])):
                for i in range(len(important_words)):
                    if important_words[i] in code_organised[d][ddd][dddd]:
                        list.append(code_organised[d][ddd][dddd])
        if list != []:
            code_organised_new.append(list)
    return code_organised_new

def lable_transformer(word_at,words_to_check,add):
            for i in range(len(words_to_check)):
                if str(words_to_check[i])+"(" in word_at:
                    word_at = add+str(words_to_check[i])
                else:
                    if "<class'" in word_at:
                        if "set'" in word_at:
                            word_at = "x in set"
                        else:
                            if "dict'" in word_at:
                                word_at = "x in dict"
                            else:
                                if "list'" in word_at:
                                    word_at = "x in list"
            return word_at


def making_them_dictionary_tags(code_organised):
    for d in range(len(code_organised)):
        for dd in range(len(code_organised[d])):
            try:
                if code_organised[d][dd] == "in":
                    code_organised[d][dd] = "in "+code_organised[d][dd+1]
                    code_organised[d][dd+1] = ""
            except:
                pass
            code_organised[d][dd] = lable_transformer(code_organised[d][dd],[".append",".pop",".insert",".remove"],"list")
            code_organised[d][dd] = lable_transformer(code_organised[d][dd],["min","max","sum","len"],"")
            code_organised[d][dd] = lable_transformer(code_organised[d][dd],["in <class'dict'>", "in <class'set'>","in <class'dict'>"],"")

        while code_organised[d][-1] == '':
            code_organised[d] = code_organised[d][:-1]
 



    return code_organised

def lables(code_organised):
    varibles_name_type,found = finding_varible_type(code_organised)
    code_organised = code_into_varible_type_labled(code_organised,varibles_name_type,found)
    code_organised = unnessesary_data_remover(code_organised)
    code_organised = making_them_dictionary_tags(code_organised)
    return code_organised

def code_organiser(code,parts_pos):
    code_organised = put_code_into_sections(code,parts_pos)
    code_organised = lables(code_organised)
    return code_organised

def mutiplying_O(code_O_line,sybole):
    if sybole != "O(1)":
        n = 0
        while sybole in code_O_line:
            code_O_line.remove(sybole)
            n = n+1
    else:
        n = 1


    return n

def evaluate_notation(code_O):
    code___ = []
    for i in range(len(code_O)):
        code__ = []
        unique = list(set(code_O[i]))
        number = [0]*len(unique)
        for d in range(len(unique)):
            number[d] = mutiplying_O(code_O[i],unique[d])
            code__.append([unique[d],number[d]])
        code___.append(code__)

        

        
    return code___

def make_in_o_notation(code):
    big_O_notation_code = []
    big_o = {
    "if": "O(1)",
    "else": "O(1)",
    "for": "O(n)",
    "while": "O(n)",
    "list.append": "O(1)",
    "list.pop": "O(1)",
    "list.insert": "O(n)",
    "list.remove": "O(n)",
    "x in list": "O(n)",
    "x in set": "O(1)",
    "x in dict": "O(1)",
    "dict.get": "O(1)",
    "dict.update": "O(n)",
    "sorted": "O(n log n)",
    "min": "O(n)",
    "max": "O(n)",
    "sum": "O(n)",
    "len": "O(1)"
    }
    for d in range(len(code)):
        list = []
        for dd in range(len(code[d])):
            try:
                list.append(big_o[code[d][dd]])
            except:
                print("not a key word in program WORD ***",code[d][dd],"***")
        big_O_notation_code.append(list)
    return big_O_notation_code

def big_O_converter(code):
    code_O = make_in_o_notation(code)
    code_O = evaluate_notation(code_O)
    return code_O

def getting_ride_of_constants(algorthem_formula,character):
    d = 0
    while algorthem_formula[d] != "=":
        if character in algorthem_formula[d]:
            if "^" not in algorthem_formula[d]:
                algorthem_formula[d] = algorthem_formula[d]+"^1"
            d = d + 1
        else:
            algorthem_formula.pop(d)

    if algorthem_formula == ['=', '0']:
        print("this is to short")
        quit()
    return algorthem_formula

def finding_heightst_power(algorthem_formula,character):
    #should probably have character
    highest_power = 0
    list_ = []

    for d in range(len(algorthem_formula)):
        if character in algorthem_formula[d]:
            if "^" in algorthem_formula[d]:
                list_.append(int(str(algorthem_formula[d].split("^")[1])))
            else:
                list_.append(1)
    highest_power = max(list_)

    

    if highest_power < 2:
        print("we only diffrentate")
        quit()
    return highest_power

def diffrentater(algorthem_formula,character):
    for d in range(len(algorthem_formula)):
        if algorthem_formula[d] == "=":
            break
        power = int((algorthem_formula[d][algorthem_formula[d].find("^")+1:]))
        number = int((algorthem_formula[d][:algorthem_formula[d].find(character)]))
        algorthem_formula[d] = str((power*number))+character+"^"+str((power - 1))

        if character+"^0" in algorthem_formula[d]:
            algorthem_formula[d] = algorthem_formula[d].replace(character+"^0","")
    return algorthem_formula

def sort_list(algorthem_formula):

    algorthem_formula.sort(reverse = True,key=lambda algorthem_formula:algorthem_formula[-1])






    return algorthem_formula

def make_quadratic(algorthem_formula,character):

    algorthem_formula_quadratic = algorthem_formula.copy()



    highest_power = finding_heightst_power(algorthem_formula_quadratic,character)

    while highest_power != 2:
        algorthem_formula_quadratic = getting_ride_of_constants(algorthem_formula_quadratic,character)
        algorthem_formula_quadratic = diffrentater(algorthem_formula_quadratic,character)
        highest_power = highest_power-1


    if character == "z":
        algorthem_formula_quadratic = " ".join(algorthem_formula_quadratic)

        if character+"^2" not in algorthem_formula_quadratic:
            algorthem_formula_quadratic = "0"+character+"^2"+algorthem_formula_quadratic
        if character+"^1" not in algorthem_formula_quadratic:
            algorthem_formula_quadratic = algorthem_formula_quadratic[:algorthem_formula_quadratic.find("^2")+2]+" 0"+character+"^1"+algorthem_formula_quadratic[algorthem_formula_quadratic.find("^2")+2:]

        algorthem_formula_quadratic = algorthem_formula_quadratic.split(" ")

        if len(algorthem_formula_quadratic) != 5:
            algorthem_formula_quadratic.insert(2,"0")


    algorthem_formula_quadratic[:-3] = sort_list(algorthem_formula_quadratic[:-3])

    
    return algorthem_formula_quadratic

def quadratic_formular_solve(algorthem_formula,character):
    import math

    if algorthem_formula[-1] == "0" and algorthem_formula[-2] == "=":
        algorthem_formula = algorthem_formula[:-2]

    for d in range(len(algorthem_formula)):
        if "^" not in algorthem_formula[d]:
            algorthem_formula[d] = algorthem_formula[d]+"^0"


    algorthem_formula = sort_list(algorthem_formula)
    for d in range(len(algorthem_formula)):
        if "^0" in algorthem_formula[d]:
            algorthem_formula[d] = algorthem_formula[d][:-2]

    a = int((algorthem_formula[0][:algorthem_formula[0].find(character)]))
    b = int((algorthem_formula[1][:algorthem_formula[1].find(character)]))
    c = int((algorthem_formula[2]))

    if ((b ** 2)-(4*a*c)) < 0:
        print("not solvable discriminate says so")
        quit()

    return (((-b)+math.sqrt((b ** 2)-(4*a*c)))/(2*a))

def make_big_O():
    code = readfile("pythonProgramToOptimisesUsingBigO")
    code = code.split("\n")
    code = get_ride_of_empty(code)
    gap = []

    for d in range(len(code)):
        gap.append(indentation_level_line(code[d]))
    parts_pos = finding_parts(gap)
    code = code_organiser(code,parts_pos)

    code_O = big_O_converter(code)
    return code_O

def making_algorthem_formual_simple_algerbra(code_O):
    for d in range(len(code_O)):
        for dd in range(len(code_O[d])):
            code_O[d][dd][0] = str(code_O[d][dd][0])+"^"+str(code_O[d][dd][1])
            code_O[d][dd].pop(len(code_O[d][dd])-1)

    code_O_ = []
    for d in range(len(code_O)):
        for dd in range(len(code_O[d])):
            code_O_.append(code_O[d][dd][0])

    algorthem_formula = ""
    unique = list(set(code_O_))

    for d in range(len(unique)):
        algorthem_formula = algorthem_formula+str(code_O_.count(unique[d]))+"("+str(unique[d])+") + "

    algorthem_formula = algorthem_formula.replace("O(1)","x").replace("O(n)","y").replace("O(n log n)","z").replace("^1","").replace("(","").replace(")","")
    algorthem_formula = algorthem_formula[:-2]
    return algorthem_formula,algorthem_formula


def simplifying_algorthem_formula(algorthem_formula,character):
    #algorthem_formula
    #17x + 2y^2 + 1y^3 + -5y

    #should be 
    #algorthem formula 17x + 2y^2 + 1y^3 - 5y 
    algorthem_formula = algorthem_formula+" = 0"

    algorthem_formula = algorthem_formula.split(" ")



    algorthem_formula_quadratic = make_quadratic(algorthem_formula,character)


    y_equals = quadratic_formular_solve(algorthem_formula_quadratic,character)

    if character == "z":
        #['3z^2', '0z^1', '0', '=', '0']
        #0.0
        #['3y^2', '4y^1', '-5', '=', '0']
        #0.7862996478468913
        pass



    algorthem_formula = (" ".join(algorthem_formula)).replace(character,"*"+str(y_equals)).replace("^","**")
    algorthem_formula = algorthem_formula.split(" ")


    for d in range(0,len(algorthem_formula),2):
        if character == "z":
            if "x" not in algorthem_formula[d] and "y" not in algorthem_formula[d]:
                algorthem_formula[d] = algorthem_formula[d].replace("**","@").replace("*","@")
                algorthem_formula[d] = algorthem_formula[d].split("@")

                if len(algorthem_formula[d]) > 2:
                    algorthem_formula[d][1] = float(algorthem_formula[d][1])**int(algorthem_formula[d][2])
                    algorthem_formula[d].pop(2)

                if len(algorthem_formula[d]) > 1:
                    algorthem_formula[d][1] = float(algorthem_formula[d][1])*int(algorthem_formula[d][0])
                    algorthem_formula[d].pop(0)
                
                algorthem_formula[d] = str(algorthem_formula[d][0])
        else:
            if "x" not in algorthem_formula[d] and "z" not in algorthem_formula[d]:
                algorthem_formula[d] = algorthem_formula[d].replace("**","@").replace("*","@")
                algorthem_formula[d] = algorthem_formula[d].split("@")

                if len(algorthem_formula[d]) > 2:
                    algorthem_formula[d][1] = float(algorthem_formula[d][1])**int(algorthem_formula[d][2])
                    algorthem_formula[d].pop(2)

                if len(algorthem_formula[d]) > 1:
                    algorthem_formula[d][1] = float(algorthem_formula[d][1])*int(algorthem_formula[d][0])
                    algorthem_formula[d].pop(0)
                
                algorthem_formula[d] = str(algorthem_formula[d][0])

    algorthem_formula = (" ".join(algorthem_formula)).replace("- -","-").split(" ")

    return y_equals,algorthem_formula

def ratio_y_x(y_equals,algorthem_formula):
    if y_equals == 0:
        print("NA since value is zero")
        return 0
    algerbra = []
    number = []
    for d in range(len(algorthem_formula)):
        if "x" in algorthem_formula[d] or "z" in algorthem_formula[d]:
            algerbra.append(algorthem_formula[d])
        else:
            #if "-" not in algorthem_formula[d]:
            #    number.append("+")
            number.append(algorthem_formula[d])

    number = number[:-2]
    number = eval(("".join(number)))

    algorthem_formula = ("+".join(algerbra))[-1]+" = -"+str(number)+"/"+("+".join(algerbra))[:-1]

    algorthem_formula = algorthem_formula.split(" = ")
    algorthem_formula[1] = eval(algorthem_formula[1])

    x_equals = algorthem_formula[1]

    x_equals = float(f"{x_equals:.2g}")
    y_equals = float(f"{y_equals:.2g}")

    y_to_x = "1"+" : "+str(float(f"{(x_equals/y_equals):.2g}"))

    y_to_x_values = float(f"{(x_equals/y_equals):.2g}")

    return y_to_x_values

def final_effient_formula(algorthem_formula_copy,y_to_x_values,character,character1):
    final = algorthem_formula_copy
    final = final.replace(character,"*"+str(y_to_x_values)+character1).replace("^","**").split(" + ")

    algerbra = []
    number = []
    for d in range(len(final)):
        if character1 in final[d] or "z" in final[d]:
            algerbra.append(final[d])
        else:
            #if "-" not in algorthem_formula[d]:
            #    number.append("+")
            number.append(final[d])

    for d in range(len(algerbra)):
        algerbra[d] = algerbra[d].replace(character1,"")

    try:
        algerbra = str(eval(("+".join(algerbra))))+character1
    except:
        pass

    try:
        number = eval(("+".join(number)))
    except:
        pass

    if number == []:
        number = 0

    algorthem_formula = algerbra+"+"+str(number)
    algorthem_formula = algorthem_formula.replace("x","(O(1))").replace("y","(O(n))").replace("z","(O(n log n))").replace("+0","").replace("-0","")
    return algorthem_formula

def making_sure_that_negatives_say_with_number(algorthem_formula):
    algorthem_formula = algorthem_formula.split(" ")

    algorthem_formula = ("@".join(algorthem_formula)).replace("-@","+@-").replace("@"," ")

    return algorthem_formula


def getting_algorthem_formula():
    #algerbraic 
    #example 17x + 2y^2 + 1y^3 - 5y

    code_O = make_big_O()

    algorthem_formula,algorthem_formula_copy = making_algorthem_formual_simple_algerbra(code_O)

    algorthem_formula_start = algorthem_formula

    algorthem_formula = making_sure_that_negatives_say_with_number(algorthem_formula)

    return algorthem_formula,algorthem_formula_start

def big_O_notation_converter():
    algorthem_formula,algorthem_formula_start = getting_algorthem_formula()

    
    #5y + 2y^2 + 17x + 1y^3 
    #17x + 2y^2 + 1y^3 + 5y
    #put x in font of y since my program requires


    algorthem_formula = algorthem_formula.split(" ")

    print(algorthem_formula)

    while "" in algorthem_formula:
        algorthem_formula.remove("")

    algorthem_formula = " ".join(algorthem_formula)



    if "z" in algorthem_formula:
        character = "z"
        character1 = "y"
        z_equals,algorthem_formula = simplifying_algorthem_formula(algorthem_formula,character)

        algorthem_formula = algorthem_formula[:-2]
        algorthem_formula = " ".join(algorthem_formula)

        algorthem_formula = algorthem_formula.replace("**","^")
    else:
        z_equals = 0
    
    character = "y"
    character1 = "x"
    y_equals,algorthem_formula = simplifying_algorthem_formula(algorthem_formula,character)

    z_to_x_values = ratio_y_x(z_equals,algorthem_formula)
    y_to_x_values = ratio_y_x(y_equals,algorthem_formula)

    algorthem_formula_start = algorthem_formula_start.replace("z",str(z_to_x_values)+"x").replace("y",str(y_to_x_values)+"x").replace("x","x^1 ").replace("^1 ^","^")
    algorthem_formula_start = algorthem_formula_start.replace("- ","+ -")
    algorthem_formula_start = algorthem_formula_start.split(" ")
    while "" in algorthem_formula_start:
        algorthem_formula_start.remove("")

    while "+" in algorthem_formula_start:
        algorthem_formula_start.remove("+")


    for d in range(len(algorthem_formula_start)):
        algorthem_formula_start[d] = algorthem_formula_start[d][:algorthem_formula_start[d].find("^")]

    algorthem_formula_start = " + ".join(algorthem_formula_start)

    import math

    algorthem_formula_start = algorthem_formula_start.replace("x","")
    algorthem_formula_start = math.ceil(abs(eval(algorthem_formula_start)))
    algorthem_formula_start = str(algorthem_formula_start)+"O(1)"
    return algorthem_formula_start

def check_program_is_still_correct_with_changes(important_varibles,output_list):
    everthing_is_in = []
    work = False
    for d in range(len(important_varibles)):
        if output_list[d][1] == eval("other."+important_varibles[d]): 
            work = True
            everthing_is_in = "if"
        else:
            work = False
            break
    return work,everthing_is_in

def getting_ride_of_undefined_varibles(varibles):
    other_ = readfile("other.py")
    other_ = other_.split("\n")
    for d in range(len(other_)):
        copy = other_[d]
        pass_ = True
        if "if " in copy:
            copy = copy[copy.find("if ")+3:]
            pass_ = False
        else:
            if "while " in copy:
                copy = copy[copy.find("while ")+3:]
                pass_ = False

        if pass_ == False:
            keep = False
            copy = copy[:copy.find(" ")]
            for dd in range(len(varibles)):
                if copy == varibles[dd]:
                    keep = True
                    break

            if keep == False:
                other_[d] = ""
                if other_[d+1][:1] == " ":
                    other_[d+1] = ""

    w = 0
    while w < len(other_):
        if other_[w] == "":
            other_.remove("")
        else:
            w = w + 1


    return other_

#getting_ride_of_undefined_varibles(['list'])
def OptimisedProgramBiulder(big_O_notation,output_list,important_varibles):
    if_amounts = int(big_O_notation.replace("O(1)",""))

    code = ""
    for d in range(if_amounts):
        code = code+"if\n"

    #try replace whiles with ifs
    other_ = readfile("other.py")
    other_ = other_.replace("while","if")

    writefile("other.py",other_)

    print("hello")

    work,everthing_is_in = check_program_is_still_correct_with_changes(important_varibles,output_list)

    if work == True and everthing_is_in == "if":
        other_ = readfile("other.py").split("\n")
        other_in_terms_of_important_varible = []
        for d in range(len(other_)):
            if "list" in other_[d]:
                other_in_terms_of_important_varible.append(other_[d])

        other_in_terms_of_important_varible = "\n".join(other_in_terms_of_important_varible)

        writefile("other.py",other_in_terms_of_important_varible)

        v = find_varibled("other.py")

        code = "\n".join(getting_ride_of_undefined_varibles(v))

        writefile("other.py",code)
        

    #step 2try and get ride of redundent loops 

def loop():
    #big O compexity
    #program optimised but not for varibles for person running to quantify improvment
    big_O_notation = big_O_notation_converter()

    #define varibles you want back like in this program algorthem_formula_start

    important_varibles = ["list"]
    output_list = []

    for d in range(len(important_varibles)):
        output_list.append([important_varibles[d],eval("other."+important_varibles[d])])


    OptimisedProgramBiulder(big_O_notation,output_list,important_varibles)
    print("finished")

#checking_your_not_breaking_other_one()
loop()
