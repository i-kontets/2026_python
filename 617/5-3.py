def circle_area(r):
    return r*r*3.14

r=2.5
a=circle_area(r)
# print('半径{r}の円の面積は{a}です。')
print('半径{r:.2f}の円の面積は{a:.2f}です。'.format(r=r,a=a))