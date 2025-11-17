# -*- coding: utf-8 -*-
import os, sys, time

fruits = ["Apple","banana","Orange","apple","Banana","kiwi","ORANGE","apple","kiwi","grape","Mango","STRAWBERRY","blueberry","Pineapple","pear","Apple","PEACH","plum","raspberry","Blackberry","apple","banana","GRAPE","kiwi","orange","Watermelon","CANTALOUPE","lime","Lemon","pear","PEAR","pomegranate","Fig","fig","apricot","Papaya","guava"]

class FruitProcessor:
    def __init__(self):
        self.fruits = None
        self.counts = {}

    def ProcessFruits(self, fruits):
        self.fruits = fruits
        for i in range(0, len(fruits)):
            fruit = fruits[i]
            try:
                fruit_lower = fruit.lower().strip()
                if fruit_lower in self.counts.keys():
                    self.counts[fruit_lower] = self.counts[fruit_lower]+1
                else:
                    self.counts.update({fruit_lower: 1})
            except:
                print("error with fruit: "+fruit)
                continue

    def PrintResults(self):
        print("FRUIT COUNTS:")
        print("-------------")
        for k in sorted(self.counts):
            print(k + " - " + str(self.counts[k]))
        print("-------------")
        max_fruit = max(self.counts, key=self.counts.get)
        print(f"MOST COMMON: {max_fruit} ({self.counts[max_fruit]})")

def main():
    start = time.time()
    fp = FruitProcessor()
    fp.ProcessFruits(fruits)
    fp.PrintResults()
    end = time.time()
    print(f"\nExecution time: {end-start:.5f} seconds")

if __name__ == '__main__':
    main()
