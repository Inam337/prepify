# -*- coding: utf-8 -*-
"""Maths 9, Unit 13: Probability.
Excluded: 13.6 Ex11; 13.7 Ex12,13; Ex13.2 Q5-8; Review Q1(v), Q2(ii), Q3-7.
Skipped (book problems): Ex13.1 Q2(ii)/Q5(ii),(v) ('between' ambiguous), Ex13.2 Q3 (frequencies add to 97, not 100)."""
import sys; sys.path.insert(0,'tools')
from maths_common import write
M=[
("Each element of the sample space is called a:","sample point",["event","experiment","outcome set"],"Review Exercise 13, Q1(i).","Review Exercise 13, Q1(i)"),
("The set of all possible outcomes of an experiment is called the:","sample space",["event","favourable outcome","probability"],"It is denoted by S.","Section 13"),
("An outcome which represents how many times we expect a thing to happen is called a:","favourable outcome",["sample point","sample space","experiment"],"Review Exercise 13, Q1(ii).","Review Exercise 13, Q1(ii)"),
("The sample space when a coin is tossed is:","S = {H, T}",["S = {H}","S = {T}","S = {1, 2}"],"A coin has two outcomes, head and tail.","Section 13"),
("The probability of an impossible event is:","0",["1","0.5","2"],"An impossible event cannot occur in any trial.","Section 13"),
("The probability of a certain event is:","1",["0","0.5","100"],"A certain event is sure to occur.","Section 13"),
("A probability of 50 percent corresponds to a(n):","equally likely event",["impossible event","certain event","unlikely event"],"Equally likely events have the same chance of occurring.","Section 13"),
("The chance of occurrence of a particular event is called:","probability",["sample space","estimated probability","expected frequency"],"Review Exercise 13, Q1(vi).","Review Exercise 13, Q1(vi)"),
("An event which will probably occur and has a greater chance of occurring is called a:","likely event",["equally likely event","unlikely event","certain event"],"Review Exercise 13, Q1(vii).","Review Exercise 13, Q1(vii)"),
("A fair dice is rolled. The probability of a number divisible by 3 is:","1/3",["1/6","1/2","2/3"],"A = {3, 6}, so P(A) = 2/6 = 1/3.","Example 1"),
("When a pair of fair dice is rolled, the number of points in the sample space is:","36",["12","6","24"],"6 × 6 = 36.","Example 2"),
("The total number of possible outcomes when 4 dice are rolled is:","6^4",["6^2","6^3","6^6"],"Each die has 6 outcomes, so 6 × 6 × 6 × 6.","Review Exercise 13, Q1(viii)"),
("While rolling a pair of dice, the probability of a double 2 is:","1/36",["1/6","1/3","5/6"],"Only (2, 2) is favourable out of 36.","Review Exercise 13, Q1(ix)"),
("Two fair dice are rolled. The probability of even numbers on both dice is:","1/4",["1/2","1/3","1/9"],"9 favourable outcomes out of 36 gives 1/4.","Example 2(i)"),
("Two fair dice are rolled. The probability that the sum of both dice is 8 is:","5/36",["1/6","6/36","4/36"],"(2,6), (3,5), (4,4), (5,3), (6,2) are 5 outcomes.","Example 4(ii)"),
("If P(A) is the probability of an event A, then the probability of A not occurring is:","1 − P(A)",["P(A) − 1","1 + P(A)","P(A)/2"],"P(A) + P(A') = 1.","Section 13.2"),
("A dice is rolled. The probability of not getting the number 6 is:","5/6",["1/6","1/3","4/6"],"P(not 6) = 1 − 1/6 = 5/6.","Example 3"),
("Two dice are rolled. The probability of not getting a double six is:","35/36",["1/36","5/6","30/36"],"1 − 1/36 = 35/36.","Example 4(i)"),
("If Ayesha passes an examination with probability 0.85, the probability that she does not pass is:","0.15",["0.85","0.25","1.85"],"1 − 0.85 = 0.15.","Exercise 13.1, Q6"),
("A bag has 5 blue balls and 8 green balls. The probability of not selecting a green ball is:","5/13",["8/13","5/8","1/13"],"1 − 8/13 = 5/13.","Example 6(iii)"),
("A card is drawn from 52 playing cards. The probability of a heart is:","1/4",["1/13","1/2","1/52"],"13 hearts out of 52.","Example 7(i)"),
("A card is drawn from 52 playing cards. The probability of neither a spade nor a heart is:","1/2",["1/4","1/13","3/4"],"26 cards are spades or hearts, so 1 − 26/52 = 1/2.","Example 7(ii)"),
("A card is chosen from 52 playing cards. The probability of getting no jack and no king is:","11/13",["2/13","2/52","11/52"],"44 cards out of 52 give 11/13.","Review Exercise 13, Q1(x)"),
("A card is drawn from 52 playing cards. The probability of a queen is:","1/13",["1/4","1/52","4/13"],"There are 4 queens, 4/52 = 1/13.","Exercise 13.1, Q8"),
("A letter is chosen at random from the word MATHEMATICS. The probability of a vowel is:","4/11",["7/11","5/11","3/11"],"The word has 11 letters; the vowels are A, E, A, I.","Exercise 13.1, Q3"),
("Which tells us how often a specific event occurs relative to the total number of trials?","relative frequency",["expected frequency","sum of expected frequencies","class boundaries"],"Review Exercise 13, Q1(iii).","Review Exercise 13, Q1(iii)"),
("The estimated probability of an event occurring is also known as:","relative frequency",["expected frequency","class boundaries","sample space"],"Review Exercise 13, Q1(iv).","Review Exercise 13, Q1(iv)"),
("The sum of all relative frequencies is always equal or approximately equal to:","1",["0","100","the number of trials"],"Relative frequencies add up to 1.","Section 13.5"),
("In data with total frequency 43, a value with frequency 5 has relative frequency about:","0.12",["0.05","0.43","0.21"],"5/43 ≈ 0.12.","Example 8"),
("From a box of cards numbered 1 to 30, the probability of drawing a number at least 20 is:","11/30",["10/30","1/3","20/30"],"The numbers 20 to 30 give 11 cards.","Exercise 13.1, Q5"),
]
assert len(M)==30,len(M)
short=[
("Define sample space and write the sample space for rolling a dice.","The set of all possible outcomes of an experiment is the sample space S. For a dice S = {1, 2, 3, 4, 5, 6}.","Section 13"),
("Define an event and a certain event.","A set of results of an experiment is an event, e.g. A = {2, 4, 6} on a dice. A certain event is sure to occur and has probability 1.","Section 13"),
("What is the range of probability of an event? Give the probability of an impossible event.","0 ≤ P(A) ≤ 1; the probability of an impossible event is 0.","Section 13.1"),
("A fair dice is rolled. Find the probability of a number divisible by 3.","S = {1, 2, 3, 4, 5, 6}, A = {3, 6}, P(A) = 2/6 = 1/3.","Example 1"),
("Two fair dice are rolled. Find the probability of an even number on both dice.","n(S) = 36, A = {(2,2), (2,4), (2,6), (4,2), (4,4), (4,6), (6,2), (6,4), (6,6)}, n(A) = 9, P(A) = 9/36 = 1/4.","Example 2(i)"),
("Two fair dice are rolled. Find the probability of multiples of 3 on both dice.","B = {(3,3), (3,6), (6,3), (6,6)}, P(B) = 4/36 = 1/9.","Example 2(ii)"),
("Two fair dice are rolled. Find the probability of an even number on the first dice and 3 on the second.","C = {(2,3), (4,3), (6,3)}, P(C) = 3/36 = 1/12.","Example 2(iii)"),
("Two fair dice are rolled. Find the probability of at least 3 on the first dice and 4 on the second.","D = {(3,4), (4,4), (5,4), (6,4)}, P(D) = 4/36 = 1/9.","Example 2(iv)"),
("State the complement rule and use it to find the probability of not getting a head when a coin is tossed.","P(A') = 1 − P(A). P(head) = 1/2, so P(not head) = 1 − 1/2 = 1/2.","Section 13.2"),
("A dice is rolled. Find the probability of not getting the number 6.","P(6) = 1/6, so P(not 6) = 1 − 1/6 = 5/6.","Example 3"),
("Two dice are rolled. Find the probability that the sum is not 8.","Sum 8: (2,6), (3,5), (4,4), (5,3), (6,2), so P = 5/36 and P(not 8) = 31/36.","Example 4(ii)"),
("A missile A hits a target with probability 1/4, B with 3/7 and C with 5/9. Find the probability that each does not hit.","P(A') = 1 − 1/4 = 3/4, P(B') = 1 − 3/7 = 4/7, P(C') = 1 − 5/9 = 4/9.","Example 5"),
("A bag contains 5 blue and 8 green balls. Find the probability of a blue ball, a green ball and not a green ball.","n(S) = 13. P(blue) = 5/13, P(green) = 8/13, P(not green) = 5/13.","Example 6"),
("A card is drawn from 52 playing cards. Find the probability of a heart and of neither a spade nor a heart.","P(heart) = 13/52 = 1/4. Spades or hearts: 26 cards, so P(neither) = 1 − 26/52 = 1/2.","Example 7"),
("A dice has faces L, M, N, O, P, U. Find the probability that it lands on a consonant.","Consonants: L, M, N, P (4 of 6), so P = 4/6 = 2/3.","Exercise 13.1, Q1"),
("A dice is rolled. Find the probability of getting 3 or 4, and of not getting 3 or 4.","P(3 or 4) = 2/6 = 1/3. P(not 3 or 4) = 1 − 1/3 = 2/3.","Exercise 13.1, Q4"),
("A card is selected from 52 playing cards. Find the probability of a queen, and of neither a queen nor a jack.","P(queen) = 4/52 = 1/13. Neither queen nor jack: 44 cards, so 44/52 = 11/13.","Exercise 13.1, Q8"),
("A card is chosen from 52 playing cards. Find the probability of a jack and of no diamond.","P(jack) = 4/52 = 1/13. No diamond: 39 cards, so 39/52 = 3/4.","Exercise 13.1, Q9"),
("Define relative frequency and write its formula. Find the relative frequency of the value with f = 6 when the total is 43.","Relative frequency tells how often an event occurs relative to the total number of trials: frequency of the event / total frequency (N). 6/43 ≈ 0.14.","Section 13.4, Review Exercise 13, Q2(i)"),
("Of 80 students 23 like red. Find the relative frequency of red and write it as a percentage.","23/80 ≈ 0.29, that is 29 percent of the students prefer red.","Example 9"),
]
assert len(short)==20
long_=[
("Two fair dice are rolled by Shazia. Write n(S) and find the probability that (i) the sum of dots is at least 4 (ii) the difference between the two dots is 4.","n(S) = 36. (i) Sums 2 and 3 are the only ones below 4: (1,1), (1,2), (2,1), so P(at least 4) = 1 − 3/36 = 33/36 = 11/12. (ii) (1,5), (5,1), (2,6), (6,2): 4 outcomes, P = 4/36 = 1/9.","Exercise 13.1, Q2"),
("Two fair dice are rolled. Find the probability of a number at least 5 on the first dice and at least 4 on the second. Also, Aslam rolls a dice: find the probability of getting 3 or 4 and of not getting 3 or 4.","First dice 5 or 6 (2 ways), second dice 4, 5 or 6 (3 ways): 6 outcomes, P = 6/36 = 1/6. Dice: P(3 or 4) = 2/6 = 1/3, P(not 3 or 4) = 1 − 1/3 = 2/3.","Exercise 13.1, Q2(iv), Q4"),
("One letter is selected at random from the word MATHEMATICS. Find the probability of getting (i) a vowel (ii) a consonant (iii) an E.","The word has 11 letters: M, A, T, H, E, M, A, T, I, C, S. (i) vowels A, E, A, I: 4/11. (ii) consonants: 7/11 (check 4/11 + 7/11 = 1). (iii) E occurs once: 1/11.","Exercise 13.1, Q3"),
("One letter is selected at random from the word MATHEMATICS. Find the probability of getting (i) an A (ii) not M (iii) not T.","(i) A occurs twice: 2/11. (ii) M occurs twice, P(M) = 2/11, so P(not M) = 1 − 2/11 = 9/11. (iii) T occurs twice, so P(not T) = 9/11.","Exercise 13.1, Q3"),
("Taabish tosses a fair coin and rolls a fair dice once. Write n(S) and find the probability of (i) a tail on the coin and at least 4 on the dice (ii) a head and the number 2 or 3 (iii) not a tail and the number 5.","n(S) = 2 × 6 = 12. (i) T with 4, 5 or 6: 3 outcomes, P = 3/12 = 1/4. (ii) H with 2 or 3: 2 outcomes, P = 2/12 = 1/6. (iii) Not tail means head: (H, 5): 1 outcome, P = 1/12.","Exercise 13.1, Q7"),
("Abdul Hadi labels cards 1 to 30 and picks one at random. Find the probability that the card shows (i) the number 25 (ii) a number at least 20 (iii) a number not 27 and not 29.","n(S) = 30. (i) P = 1/30. (ii) 20, 21, …, 30 gives 11 cards, P = 11/30. (iii) Two cards (27 and 29) are excluded: 28/30 = 14/15.","Exercise 13.1, Q5"),
("The number of deaths from horse-kicks in an army were recorded: 0 deaths (60), 1 (50), 2 (87), 3 (40), 4 (32), 5 (15), 6 (10). Find the relative frequency for each. Also, of 108 students 40 like Biryani, 7 Fresh Juice, 21 Chicken, 15 Bar B.Q, 25 Sweets: find the percentage who like Biryani and Chicken and name the least and most liked food.","Total = 294. Relative frequencies: 60/294 ≈ 0.20, 50/294 ≈ 0.17, 87/294 ≈ 0.30, 40/294 ≈ 0.14, 32/294 ≈ 0.11, 15/294 ≈ 0.05, 10/294 ≈ 0.03 (sum ≈ 1). Food: Biryani 40/108 ≈ 37.04 percent; Chicken 21/108 ≈ 19.44 percent; least liked Fresh Juice (7); most liked Biryani (40).","Exercise 13.2, Q1 and Q4"),
("In 750 samples the numbers of defectives per sample 0 to 8 occurred 120, 140, 94, 85, 105, 50, 40, 66, 50 times. Find the relative frequency of each. Also, a card is chosen from 52 playing cards: find the probability of a jack and of no diamond.","Total = 750. Relative frequencies: 0.16, 0.19, 0.13, 0.11, 0.14, 0.07, 0.05, 0.09, 0.07 (sum ≈ 1). Cards: P(jack) = 4/52 = 1/13; P(no diamond) = 39/52 = 3/4.","Exercise 13.2, Q2 and Exercise 13.1, Q9"),
]
assert len(long_)==8
write(13,"Probability",M,short,long_,mcq_count=len(M))
