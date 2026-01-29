def total_marks(mark_math, mark_science, marks_english, mark_hindi, mark_marathi):
    sum = mark_math + mark_science + marks_english + mark_hindi + mark_marathi
    return sum

def persentage(total):
    return total/5

def gread(persentage):

    if (persentage >= 91):
        return "A Gread"
    elif (persentage >= 81):
        return "B Gread"
    elif (persentage >= 71):
        return "C Gread"
    elif (persentage >= 61):
        return "D Gread"
    elif (persentage >= 35):
        return "PASS..."
    else:
        return "Fail..."

    

