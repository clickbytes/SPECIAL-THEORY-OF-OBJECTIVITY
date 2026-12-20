"""Amendment 01: a switch exchanging heads of different degree."""
import active

active.LONG=active.SHORT[:1]+((1,3),)+active.SHORT[2:5]+((5,2),)+active.SHORT[6:]
if __name__=='__main__':
    active.main()
