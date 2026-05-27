"""Replace GPT's 100 lazy PP variants (MATH + SVAMP) with proper paraphrases."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data" / "processed" / "hq_perturbations_gpt.json"

with open(PATH, encoding="utf-8") as f:
    records = json.load(f)

idx = {r["id"]: i for i, r in enumerate(records)}

def pp(rid, text):
    records[idx[rid]]["variants"]["PP"] = text

def orig(rid):
    return records[idx[rid]]["original"]

# ── SVAMP 50–74 ────────────────────────────────────────────────────────────────

pp("svamp_main_all_00000050",
   "A zoo cage held 93 snakes alongside 97 alligators. 40 of the alligators had concealed themselves. How many alligators remained visible?")

pp("svamp_main_all_00000051",
   "Out of the 14 books in the 'crazy silly school' series, you have already finished 8. How many titles from this series are still left for you to read?")

pp("svamp_main_all_00000052",
   "Emily wanted to craft bead necklaces for her 43 friends. Using 20 beads in total, she completed 5 necklaces. What was the bead count required for each necklace?")

pp("svamp_main_all_00000053",
   "Each bag Frank filled held 11 candies. Given that he started with 22 candies in total, how many bags was he able to fill completely?")

pp("svamp_main_all_00000054",
   "A waiter started his shift with 12 customers. Some left, bringing the count to 14, and then 10 more walked in. How many customers does he have now?")

pp("svamp_main_all_00000055",
   "In his garden a farmer grew 90 tomatoes. He harvested 154 of them the previous day and another 50 today. What is the combined total of tomatoes he has picked?")

pp("svamp_main_all_00000056",
   "A basket holds 5 red peaches, 14 yellow peaches, and 6 green peaches. What is the total count of peaches that are either yellow or green?")

pp("svamp_main_all_00000057",
   "As winter drew near, most animals set off for warmer regions. Of the 89 bird families living by the mountain, 60 flew away for the season. By how many did the departing families outnumber those that stayed?")

pp("svamp_main_all_00000058",
   "A vase originally contained 9 roses and 6 orchids. After Jessica added more flowers from her garden, the vase now holds 13 orchids and 3 roses. How many more orchids than roses are in the vase now?")

pp("svamp_main_all_00000059",
   "After their meal, the group toured Buckingham Palace, which displayed 39 paintings. Rachel learned that 661 people visited that day, whereas 600 had come the day before. By how many did that day's visitors exceed the previous day's?")

pp("svamp_main_all_00000060",
   "While serving 12 customers, a waiter saw 15 walk out and 14 new ones arrive. How many customers does he have at this point?")

pp("svamp_main_all_00000061",
   "Emily plans to make bead necklaces for her 72 friends. She has 6 beads available and every necklace requires 3 beads. How many necklaces can she complete?")

pp("svamp_main_all_00000062",
   "He maintained 26 saltwater aquariums housing a combined total of 52 animals, with equal numbers in each tank. How many saltwater animals were kept in each aquarium?")

pp("svamp_main_all_00000063",
   "Mary's cake recipe calls for 11 cups of flour and 7 cups of sugar. After adding some flour, she still needs 2 more cups of flour than sugar. How many cups of flour has she put in already?")

pp("svamp_main_all_00000064",
   "A baker produced 149 cakes and 91 pastries. After selling 10 cakes and 90 pastries, how many cakes does the baker have remaining?")

pp("svamp_main_all_00000065",
   "Dave's phone held 24 files and 13 apps. Once he removed some, he was left with 17 apps and 21 files. How many files did he end up deleting?")

pp("svamp_main_all_00000066",
   "An industrial machine turned out 9 shirts the previous day and 8 shirts today. Given that its rate is 2 shirts per minute, for how many minutes did it operate today?")

pp("svamp_main_all_00000067",
   "Rebecca is dividing her 15 eggs into 3 equal groups. She also owns 4 marbles. How many eggs will go into each group?")

pp("svamp_main_all_00000068",
   "Matthew handed 2 crackers to each of his 11 friends. How many crackers did Matthew have in total?")

pp("svamp_main_all_00000069",
   "After spending 78 dollars at the supermarket, Olivia had 33 dollars left. How much money did she start with?")

pp("svamp_main_all_00000070",
   "Lewis earns $ 1357 per week over a harvest season lasting 223 weeks. What would his total earnings be after working 73 full harvest seasons?")

pp("svamp_main_all_00000071",
   "Sofia polled 310 students about food preferences. Of those, 185 chose mashed potatoes and the rest voted for bacon. How many students picked bacon?")

pp("svamp_main_all_00000072",
   "Jack received 3 emails and 64 letters in the morning and another 5 emails and 54 letters in the afternoon. What was the total number of emails he received throughout the day?")

pp("svamp_main_all_00000073",
   "Paco began with 40 cookies, ate 2 of them, and then went out to buy 37 more. How many cookies does Paco have now?")

pp("svamp_main_all_00000074",
   "Sofia collected food suggestions from students. Of them, 218 recommended both mashed potatoes and bacon, while 351 wanted only bacon added to the menu. How many students in total suggested adding bacon?")

# ── SVAMP 75–99 ────────────────────────────────────────────────────────────────

pp("svamp_main_all_00000075",
   "You have 53 bags of cookies with 41 cookies in each bag. What is the total number of cookies you would have?")

pp("svamp_main_all_00000076",
   "Rachel's homework load included 2 pages of reading and 4 pages of math. By how many pages did the math assignment exceed the reading one?")

pp("svamp_main_all_00000077",
   "Jake arrived at the park with 4 balloons while Allan brought 5. Allan then purchased 3 more at the park. How many balloons did Allan have in total?")

pp("svamp_main_all_00000078",
   "Julia played tag with 8 kids on Monday, 11 on Tuesday, and 9 on Wednesday. What was the difference between Tuesday's and Wednesday's counts?")

pp("svamp_main_all_00000079",
   "The Razorback shop nets $ 5 per jersey and $ 215 per t-shirt. They moved 20 t-shirts and 64 jerseys at the Arkansas–Texas Tech game. What were their total earnings from t-shirt sales alone?")

pp("svamp_main_all_00000080",
   "A bus had 36 children on board when it stopped. At the stop, 68 children got off and some boarded, leaving 12 children on the bus. By how much did the number who got off exceed the number who got on?")

pp("svamp_main_all_00000081",
   "Brenda's mother baked 14 cookies to share equally between 2 guests. How many cookies did each guest receive?")

pp("svamp_main_all_00000082",
   "Tiffany had 4 bags of cans after Monday's recycling run. She picked up more bags the next day and ended up with 6 bags in total. How many bags did she collect on that second day?")

pp("svamp_main_all_00000083",
   "A school had 632 girls and 410 boys. Then 465 more girls enrolled. By how many does the current girl count exceed the boy count?")

pp("svamp_main_all_00000084",
   "Emily makes bead necklaces, each requiring 5 beads. She produced 4 necklaces. How many beads did Emily use in total?")

pp("svamp_main_all_00000085",
   "Randy owns 95 blocks. He used 20 to construct a house and 50 to construct a tower. How many more blocks went into the tower than into the house?")

pp("svamp_main_all_00000086",
   "On a fence sat 2 birds and 6 storks. When 3 more birds arrived, how many more storks than birds were perched on the fence?")

pp("svamp_main_all_00000087",
   "The Razorback t-shirt shop brought in $ 51 by selling 3 t-shirts at the Arkansas–Texas Tech game. What was the price of each individual t-shirt?")

pp("svamp_main_all_00000088",
   "Paco had 12 cookies, ate 16 of them, and gave 21 to a friend. By how many did the cookies he gave away exceed the ones he ate?")

pp("svamp_main_all_00000089",
   "After their meal the group visited Buckingham Palace, where Rachel found that 317 people toured that day compared to 295 the day before. How many more visitors came on that day than the previous one?")

pp("svamp_main_all_00000090",
   "Josh's marble collection held 3 marbles. During the day he found 6 more but lost 5. By how many did the marbles he found outnumber those he lost?")

pp("svamp_main_all_00000091",
   "Sofia asked students for menu suggestions. Of those surveyed, 408 favored mashed potatoes while 42 preferred bacon. What was the difference in votes between mashed-potato and bacon supporters?")

pp("svamp_main_all_00000092",
   "Paco started with 40 cookies. He ate 5 and handed 13 to a friend. How many cookies does Paco have left?")

pp("svamp_main_all_00000093",
   "Paco had 17 cookies in total, consuming 14 himself and passing 13 to a friend. How many more cookies did he eat than he gave away?")

pp("svamp_main_all_00000094",
   "Julia played tag with 19 kids on Monday and 18 on Tuesday, spending a combined 38 hours across both days. How many more kids did she play with on Monday than on Tuesday?")

pp("svamp_main_all_00000095",
   "Dan had $ 5 and spent $ 2 on a candy bar and $ 3 on a chocolate. By how much did the chocolate cost more than the candy bar?")

pp("svamp_main_all_00000096",
   "Ed started with 29 more marbles than Doug. After losing 17 marbles at the playground, by how many marbles does Ed still lead Doug?")

pp("svamp_main_all_00000097",
   "A grasshopper, a frog, and a mouse competed in a jumping contest. The grasshopper leaped 19 inches, the frog jumped 10 inches beyond the grasshopper, and the mouse cleared 20 inches more than the frog. How much farther did the mouse jump than the grasshopper?")

pp("svamp_main_all_00000098",
   "Frank's favorite book had 112 pages and took him 16 days to finish. At what average rate, in pages per day, did he read?")

pp("svamp_main_all_00000099",
   "The 'crazy silly school' series has 20 books in total, and you still have 5 unread. How many books in the series have you already finished?")

# ── MATH 50–74 ────────────────────────────────────────────────────────────────

pp("math_parquet_competition_math_00000050",
   "Find the value of the expression \\[ (a^2+b)^2 - (a^2-b)^2 \\] given that $a=4$ and $b=1$.")

# math_51 has long ASY code — construct from original to avoid re-typing it
_o51 = orig("math_parquet_competition_math_00000051")
_asy51_s = _o51.index("[asy]")
_asy51_e = _o51.index("[/asy]") + len("[/asy]")
pp("math_parquet_competition_math_00000051",
   "The graph of $y=u(x)$ is partially shown below:\n"
   + _o51[_asy51_s:_asy51_e]
   + "\nCompute the exact value of $u(-2.33)+u(-0.81)+u(0.81)+u(2.33)$.")

pp("math_parquet_competition_math_00000052",
   "Two numbers have a sum of $45$ and a difference of $3$. Which of the two is the smaller number?")

pp("math_parquet_competition_math_00000053",
   "Given that $m+\\frac{1}{m}=8$, compute $m^{2}+\\frac{1}{m^{2}}+4$.")

pp("math_parquet_competition_math_00000054",
   "To solve $11x^2-44x-99=0$, Krzysztof completed the square and rewrote it as $$(x+r)^2 = s,$$where $r$ and $s$ are constants. Determine $r+s$.")

pp("math_parquet_competition_math_00000055",
   "Compute the value of $\\log_3\\frac{1}{\\sqrt3}$.")

pp("math_parquet_competition_math_00000056",
   "Emily calculates $31^2$ in her head by starting from $30^2$ and adding 61. Using a similar approach, she finds $29^2$ by subtracting a number from $30^2$. What is that number?")

pp("math_parquet_competition_math_00000057",
   "Find the number of distinct solutions to the equation $|x-7| = |x+1|$.")

pp("math_parquet_competition_math_00000058",
   "Find all values of $y$ that satisfy $|y-6| + 2y = 9$.")

pp("math_parquet_competition_math_00000059",
   "Suppose $a$ and $b$ are the roots of $x^2-mx+2=0.$ If $a+(1/b)$ and $b+(1/a)$ are roots of $x^2-px+q=0,$ what is the value of $q$?")

pp("math_parquet_competition_math_00000060",
   "Define $f(x)=3x-2$ and $g(x)=f(f(f(f(x))))$. Given that the domain of $g$ is $0\\leq x\\leq 2$, what is the range of $g$?")

pp("math_parquet_competition_math_00000061",
   "A circle is described by $x^2+y^2=-2x-10y-16$. If $(x,y)$ denotes its center, find $x+y$.")

# math_62 has long ASY code — construct from original
_o62 = orig("math_parquet_competition_math_00000062")
_asy62_s = _o62.index("[asy]")
_asy62_e = _o62.index("[/asy]") + len("[/asy]")
pp("math_parquet_competition_math_00000062",
   "Wanda wants to find the Fermat point $P$ of $\\triangle ABC$, with $A$ at the origin, "
   "$B$ at $(8,-1)$, and $C$ at $(5,4)$ (the Fermat point minimizes total distance to all vertices). "
   "She guesses $P = (4,2)$ and computes the sum of distances from $P$ to each vertex. "
   "The result equals $m + n\\sqrt{5}$ for integers $m$ and $n$. What is $m + n$?\n"
   + _o62[_asy62_s:_asy62_e])

pp("math_parquet_competition_math_00000063",
   "Expand and simplify $(3-2i)^2$, writing the result in the form $a+bi$.")

pp("math_parquet_competition_math_00000064",
   "For $d\\not=0$, the expression $\\left(12d+13+14d^2\\right)+\\left(2d+1\\right)$ can be written as $ad+b+cd^2$ for integers $a$, $b$, $c$. Determine $a+b+c$.")

pp("math_parquet_competition_math_00000065",
   "In a sequence where every term after the first is inversely proportional to the preceding term with a fixed constant of proportionality, the first term is 2 and the second is 5. What is the 12th term?")

pp("math_parquet_competition_math_00000066",
   "Assign the values 5, 6, 7, and 8 in any order to variables $f$, $g$, $h$, and $j$. What is the maximum possible value of $fg+gh+hj+fj$?")

pp("math_parquet_competition_math_00000067",
   "Let $p$ and $q$ be the two distinct roots of $$(x-5)(2x+9) = x^2-13x+40.$$Compute $(p + 3)(q + 3)$.")

pp("math_parquet_competition_math_00000068",
   "How many integer values of $n$ satisfy $\\sqrt{n} \\le \\sqrt{4n - 6} < \\sqrt{2n + 5}$?")

pp("math_parquet_competition_math_00000069",
   "Evaluate $(2x + 5)^2$ at $x = 3$.")

pp("math_parquet_competition_math_00000070",
   "Solve for $x$: $16^{16}+16^{16}+16^{16}+16^{16}=2^x$.")

pp("math_parquet_competition_math_00000071",
   "Two consecutive page numbers have a product of $18{,}360.$ Find their sum.")

pp("math_parquet_competition_math_00000072",
   "For the equation $x^2-5x+5=0$, compute the absolute value of the difference between its two solutions.")

pp("math_parquet_competition_math_00000073",
   "Find $x$ such that $\\dfrac{1}{2} + \\dfrac{1}{x} = \\dfrac{5}{6}$.")

# math_74 has long ASY code — construct from original
_o74 = orig("math_parquet_competition_math_00000074")
_asy74_s = _o74.index("[asy]")
_asy74_e = _o74.index("[/asy]") + len("[/asy]")
pp("math_parquet_competition_math_00000074",
   "The graph below shows part of a quadratic function $f(x)$. "
   "Let $g(x)=-f(x)$ and $h(x)=f(-x)$. "
   "Let $a$ be the number of intersections between $y=f(x)$ and $y=g(x)$, "
   "and $b$ the number of intersections between $y=f(x)$ and $y=h(x)$. "
   "What is $10a+b$?\n"
   + _o74[_asy74_s:_asy74_e])

# ── MATH 75–99 ────────────────────────────────────────────────────────────────

pp("math_parquet_competition_math_00000075",
   "Find the total of all $x$ values that satisfy $x^2-5x+5=9$.")

pp("math_parquet_competition_math_00000076",
   "Rationalize the denominator and simplify: $$\\frac{1}{1+ \\frac{1}{\\sqrt{3}+1}}.$$")

pp("math_parquet_competition_math_00000077",
   "An arithmetic sequence starts with 1, 10, and 19. Determine the value of its 21st term.")

pp("math_parquet_competition_math_00000078",
   "Count the integers $n$ for which $(n+3)(n-7) \\le 0$.")

# math_79 has ASY code — construct from original
_o79 = orig("math_parquet_competition_math_00000079")
_asy79_s = _o79.index("[asy]")
_asy79_e = _o79.index("[/asy]") + len("[/asy]")
pp("math_parquet_competition_math_00000079",
   "Using the graph of $y=ax^2+bx+c$ shown below, where $a$, $b$, and $c$ are integers, compute $a-b+c$.\n"
   + _o79[_asy79_s:_asy79_e])

pp("math_parquet_competition_math_00000080",
   "The values $\\frac{1}{2}, x-1, 3x, \\ldots$ form an arithmetic sequence. Find the value of $x$.")

pp("math_parquet_competition_math_00000081",
   "Evaluate $\\frac{x^8+12x^4+36}{x^4+6}$ for $x=5$.")

pp("math_parquet_competition_math_00000082",
   "Given $x-y=15$ and $xy=4$, compute $x^2+y^2$.")

pp("math_parquet_competition_math_00000083",
   "Find the distance from the center of the circle $x^2+y^2=-4x+6y-12$ to the point $(1,7)$.")

pp("math_parquet_competition_math_00000084",
   "A geometric sequence of positive integers has first term 3 and fourth term 192. What is the third term?")

pp("math_parquet_competition_math_00000085",
   "Find the $x$-value at which the vertical asymptote of $y=\\frac{x+2}{5x-7}$ occurs.")

pp("math_parquet_competition_math_00000086",
   "A geometric sequence of positive integers begins with 2 and has 162 as its fifth term. What is the sixth term?")

pp("math_parquet_competition_math_00000087",
   "A circle passes through $(0,4)$ and $(1,3)$ with its center on the $x$-axis. What is the radius?")

pp("math_parquet_competition_math_00000088",
   "In the Cartesian plane, the $x$-coordinates of the 33 vertices of polygon $P_1$ sum to $99$. "
   "Joining consecutive midpoints of $P_1$ produces $P_2$, and joining midpoints of $P_2$ produces $P_3$. "
   "What is the sum of the $x$-coordinates of $P_3$'s vertices?")

pp("math_parquet_competition_math_00000089",
   "Define $f(x) = \\left\\lceil\\dfrac{1}{x+2}\\right\\rceil$ for $x > -2$ and "
   "$f(x) = \\left\\lfloor\\dfrac{1}{x+2}\\right\\rfloor$ for $x < -2$ "
   "(undefined at $x = -2$). Which integer is absent from the range of $f$?")

pp("math_parquet_competition_math_00000090",
   "A function $f(x)$ is defined by the table below.\n"
   "\\begin{tabular}{|c||c|c|c|c|c|} \\hline "
   "$x$ & 1 & 2 & 3 & 4 & 5 \\\\ \\hline "
   "$f(x)$ & 3 & 1 & 5 & 4 & 2 \\\\ \\hline \\end{tabular}\n"
   "Assuming $f^{-1}$ exists, compute $f^{-1}(f^{-1}(f^{-1}(1)))$.")

pp("math_parquet_competition_math_00000091",
   "Simplify $\\displaystyle\\frac{21}{\\sqrt{21}}$ by rationalizing the denominator.")

pp("math_parquet_competition_math_00000092",
   "What is the range of the function $y=|x+7|-|x-2|$?")

pp("math_parquet_competition_math_00000093",
   "Given that $a^2$ varies inversely with $b^3$, and $a=7$ when $b=3$, find $a^2$ when $b=6$.")

pp("math_parquet_competition_math_00000094",
   "Find the value of $x$ satisfying $$5^{x + 4} = 125^x.$$")

pp("math_parquet_competition_math_00000095",
   "Find $x$ given $(x-4)^3=\\left(\\frac18\\right)^{-1}$.")

pp("math_parquet_competition_math_00000096",
   "In the arithmetic sequence $1^2, x^2, 3^2, \\ldots$, find the positive value of $x$.")

pp("math_parquet_competition_math_00000097",
   "The temperature in Salt Lake, UT on a given day followed the formula $-t^2 +12t+50$, "
   "where $t$ is hours past noon. What is the largest $t$ at which the temperature was exactly 77 degrees?")

pp("math_parquet_competition_math_00000098",
   "Reduce the expression \\[2x+8x^2+9-(4-2x-8x^2)\\] and write it in the form $ax^2 +bx+c$, "
   "where $a$, $b$, and $c$ are real numbers.")

pp("math_parquet_competition_math_00000099",
   "Suppose the system \\begin{align*} 3x+y&=a,\\\\ 2x+5y&=2a, \\end{align*} "
   "has a solution with $x=2$. Find the value of $a$.")

# ── Save ───────────────────────────────────────────────────────────────────────
with open(PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)
print(f"Patched and saved -> {PATH}")
