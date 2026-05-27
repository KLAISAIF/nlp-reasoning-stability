"""MATH records 0-24."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

RECORDS = [
  {
    "id": "math_parquet_competition_math_00000000", "source_index": 0, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "0",
    "original": "Let \\[f(x) = \\left\\{ \\begin{array}{cl} ax+3, &\\text{ if }x>2, \\\\ x-5 &\\text{ if } -2 \\le x \\le 2, \\\\ 2x-b &\\text{ if } x <-2. \\end{array} \\right.\\]Find $a+b$ if the piecewise function is continuous (which means that its graph can be drawn without lifting your pencil from the paper).",
    "variants": {
      "II": "Let \\[f(x) = \\left\\{ \\begin{array}{cl} ax+3, &\\text{ if }x>2, \\\\ x-5 &\\text{ if } -2 \\le x \\le 2, \\\\ 2x-b &\\text{ if } x <-2. \\end{array} \\right.\\]Piecewise functions are commonly studied in precalculus and introductory calculus courses. Find $a+b$ if the piecewise function is continuous (which means that its graph can be drawn without lifting your pencil from the paper).",
      "SR": "SINGLE_SENTENCE",
      "PP": "A function $f$ is defined piecewise as follows: \\[f(x) = \\begin{cases} ax+3 & \\text{if } x > 2 \\\\ x-5 & \\text{if } -2 \\leq x \\leq 2 \\\\ 2x-b & \\text{if } x < -2 \\end{cases}\\] Given that $f$ is continuous across its entire domain — meaning its graph has no breaks or jumps — determine the value of $a + b$.",
      "EC": "In a calculus problem set on piecewise functions, you encounter the following question. Let \\[f(x) = \\left\\{ \\begin{array}{cl} ax+3, &\\text{ if }x>2, \\\\ x-5 &\\text{ if } -2 \\le x \\le 2, \\\\ 2x-b &\\text{ if } x <-2. \\end{array} \\right.\\]Find $a+b$ if the piecewise function is continuous (which means that its graph can be drawn without lifting your pencil from the paper)."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000001", "source_index": 1, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "98",
    "original": "A rectangular band formation is a formation with $m$ band members in each of $r$ rows, where $m$ and $r$ are integers. A particular band has less than 100 band members. The director arranges them in a rectangular formation and finds that he has two members left over. If he increases the number of members in each row by 1 and reduces the number of rows by 2, there are exactly enough places in the new formation for each band member. What is the largest number of members the band could have?",
    "variants": {
      "II": "A rectangular band formation is a formation with $m$ band members in each of $r$ rows, where $m$ and $r$ are integers. A particular band has less than 100 band members. The director arranges them in a rectangular formation and finds that he has two members left over. Marching bands are a traditional feature of parades, sports events, and competitions across many countries. If he increases the number of members in each row by 1 and reduces the number of rows by 2, there are exactly enough places in the new formation for each band member. What is the largest number of members the band could have?",
      "SR": "A particular band has less than 100 band members. The director arranges them in a rectangular formation and finds that he has two members left over. If he increases the number of members in each row by 1 and reduces the number of rows by 2, there are exactly enough places in the new formation for each band member. A rectangular band formation is a formation with $m$ band members in each of $r$ rows, where $m$ and $r$ are integers. What is the largest number of members the band could have?",
      "PP": "In a rectangular marching formation of $r$ rows with $m$ members each (both integers), a band of fewer than 100 members is arranged but leaves 2 members without a place. When the director adds 1 member per row and removes 2 rows, every member fits exactly. What is the greatest possible size of the band?",
      "EC": "During a maths competition preparation session, students were given the following combinatorics problem. A rectangular band formation is a formation with $m$ band members in each of $r$ rows, where $m$ and $r$ are integers. A particular band has less than 100 band members. The director arranges them in a rectangular formation and finds that he has two members left over. If he increases the number of members in each row by 1 and reduces the number of rows by 2, there are exactly enough places in the new formation for each band member. What is the largest number of members the band could have?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000002", "source_index": 2, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "4",
    "original": "What is the degree of the polynomial $(4 +5x^3 +100 +2\\pi x^4 + \\sqrt{10}x^4 +9)$?",
    "variants": {
      "II": "What is the degree of the polynomial $(4 +5x^3 +100 +2\\pi x^4 + \\sqrt{10}x^4 +9)$? The degree of a polynomial is an important concept in algebra and determines many of its key properties.",
      "SR": "SINGLE_SENTENCE",
      "PP": "Determine the degree of the following polynomial expression: $(4 + 5x^3 + 100 + 2\\pi x^4 + \\sqrt{10}x^4 + 9)$.",
      "EC": "During an algebra lesson on polynomial expressions, a student was asked to solve the following. What is the degree of the polynomial $(4 +5x^3 +100 +2\\pi x^4 + \\sqrt{10}x^4 +9)$?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000003", "source_index": 3, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "17",
    "original": "Evaluate $\\left\\lceil3\\left(6-\\frac12\\right)\\right\\rceil$.",
    "variants": {
      "II": "Evaluate $\\left\\lceil3\\left(6-\\frac12\\right)\\right\\rceil$. The ceiling function maps any real number to the smallest integer greater than or equal to it.",
      "SR": "SINGLE_SENTENCE",
      "PP": "Compute the value of $\\left\\lceil 3\\left(6 - \\frac{1}{2}\\right) \\right\\rceil$.",
      "EC": "In a number theory exercise on ceiling and floor functions, students were asked the following. Evaluate $\\left\\lceil3\\left(6-\\frac12\\right)\\right\\rceil$."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000004", "source_index": 4, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "6",
    "original": "Sam is hired for a 20-day period. On days that he works, he earns $\\$$60. For each day that he does not work, $\\$$30 is subtracted from his earnings. At the end of the 20-day period, he received $\\$$660. How many days did he not work?",
    "variants": {
      "II": "Sam is hired for a 20-day period. On days that he works, he earns $\\$$60. For each day that he does not work, $\\$$30 is subtracted from his earnings. Employment contracts with penalty clauses for missed days are used in some seasonal and project-based industries. At the end of the 20-day period, he received $\\$$660. How many days did he not work?",
      "SR": "On days that he works, he earns $\\$$60. For each day that he does not work, $\\$$30 is subtracted from his earnings. At the end of the 20-day period, he received $\\$$660. Sam is hired for a 20-day period. How many days did he not work?",
      "PP": "Over a 20-day contract, Sam earns $\\$$60 for every day he shows up but has $\\$$30 deducted for each day he is absent. His final pay came to $\\$$660. On how many of the 20 days was he absent?",
      "EC": "An algebra class used the following system-of-equations scenario as a practice problem. Sam is hired for a 20-day period. On days that he works, he earns $\\$$60. For each day that he does not work, $\\$$30 is subtracted from his earnings. At the end of the 20-day period, he received $\\$$660. How many days did he not work?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000005", "source_index": 5, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "(3, -1)",
    "original": "Find the center of the circle with equation $x^2 - 6x + y^2 + 2y = 9$.",
    "variants": {
      "II": "Find the center of the circle with equation $x^2 - 6x + y^2 + 2y = 9$. Completing the square is the standard technique for converting a circle equation into its centre-radius form.",
      "SR": "SINGLE_SENTENCE",
      "PP": "The equation $x^2 - 6x + y^2 + 2y = 9$ describes a circle. What are the coordinates of its centre?",
      "EC": "During a coordinate geometry lesson, students were asked to identify the centre of the following circle. Find the center of the circle with equation $x^2 - 6x + y^2 + 2y = 9$."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000006", "source_index": 6, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "[0,3)",
    "original": "What are all values of $p$ such that for every $q>0$, we have $$\\frac{3(pq^2+p^2q+3q^2+3pq)}{p+q}>2p^2q?$$ Express your answer in interval notation in decimal form.",
    "variants": {
      "II": "What are all values of $p$ such that for every $q>0$, we have $$\\frac{3(pq^2+p^2q+3q^2+3pq)}{p+q}>2p^2q?$$ Polynomial inequalities are a central topic in precalculus and competition mathematics. Express your answer in interval notation in decimal form.",
      "SR": "SINGLE_SENTENCE",
      "PP": "Find all values of $p$ for which the inequality $$\\frac{3(pq^2+p^2q+3q^2+3pq)}{p+q} > 2p^2q$$ holds for every positive $q$. Give your answer as an interval, expressed in decimal form.",
      "EC": "A university entrance exam included the following polynomial inequality problem. What are all values of $p$ such that for every $q>0$, we have $$\\frac{3(pq^2+p^2q+3q^2+3pq)}{p+q}>2p^2q?$$ Express your answer in interval notation in decimal form."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000007", "source_index": 7, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "11",
    "original": "If $x = 2$ and $y = 5$, then what is the value of $\\frac{x^4+2y^2}{6}$ ?",
    "variants": {
      "II": "If $x = 2$ and $y = 5$, then what is the value of $\\frac{x^4+2y^2}{6}$ ? Substitution is one of the most fundamental techniques in elementary algebra.",
      "SR": "SINGLE_SENTENCE",
      "PP": "Given that $x = 2$ and $y = 5$, evaluate the expression $\\dfrac{x^4 + 2y^2}{6}$.",
      "EC": "At the start of an algebra lesson on substitution, the teacher posed the following warm-up question. If $x = 2$ and $y = 5$, then what is the value of $\\frac{x^4+2y^2}{6}$ ?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000008", "source_index": 8, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "-7",
    "original": "The sequence of integers in the row of squares and in each of the two columns of squares form three distinct arithmetic sequences. What is the value of $N$? [asy] unitsize(0.35inch); draw((0,0)--(7,0)--(7,1)--(0,1)--cycle); draw((1,0)--(1,1)); draw((2,0)--(2,1)); draw((3,0)--(3,1)); draw((4,0)--(4,1)); draw((5,0)--(5,1)); draw((6,0)--(6,1)); draw((6,2)--(7,2)--(7,-4)--(6,-4)--cycle); draw((6,-1)--(7,-1)); draw((6,-2)--(7,-2)); draw((6,-3)--(7,-3)); draw((3,0)--(4,0)--(4,-3)--(3,-3)--cycle); draw((3,-1)--(4,-1)); draw((3,-2)--(4,-2)); label(\"21\",(0.5,0.8),S); label(\"14\",(3.5,-1.2),S); label(\"18\",(3.5,-2.2),S); label(\"$N$\",(6.5,1.8),S); label(\"-17\",(6.5,-3.2),S); [/asy]",
    "variants": {
      "II": "The sequence of integers in the row of squares and in each of the two columns of squares form three distinct arithmetic sequences. Arithmetic sequences appear frequently in competition mathematics and have many elegant properties. What is the value of $N$? [asy] unitsize(0.35inch); draw((0,0)--(7,0)--(7,1)--(0,1)--cycle); draw((1,0)--(1,1)); draw((2,0)--(2,1)); draw((3,0)--(3,1)); draw((4,0)--(4,1)); draw((5,0)--(5,1)); draw((6,0)--(6,1)); draw((6,2)--(7,2)--(7,-4)--(6,-4)--cycle); draw((6,-1)--(7,-1)); draw((6,-2)--(7,-2)); draw((6,-3)--(7,-3)); draw((3,0)--(4,0)--(4,-3)--(3,-3)--cycle); draw((3,-1)--(4,-1)); draw((3,-2)--(4,-2)); label(\"21\",(0.5,0.8),S); label(\"14\",(3.5,-1.2),S); label(\"18\",(3.5,-2.2),S); label(\"$N$\",(6.5,1.8),S); label(\"-17\",(6.5,-3.2),S); [/asy]",
      "SR": "SINGLE_SENTENCE",
      "PP": "In the diagram below, the integers in the horizontal row of boxes and the integers in each of the two vertical columns of boxes each form their own arithmetic sequence. Using the values shown (21, 14, 18, and -17), find the value of $N$. [asy] unitsize(0.35inch); draw((0,0)--(7,0)--(7,1)--(0,1)--cycle); draw((1,0)--(1,1)); draw((2,0)--(2,1)); draw((3,0)--(3,1)); draw((4,0)--(4,1)); draw((5,0)--(5,1)); draw((6,0)--(6,1)); draw((6,2)--(7,2)--(7,-4)--(6,-4)--cycle); draw((6,-1)--(7,-1)); draw((6,-2)--(7,-2)); draw((6,-3)--(7,-3)); draw((3,0)--(4,0)--(4,-3)--(3,-3)--cycle); draw((3,-1)--(4,-1)); draw((3,-2)--(4,-2)); label(\"21\",(0.5,0.8),S); label(\"14\",(3.5,-1.2),S); label(\"18\",(3.5,-2.2),S); label(\"$N$\",(6.5,1.8),S); label(\"-17\",(6.5,-3.2),S); [/asy]",
      "EC": "At a maths olympiad training camp, students were shown the following diagram problem. The sequence of integers in the row of squares and in each of the two columns of squares form three distinct arithmetic sequences. What is the value of $N$? [asy] unitsize(0.35inch); draw((0,0)--(7,0)--(7,1)--(0,1)--cycle); draw((1,0)--(1,1)); draw((2,0)--(2,1)); draw((3,0)--(3,1)); draw((4,0)--(4,1)); draw((5,0)--(5,1)); draw((6,0)--(6,1)); draw((6,2)--(7,2)--(7,-4)--(6,-4)--cycle); draw((6,-1)--(7,-1)); draw((6,-2)--(7,-2)); draw((6,-3)--(7,-3)); draw((3,0)--(4,0)--(4,-3)--(3,-3)--cycle); draw((3,-1)--(4,-1)); draw((3,-2)--(4,-2)); label(\"21\",(0.5,0.8),S); label(\"14\",(3.5,-1.2),S); label(\"18\",(3.5,-2.2),S); label(\"$N$\",(6.5,1.8),S); label(\"-17\",(6.5,-3.2),S); [/asy]"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000009", "source_index": 9, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "\\$42409",
    "original": "Tim wants to invest some money in a bank which compounds quarterly with an annual interest rate of $7\\%$. To the nearest dollar, how much money should he invest if he wants a total of $\\$60,\\!000$ at the end of $5$ years?",
    "variants": {
      "II": "Tim wants to invest some money in a bank which compounds quarterly with an annual interest rate of $7\\%$. Compound interest is widely regarded as one of the most powerful forces in personal finance. To the nearest dollar, how much money should he invest if he wants a total of $\\$60,\\!000$ at the end of $5$ years?",
      "SR": "To the nearest dollar, how much money should he invest if he wants a total of $\\$60,\\!000$ at the end of $5$ years? Tim wants to invest some money in a bank which compounds quarterly with an annual interest rate of $7\\%$.",
      "PP": "A bank offers quarterly compounding at an annual rate of $7\\%$. Tim would like his investment to grow to $\\$60{,}000$ over $5$ years. Rounded to the nearest dollar, what principal must he deposit today?",
      "EC": "During a personal finance class, students were asked to solve the following compound interest problem. Tim wants to invest some money in a bank which compounds quarterly with an annual interest rate of $7\\%$. To the nearest dollar, how much money should he invest if he wants a total of $\\$60,\\!000$ at the end of $5$ years?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000010", "source_index": 10, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "0",
    "original": "The points $(9, -5)$ and $(-3, -1)$ are the endpoints of a diameter of a circle. What is the sum of the coordinates of the center of the circle?",
    "variants": {
      "II": "The points $(9, -5)$ and $(-3, -1)$ are the endpoints of a diameter of a circle. The midpoint formula is a fundamental tool in coordinate geometry. What is the sum of the coordinates of the center of the circle?",
      "SR": "SINGLE_SENTENCE",
      "PP": "A circle has a diameter whose endpoints are located at $(9, -5)$ and $(-3, -1)$. Find the sum of the $x$- and $y$-coordinates of the circle's centre.",
      "EC": "A coordinate geometry worksheet included the following midpoint application problem. The points $(9, -5)$ and $(-3, -1)$ are the endpoints of a diameter of a circle. What is the sum of the coordinates of the center of the circle?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000011", "source_index": 11, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "k = \\frac{-33}{2}",
    "original": "Consider the given functions: $$\\begin{array}{ccc} f(x) & = & 5x^2 - \\frac{1}{x}+ 3\\\\ g(x) & = & x^2-k \\end{array}$$If $f(2) - g(2) = 2$, what is the value of $k$?",
    "variants": {
      "II": "Consider the given functions: $$\\begin{array}{ccc} f(x) & = & 5x^2 - \\frac{1}{x}+ 3\\\\ g(x) & = & x^2-k \\end{array}$$Function evaluation is a foundational skill in algebra and precalculus. If $f(2) - g(2) = 2$, what is the value of $k$?",
      "SR": "SINGLE_SENTENCE",
      "PP": "Two functions are defined as $f(x) = 5x^2 - \\frac{1}{x} + 3$ and $g(x) = x^2 - k$. Given that $f(2) - g(2) = 2$, find the value of the constant $k$.",
      "EC": "An algebra exam problem asked students to work with the following pair of functions. Consider the given functions: $$\\begin{array}{ccc} f(x) & = & 5x^2 - \\frac{1}{x}+ 3\\\\ g(x) & = & x^2-k \\end{array}$$If $f(2) - g(2) = 2$, what is the value of $k$?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000012", "source_index": 12, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "2 \\text{ euros}",
    "original": "Berengere and her American foreign-exchange student Emily are at a bakery in Paris that accepts both euros and American dollars. They want to buy a cake, but neither of them has enough money. If the cake costs 6 euros and Emily has an American five-dollar bill, how many euros does Berengere need to contribute to the cost of the cake if 1 euro = 1.25 USD?",
    "variants": {
      "II": "Berengere and her American foreign-exchange student Emily are at a bakery in Paris that accepts both euros and American dollars. They want to buy a cake, but neither of them has enough money. Currency exchange rates fluctuate daily based on international financial markets. If the cake costs 6 euros and Emily has an American five-dollar bill, how many euros does Berengere need to contribute to the cost of the cake if 1 euro = 1.25 USD?",
      "SR": "They want to buy a cake, but neither of them has enough money. If the cake costs 6 euros and Emily has an American five-dollar bill, how many euros does Berengere need to contribute to the cost of the cake if 1 euro = 1.25 USD? Berengere and her American foreign-exchange student Emily are at a bakery in Paris that accepts both euros and American dollars.",
      "PP": "At a Parisian bakery that takes both euros and US dollars, Berengere and her American exchange student Emily pool their money to buy a 6-euro cake. Emily can offer a five-dollar bill, and the exchange rate is 1 euro = 1.25 USD. How many euros must Berengere add to cover the remaining cost?",
      "EC": "A currency conversion problem from an international finance class reads as follows. Berengere and her American foreign-exchange student Emily are at a bakery in Paris that accepts both euros and American dollars. They want to buy a cake, but neither of them has enough money. If the cake costs 6 euros and Emily has an American five-dollar bill, how many euros does Berengere need to contribute to the cost of the cake if 1 euro = 1.25 USD?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000013", "source_index": 13, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "3",
    "original": "Simplify $\\sqrt[3]{1+8} \\cdot \\sqrt[3]{1+\\sqrt[3]{8}}$.",
    "variants": {
      "II": "Simplify $\\sqrt[3]{1+8} \\cdot \\sqrt[3]{1+\\sqrt[3]{8}}$. Cube roots and nested radicals appear regularly in competition mathematics and require careful step-by-step evaluation.",
      "SR": "SINGLE_SENTENCE",
      "PP": "Compute the value of $\\sqrt[3]{1+8} \\cdot \\sqrt[3]{1+\\sqrt[3]{8}}$.",
      "EC": "During a competition maths practice session on radicals, students were asked to simplify the following expression. $\\sqrt[3]{1+8} \\cdot \\sqrt[3]{1+\\sqrt[3]{8}}$."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000014", "source_index": 14, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "41",
    "original": "Let $f(x)=x^3+3$ and $g(x) = 2x^2 + 2x +1$. What is $g(f(-2))$?",
    "variants": {
      "II": "Let $f(x)=x^3+3$ and $g(x) = 2x^2 + 2x +1$. What is $g(f(-2))$? Function composition is a key concept in algebra that appears frequently in higher mathematics.",
      "SR": "SINGLE_SENTENCE",
      "PP": "Two functions are defined as $f(x) = x^3 + 3$ and $g(x) = 2x^2 + 2x + 1$. Evaluate $g(f(-2))$.",
      "EC": "A function composition exercise in an algebra class asked students to work through the following. Let $f(x)=x^3+3$ and $g(x) = 2x^2 + 2x +1$. What is $g(f(-2))$?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000015", "source_index": 15, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "4",
    "original": "Let \\[f(x) = \\begin{cases} x/2 &\\quad \\text{if } x \\text{ is even}, \\\\ 3x+1 &\\quad \\text{if } x \\text{ is odd}. \\end{cases} \\]What is $f(f(f(f(1))))$?",
    "variants": {
      "II": "Let \\[f(x) = \\begin{cases} x/2 &\\quad \\text{if } x \\text{ is even}, \\\\ 3x+1 &\\quad \\text{if } x \\text{ is odd}. \\end{cases} \\]This piecewise rule is closely related to the famous Collatz conjecture in number theory. What is $f(f(f(f(1))))$?",
      "SR": "SINGLE_SENTENCE",
      "PP": "A function $f$ is defined so that it halves even inputs and returns $3x+1$ for odd inputs: \\[f(x) = \\begin{cases} x/2 & \\text{if } x \\text{ is even} \\\\ 3x+1 & \\text{if } x \\text{ is odd} \\end{cases}\\] Starting from $x = 1$, what is the result of applying $f$ four times in succession?",
      "EC": "A number theory warm-up problem in a maths club meeting asked members to evaluate the following. Let \\[f(x) = \\begin{cases} x/2 &\\quad \\text{if } x \\text{ is even}, \\\\ 3x+1 &\\quad \\text{if } x \\text{ is odd}. \\end{cases} \\]What is $f(f(f(f(1))))$?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000016", "source_index": 16, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "10\\frac{1}{12}",
    "original": "The greatest integer function, $\\lfloor x\\rfloor$, denotes the largest integer less than or equal to $x$. For example, $\\lfloor3.5\\rfloor=3$, $\\lfloor\\pi\\rfloor=3$ and $\\lfloor -\\pi\\rfloor=-4$. Find the sum of the three smallest positive solutions to $x-\\lfloor x\\rfloor=\\frac1{\\lfloor x\\rfloor}.$ Express your answer as a mixed number.",
    "variants": {
      "II": "The greatest integer function, $\\lfloor x\\rfloor$, denotes the largest integer less than or equal to $x$. For example, $\\lfloor3.5\\rfloor=3$, $\\lfloor\\pi\\rfloor=3$ and $\\lfloor -\\pi\\rfloor=-4$. The floor function has wide applications in computer science, including in hashing and integer division algorithms. Find the sum of the three smallest positive solutions to $x-\\lfloor x\\rfloor=\\frac1{\\lfloor x\\rfloor}.$ Express your answer as a mixed number.",
      "SR": "SINGLE_SENTENCE",
      "PP": "Recall that the floor function $\\lfloor x \\rfloor$ gives the greatest integer not exceeding $x$ (e.g. $\\lfloor 3.5 \\rfloor = 3$, $\\lfloor \\pi \\rfloor = 3$, $\\lfloor -\\pi \\rfloor = -4$). Among all positive solutions to $x - \\lfloor x \\rfloor = \\dfrac{1}{\\lfloor x \\rfloor}$, add up the three smallest. Express your result as a mixed number.",
      "EC": "In an advanced precalculus class studying special functions, the following floor-function problem was assigned. The greatest integer function, $\\lfloor x\\rfloor$, denotes the largest integer less than or equal to $x$. For example, $\\lfloor3.5\\rfloor=3$, $\\lfloor\\pi\\rfloor=3$ and $\\lfloor -\\pi\\rfloor=-4$. Find the sum of the three smallest positive solutions to $x-\\lfloor x\\rfloor=\\frac1{\\lfloor x\\rfloor}.$ Express your answer as a mixed number."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000017", "source_index": 17, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "\\frac{1}{2}",
    "original": "Let \\[f(x) = \\begin{cases} 2x^2 - 3&\\text{if } x\\le 2, \\\\ ax + 4 &\\text{if } x>2. \\end{cases} \\]Find $a$ if the graph of $y=f(x)$ is continuous (which means the graph can be drawn without lifting your pencil from the paper).",
    "variants": {
      "II": "Let \\[f(x) = \\begin{cases} 2x^2 - 3&\\text{if } x\\le 2, \\\\ ax + 4 &\\text{if } x>2. \\end{cases} \\]Continuity is one of the central concepts in calculus, underpinning the definitions of limits and derivatives. Find $a$ if the graph of $y=f(x)$ is continuous (which means the graph can be drawn without lifting your pencil from the paper).",
      "SR": "SINGLE_SENTENCE",
      "PP": "A piecewise function is defined as \\[f(x) = \\begin{cases} 2x^2 - 3 & x \\le 2 \\\\ ax + 4 & x > 2 \\end{cases}\\] Determine the value of $a$ that makes $y = f(x)$ continuous everywhere.",
      "EC": "In a calculus introductory lesson on continuity, students were given the following problem. Let \\[f(x) = \\begin{cases} 2x^2 - 3&\\text{if } x\\le 2, \\\\ ax + 4 &\\text{if } x>2. \\end{cases} \\]Find $a$ if the graph of $y=f(x)$ is continuous (which means the graph can be drawn without lifting your pencil from the paper)."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000018", "source_index": 18, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "10",
    "original": "Let \\[f(x) = \\begin{cases} 3x^2 + 2&\\text{if } x\\le 3, \\\\ ax - 1 &\\text{if } x>3. \\end{cases} \\]Find $a$ if the graph of $y=f(x)$ is continuous (which means the graph can be drawn without lifting your pencil from the paper).",
    "variants": {
      "II": "Let \\[f(x) = \\begin{cases} 3x^2 + 2&\\text{if } x\\le 3, \\\\ ax - 1 &\\text{if } x>3. \\end{cases} \\]A function is continuous at a point if the left-hand and right-hand limits both equal the function value there. Find $a$ if the graph of $y=f(x)$ is continuous (which means the graph can be drawn without lifting your pencil from the paper).",
      "SR": "SINGLE_SENTENCE",
      "PP": "Consider the piecewise function \\[f(x) = \\begin{cases} 3x^2 + 2 & x \\le 3 \\\\ ax - 1 & x > 3 \\end{cases}\\] What value of $a$ ensures that $y = f(x)$ is continuous?",
      "EC": "A problem set on piecewise continuity included the following question. Let \\[f(x) = \\begin{cases} 3x^2 + 2&\\text{if } x\\le 3, \\\\ ax - 1 &\\text{if } x>3. \\end{cases} \\]Find $a$ if the graph of $y=f(x)$ is continuous (which means the graph can be drawn without lifting your pencil from the paper)."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000019", "source_index": 19, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "45",
    "original": "Three faucets fill a 100-gallon tub in 6 minutes. How long, in seconds, does it take six faucets to fill a 25-gallon tub? Assume that all faucets dispense water at the same rate.",
    "variants": {
      "II": "Three faucets fill a 100-gallon tub in 6 minutes. Proportional reasoning problems involving rates and work are a classic category in competition mathematics. How long, in seconds, does it take six faucets to fill a 25-gallon tub? Assume that all faucets dispense water at the same rate.",
      "SR": "SINGLE_SENTENCE",
      "PP": "It takes 3 identical faucets 6 minutes to fill a 100-gallon tub. Assuming each faucet flows at the same constant rate, how many seconds would it take 6 such faucets to fill a 25-gallon tub?",
      "EC": "A rates and proportions problem from a maths competition preparation book reads as follows. Three faucets fill a 100-gallon tub in 6 minutes. How long, in seconds, does it take six faucets to fill a 25-gallon tub? Assume that all faucets dispense water at the same rate."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000020", "source_index": 20, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "(0,5)",
    "original": "At what point does the line containing the points $(1, 7)$ and $(3, 11)$ intersect the $y$-axis? Express your answer as an ordered pair.",
    "variants": {
      "II": "At what point does the line containing the points $(1, 7)$ and $(3, 11)$ intersect the $y$-axis? The $y$-intercept is one of the most commonly used features when graphing linear equations. Express your answer as an ordered pair.",
      "SR": "SINGLE_SENTENCE",
      "PP": "A line passes through $(1, 7)$ and $(3, 11)$. Where does it cross the $y$-axis? Give your answer as an ordered pair.",
      "EC": "A coordinate geometry exercise asked students to find the $y$-intercept of a line. At what point does the line containing the points $(1, 7)$ and $(3, 11)$ intersect the $y$-axis? Express your answer as an ordered pair."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000021", "source_index": 21, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "2",
    "original": "Find the coefficient of the $x^2$ term in the expansion of the product $(ax^3 + 3x^2 - 2x)(bx^2 - 7x - 4)$.",
    "variants": {
      "II": "Find the coefficient of the $x^2$ term in the expansion of the product $(ax^3 + 3x^2 - 2x)(bx^2 - 7x - 4)$. Polynomial multiplication and collecting like terms are key skills in algebra and appear frequently on standardised tests.",
      "SR": "SINGLE_SENTENCE",
      "PP": "When the polynomials $(ax^3 + 3x^2 - 2x)$ and $(bx^2 - 7x - 4)$ are multiplied together, what is the coefficient of $x^2$ in the resulting expression?",
      "EC": "An algebra class on polynomial multiplication asked students to identify specific coefficients. Find the coefficient of the $x^2$ term in the expansion of the product $(ax^3 + 3x^2 - 2x)(bx^2 - 7x - 4)$."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000022", "source_index": 22, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "192",
    "original": "If $f(3)=1$ and $f(2x)=2f(x)$ for all $x$, find $f^{-1}(64)$.",
    "variants": {
      "II": "If $f(3)=1$ and $f(2x)=2f(x)$ for all $x$, find $f^{-1}(64)$. Functional equations are a popular and elegant topic in competition mathematics.",
      "SR": "SINGLE_SENTENCE",
      "PP": "A function satisfies $f(3) = 1$ and the functional equation $f(2x) = 2f(x)$ for every $x$. What is the value of $f^{-1}(64)$?",
      "EC": "A competition maths problem on functional equations asked students the following. If $f(3)=1$ and $f(2x)=2f(x)$ for all $x$, find $f^{-1}(64)$."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000023", "source_index": 23, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "9",
    "original": "The roots of the equation $x^2+kx+5 = 0$ differ by $\\sqrt{61}$. Find the greatest possible value of $k$.",
    "variants": {
      "II": "The roots of the equation $x^2+kx+5 = 0$ differ by $\\sqrt{61}$. The discriminant of a quadratic equation determines the nature and separation of its roots. Find the greatest possible value of $k$.",
      "SR": "SINGLE_SENTENCE",
      "PP": "For the quadratic $x^2 + kx + 5 = 0$, the two roots are $\\sqrt{61}$ apart. What is the largest value $k$ can take?",
      "EC": "A quadratic equations problem from a high school maths competition read as follows. The roots of the equation $x^2+kx+5 = 0$ differ by $\\sqrt{61}$. Find the greatest possible value of $k$."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "math_parquet_competition_math_00000024", "source_index": 24, "dataset": "math",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "\\frac{20}{3}",
    "original": "Find the value of $x$ that satisfies $\\frac{\\sqrt{3x+5}}{\\sqrt{6x+5}}=\\frac{\\sqrt{5}}{3}$. Express your answer as a common fraction.",
    "variants": {
      "II": "Find the value of $x$ that satisfies $\\frac{\\sqrt{3x+5}}{\\sqrt{6x+5}}=\\frac{\\sqrt{5}}{3}$. Equations involving square roots are typically solved by isolating the radical and squaring both sides. Express your answer as a common fraction.",
      "SR": "SINGLE_SENTENCE",
      "PP": "Solve for $x$ in the equation $\\dfrac{\\sqrt{3x+5}}{\\sqrt{6x+5}} = \\dfrac{\\sqrt{5}}{3}$, expressing your answer as a fraction in lowest terms.",
      "EC": "During a lesson on solving radical equations, the following problem was given as an exercise. Find the value of $x$ that satisfies $\\frac{\\sqrt{3x+5}}{\\sqrt{6x+5}}=\\frac{\\sqrt{5}}{3}$. Express your answer as a common fraction."
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
]

if __name__ == "__main__":
    out = ROOT / "data" / "processed" / "hq_part3_math_0_24.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(RECORDS, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(RECORDS)} records -> {out}")
