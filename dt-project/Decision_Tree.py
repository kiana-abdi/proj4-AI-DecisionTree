import math
import copy

def B(q):

    if (q == 0) or (q == 1):
        return 0
    else:
        b = -((q*(math.log2(q))) + ((1-q)*(math.log2(1-q))))
        return b

def Importance(attr, examples):
    
    gains = []

    for a in attr:

        t = sum(
            v for branch in examples[a].values()
            for v in branch.values()
        )

        f = sum(1 for branch in examples[a].values() for v in branch.values() if not v)

        t_k = 0
        f_k = 0
        remainder = 0
        for i in examples[a]:
            for j in examples[a][i]:
                if examples[a][i][j] == True:
                    t_k += 1
                elif examples[a][i][j] == False:
                    f_k += 1

            w = (t_k + f_k) / (t + f)

            if t_k + f_k == 0:
                continue

            q_k = (t_k) / (t_k + f_k)
            b_k = B(q_k)
            r = w*b_k
            remainder += r

            t_k = 0
            f_k = 0

        if t + f == 0:
            continue

        q = (t) / (t + f)
        b = B(q)
        g = b - remainder
        gains.append(g)

    num = 0
    max_gain = gains[0]
    for i in range(1, len(gains)):
        if gains[i] > max_gain:
            max_gain = gains[i]
            num = i

    best_attr = attr[num]
    return best_attr



#"Patrons": {
#    "Full": {0: True, 2: True, 4: False},
#    "Some": {1: True, 5: False},
#    "None": {3: False}
#}



def Decision_Tree(examples, attributes, parent_examples):

    t = 0
    f = 0
    t_p = 0
    f_p = 0
    all_examples = 0
    all_parent_examples = 0


    if len(attributes) != 0:
        t += sum(
            v for branch in examples[attributes[0]].values()
            for v in branch.values()
        )

        f += sum(
            not v for branch in examples[attributes[0]].values()
            for v in branch.values()
        )

        t_p += sum(
            v for branch in parent_examples[attributes[0]].values()
            for v in branch.values()
        )

        f_p += sum(
            not v for branch in parent_examples[attributes[0]].values()
            for v in branch.values()
        )

        all_examples = t + f
        all_parent_examples = t_p + f_p

    if all_examples == 0:
        if t_p >= f_p:
            return True
        else:
            return False

    elif t == all_examples:
        return True
    
    elif f == all_examples:
        return False
    
    elif len(attributes) == 0:
        if t_p >= f_p:
            return True
        else:
            return False
        
    else:

        best_attr = Importance(attributes, examples)
        A = examples[best_attr]
        tree = {best_attr: {}}


        for i in A:
            exs = {}
            for a in attributes:
                if a != best_attr:
                    filtered = {}
                    for index, value in examples[a].items():
                        inner = {}
                        for x, y in value.items():
                            if x in examples[best_attr][i]:
                                inner[x] = y
                        if inner:
                            filtered[index] = inner
                    if filtered:
                        exs[a] = filtered

                    
            new_attributes = []
            for attr in attributes:
                if attr != best_attr:
                    new_attributes.append(attr)

            subtree = Decision_Tree(exs, new_attributes, examples)
            tree[best_attr][i] = subtree

        return tree


#Test:

examples = {
    "Patrons": {
        "Full":  {0: True, 3: False, 6: True, 8: False, 11: True, 13: False, 16: True, 18: False},
        "Some":  {1: True, 4: True, 7: True, 10: False, 12: True, 15: True, 17: False},
        "None":  {2: True, 5: True, 9: True, 14: True, 19: True}
    },
    "Hungry": {
        "Yes": {0: True, 1: True, 5: True, 6: True, 10: False, 11: True, 14: True, 15: True, 18: False},
        "No":  {2: True, 3: False, 4: True, 7: True, 8: False, 9: True, 12: True, 13: False, 16: True, 17: False, 19: True}
    },
    "Price": {
        "High":   {2: True, 3: False, 6: True, 7: True, 10: False, 14: True, 16: True},
        "Medium": {0: True, 4: True, 9: True, 11: True, 13: False, 17: False},
        "Low":    {1: True, 5: True, 8: False, 12: True, 15: True, 18: False, 19: True}
    },
    "Raining": {
        "Yes": {2: True, 4: True, 6: True, 8: False, 12: True, 14: True, 16: True},
        "No":  {0: True, 1: True, 3: False, 5: True, 7: True, 9: True, 10: False, 11: True, 13: False, 15: True, 17: False, 18: False, 19: True}
    },
    "Reservation": {
        "Yes": {4: True, 11: True, 14: True},
        "No":  {0: True,1: True,2: True,3: False,5: True,6: True,7: True,8: False,9: True,10: False,12: True,13: False,15: True,16: True,17: False,18: False,19: True}
    },
    "Type": {
        "French":  {3: False, 9: True, 12: True, 15: True, 18: False},
        "Italian": {2: True, 6: True, 10: False, 13: False, 17: False},
        "Thai":    {0: True, 4: True, 8: False, 14: True},
        "Burger":  {1: True, 5: True, 7: True, 11: True, 16: True, 19: True}
    },
    "WaitEstimate": {
        "0-10":  {2: True, 7: True, 15: True, 19: True},
        "10-30": {0: True, 6: True, 12: True, 16: True},
        "30-60": {1: True, 5: True, 8: False, 13: False},
        ">60":   {3: False, 4: True, 9: True, 10: False, 11: True, 14: True, 17: False, 18: False}
    }
}

attributes = ["Patrons", "Hungry", "Price", "Raining", "Reservation", "Type", "WaitEstimate"]

tree = Decision_Tree(examples, attributes, examples)
print(tree)
