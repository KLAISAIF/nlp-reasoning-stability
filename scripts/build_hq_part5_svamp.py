"""SVAMP records 0-24."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

RECORDS = [
  {
    "id": "svamp_main_all_00000000", "source_index": 0, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "51",
    "original": "Each pack of dvds costs 76 dollars. If there is a discount of 25 dollars on each pack. How much do you have to pay to buy each pack?",
    "variants": {
      "II": "Each pack of dvds costs 76 dollars. If there is a discount of 25 dollars on each pack. DVDs are a popular format for storing films and television series. How much do you have to pay to buy each pack?",
      "SR": "A discount of 25 dollars applies to each pack of dvds. Each pack originally costs 76 dollars. How much do you have to pay to buy each pack?",
      "PP": "A store sells DVD packs normally priced at 76 dollars each, with a current discount of 25 dollars per pack. What is the price you actually pay for a single pack?",
      "EC": "During a lesson on consumer maths and discounts, the teacher presents the following problem to the class. Each pack of dvds costs 76 dollars. If there is a discount of 25 dollars on each pack. How much do you have to pay to buy each pack?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000001", "source_index": 1, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "1",
    "original": "Dan had $ 3 left with him after he bought a candy bar. If he had $ 4 at the start. How much did the candy bar cost?",
    "variants": {
      "II": "Dan had $ 3 left with him after he bought a candy bar. If he had $ 4 at the start. Candy bars are one of the most popular impulse-buy items at checkout counters worldwide. How much did the candy bar cost?",
      "SR": "Dan started with $ 4. After he bought a candy bar he had $ 3 left. How much did the candy bar cost?",
      "PP": "Before buying a candy bar, Dan had $ 4. Afterwards he was left with $ 3. What was the price of the candy bar?",
      "EC": "A primary school maths worksheet included the following subtraction problem. Dan had $ 3 left with him after he bought a candy bar. If he had $ 4 at the start. How much did the candy bar cost?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000002", "source_index": 2, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "17",
    "original": "Paco had 26 salty cookies and 17 sweet cookies. He ate 14 sweet cookies and 9 salty cookies.. How many salty cookies did Paco have left?",
    "variants": {
      "II": "Paco had 26 salty cookies and 17 sweet cookies. He ate 14 sweet cookies and 9 salty cookies. Cookies are one of the most popular baked treats enjoyed by children and adults around the world. How many salty cookies did Paco have left?",
      "SR": "He ate 14 sweet cookies and 9 salty cookies. Paco had 26 salty cookies and 17 sweet cookies. How many salty cookies did Paco have left?",
      "PP": "Paco's cookie supply consisted of 26 salty and 17 sweet cookies. He snacked on 9 salty ones and 14 sweet ones. How many salty cookies remain?",
      "EC": "A maths teacher used the following problem to practise subtraction with two categories. Paco had 26 salty cookies and 17 sweet cookies. He ate 14 sweet cookies and 9 salty cookies.. How many salty cookies did Paco have left?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000003", "source_index": 3, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "22",
    "original": "43 children were riding on the bus. At the bus stop some children got off the bus. Then there were 21 children left on the bus.. How many children got off the bus at the bus stop?",
    "variants": {
      "II": "43 children were riding on the bus. At the bus stop some children got off the bus. Then there were 21 children left on the bus. School buses are a common form of transportation for students in many countries. How many children got off the bus at the bus stop?",
      "SR": "At the bus stop some children got off the bus. Then there were 21 children left on the bus. 43 children were riding on the bus. How many children got off the bus at the bus stop?",
      "PP": "A bus carrying 43 children stopped to let some passengers off, leaving 21 children still on board. How many children stepped off at the stop?",
      "EC": "A first-grade maths problem about number sentences reads as follows. 43 children were riding on the bus. At the bus stop some children got off the bus. Then there were 21 children left on the bus.. How many children got off the bus at the bus stop?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000004", "source_index": 4, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "2",
    "original": "28 children were riding on the bus. At the bus stop 82 children got on the bus while some got off the bus. Then there were 30 children altogether on the bus.. How many more children got on the bus than those that got off?",
    "variants": {
      "II": "28 children were riding on the bus. At the bus stop 82 children got on the bus while some got off the bus. Then there were 30 children altogether on the bus. Bus stops in busy cities can see dozens of passengers boarding and alighting every few minutes. How many more children got on the bus than those that got off?",
      "SR": "At the bus stop 82 children got on the bus while some got off the bus. 28 children were riding on the bus. Then there were 30 children altogether on the bus. How many more children got on the bus than those that got off?",
      "PP": "A bus had 28 children aboard. At a stop, 82 new children got on while an unknown number got off, leaving 30 children total. By how many did the number who boarded exceed the number who got off?",
      "EC": "A logic problem about bus passengers was included in an elementary school assessment. 28 children were riding on the bus. At the bus stop 82 children got on the bus while some got off the bus. Then there were 30 children altogether on the bus.. How many more children got on the bus than those that got off?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000005", "source_index": 5, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "46",
    "original": "There were 3 dollars in Olivia's wallet. She collected 49 more dollars from an atm. After she visited a supermarket there were 49 dollars left.. How much more money did she collect at the atm than she spent at the supermarket?",
    "variants": {
      "II": "There were 3 dollars in Olivia's wallet. She collected 49 more dollars from an atm. After she visited a supermarket there were 49 dollars left. ATMs are available around the clock in most urban areas and many rural communities. How much more money did she collect at the atm than she spent at the supermarket?",
      "SR": "She collected 49 more dollars from an atm. There were 3 dollars in Olivia's wallet. After she visited a supermarket there were 49 dollars left. How much more money did she collect at the atm than she spent at the supermarket?",
      "PP": "Olivia began with $ 3 in her wallet, then withdrew 49 dollars from an ATM. After grocery shopping she still had 49 dollars remaining. How much more did she take out at the ATM than she spent at the supermarket?",
      "EC": "A multi-step maths problem about personal finance reads as follows. There were 3 dollars in Olivia's wallet. She collected 49 more dollars from an atm. After she visited a supermarket there were 49 dollars left.. How much more money did she collect at the atm than she spent at the supermarket?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000006", "source_index": 6, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "3",
    "original": "Jerry had some action figures on a shelf in his room. Later he added 7 more action figures to the shelf. If there are a total of 10 action figures on his shelf now. How many action figures did he have initially on the shelf?",
    "variants": {
      "II": "Jerry had some action figures on a shelf in his room. Later he added 7 more action figures to the shelf. If there are a total of 10 action figures on his shelf now. Action figures are collectible toys based on characters from films, comics, and television series. How many action figures did he have initially on the shelf?",
      "SR": "Later he added 7 more action figures to the shelf. Jerry had some action figures on a shelf in his room. If there are a total of 10 action figures on his shelf now. How many action figures did he have initially on the shelf?",
      "PP": "Jerry keeps action figures on a shelf. After adding 7 more to his existing collection, he now has 10 in total. How many figures were on the shelf before he added the new ones?",
      "EC": "A reverse addition problem from a maths workbook reads as follows. Jerry had some action figures on a shelf in his room. Later he added 7 more action figures to the shelf. If there are a total of 10 action figures on his shelf now. How many action figures did he have initially on the shelf?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000007", "source_index": 7, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "9",
    "original": "Paco had 41 cookies. He gave 9 cookies to his friend and ate 18 cookies.. How many more cookies did he eat than those he gave to his friend?",
    "variants": {
      "II": "Paco had 41 cookies. He gave 9 cookies to his friend and ate 18 cookies. Sharing food with friends is a common social activity that builds bonds and trust. How many more cookies did he eat than those he gave to his friend?",
      "SR": "He gave 9 cookies to his friend and ate 18 cookies. Paco had 41 cookies. How many more cookies did he eat than those he gave to his friend?",
      "PP": "Starting with 41 cookies, Paco handed 9 to a friend and personally ate 18. How many more did he eat than he gave away?",
      "EC": "A word problem about cookies appeared in an elementary comparison exercise. Paco had 41 cookies. He gave 9 cookies to his friend and ate 18 cookies.. How many more cookies did he eat than those he gave to his friend?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000008", "source_index": 8, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "4",
    "original": "Mary is baking a cake. The recipe calls for 3 cups of sugar 10 cups of flour and 15 cups of salt. She already put in 6 cups of flour.. How many more cups of flour does she need to add?",
    "variants": {
      "II": "Mary is baking a cake. The recipe calls for 3 cups of sugar 10 cups of flour and 15 cups of salt. She already put in 6 cups of flour. Following a recipe precisely is essential to achieving the desired texture and taste in baking. How many more cups of flour does she need to add?",
      "SR": "The recipe calls for 3 cups of sugar 10 cups of flour and 15 cups of salt. She already put in 6 cups of flour. Mary is baking a cake. How many more cups of flour does she need to add?",
      "PP": "While baking a cake that requires 3 cups of sugar, 10 cups of flour, and 15 cups of salt, Mary has already added 6 cups of flour. How much more flour must she pour in?",
      "EC": "A baking-themed maths problem from a recipe class asks the following. Mary is baking a cake. The recipe calls for 3 cups of sugar 10 cups of flour and 15 cups of salt. She already put in 6 cups of flour.. How many more cups of flour does she need to add?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000009", "source_index": 9, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "21",
    "original": "A waiter had some customers. After 9 customers left he still had 12 customers.. How many customers did he have at the start?",
    "variants": {
      "II": "A waiter had some customers. After 9 customers left he still had 12 customers. Restaurant waitstaff typically manage several tables simultaneously during busy service periods. How many customers did he have at the start?",
      "SR": "After 9 customers left he still had 12 customers. A waiter had some customers. How many customers did he have at the start?",
      "PP": "When 9 diners left a restaurant, the waiter still had 12 customers to serve. How many customers were there originally?",
      "EC": "A missing-addend problem from a first-grade maths lesson reads as follows. A waiter had some customers. After 9 customers left he still had 12 customers.. How many customers did he have at the start?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000010", "source_index": 10, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "1",
    "original": "3 birds were sitting on the fence. 6 more storks and 2 more birds came to join them.. How many more storks than birds are sitting on the fence?",
    "variants": {
      "II": "3 birds were sitting on the fence. 6 more storks and 2 more birds came to join them. Storks are large migratory birds found across Europe, Africa, and Asia. How many more storks than birds are sitting on the fence?",
      "SR": "6 more storks and 2 more birds came to join them. 3 birds were sitting on the fence. How many more storks than birds are sitting on the fence?",
      "PP": "A fence originally held 3 birds; then 6 storks and 2 additional birds landed on it. By how many do the storks outnumber the birds?",
      "EC": "A comparison problem from a nature-themed maths worksheet reads as follows. 3 birds were sitting on the fence. 6 more storks and 2 more birds came to join them.. How many more storks than birds are sitting on the fence?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000011", "source_index": 11, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "143",
    "original": "They decided to hold the party in their backyard. If they have 11 sets of tables and each set has 13 chairs. How many chairs do they have in the backyard?",
    "variants": {
      "II": "They decided to hold the party in their backyard. If they have 11 sets of tables and each set has 13 chairs. Garden parties are a popular way to celebrate milestones in warmer months. How many chairs do they have in the backyard?",
      "SR": "If they have 11 sets of tables and each set has 13 chairs. They decided to hold the party in their backyard. How many chairs do they have in the backyard?",
      "PP": "For their backyard party, the hosts arranged 11 table sets, each accompanied by 13 chairs. What is the total number of chairs available?",
      "EC": "A multiplication problem from an event-planning scenario reads as follows. They decided to hold the party in their backyard. If they have 11 sets of tables and each set has 13 chairs. How many chairs do they have in the backyard?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000012", "source_index": 12, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "926",
    "original": "In a school there are 458 more girls than boys. If there are 692 girls. How many pupils are there in that school?",
    "variants": {
      "II": "In a school there are 458 more girls than boys. If there are 692 girls. Co-educational schools are the most common school type in many countries around the world. How many pupils are there in that school?",
      "SR": "If there are 692 girls. In a school there are 458 more girls than boys. How many pupils are there in that school?",
      "PP": "A school has 692 girls, and the number of girls exceeds the number of boys by 458. What is the total pupil count?",
      "EC": "A school enrolment problem from a maths homework sheet reads as follows. In a school there are 458 more girls than boys. If there are 692 girls. How many pupils are there in that school?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000013", "source_index": 13, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "255",
    "original": "After resting they decided to go for a swim. The depth of the water is 15 times Dean's height. Dean is 4 feet taller than Ron. If Ron stands at 13 feet. How deep was the water?",
    "variants": {
      "II": "After resting they decided to go for a swim. The depth of the water is 15 times Dean's height. Dean is 4 feet taller than Ron. If Ron stands at 13 feet. Open water swimming requires awareness of depth and current conditions. How deep was the water?",
      "SR": "The depth of the water is 15 times Dean's height. Dean is 4 feet taller than Ron. After resting they decided to go for a swim. If Ron stands at 13 feet. How deep was the water?",
      "PP": "Dean is 4 feet taller than Ron, who is 13 feet tall. The water they swam in has a depth equal to 15 times Dean's height. How deep is the water?",
      "EC": "A multi-step multiplication word problem from an outdoor education maths class reads as follows. After resting they decided to go for a swim. The depth of the water is 15 times Dean's height. Dean is 4 feet taller than Ron. If Ron stands at 13 feet. How deep was the water?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000014", "source_index": 14, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "10",
    "original": "6 birds were sitting on the fence. 4 more birds and 8 more storks came to join them.. How many birds are sitting on the fence?",
    "variants": {
      "II": "6 birds were sitting on the fence. 4 more birds and 8 more storks came to join them. Fences and power lines are favourite perching spots for many species of birds. How many birds are sitting on the fence?",
      "SR": "4 more birds and 8 more storks came to join them. 6 birds were sitting on the fence. How many birds are sitting on the fence?",
      "PP": "There were 6 birds on a fence when 4 more birds and 8 storks arrived. How many birds are now on the fence?",
      "EC": "A selective-addition maths problem from an elementary classroom worksheet reads as follows. 6 birds were sitting on the fence. 4 more birds and 8 more storks came to join them.. How many birds are sitting on the fence?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000015", "source_index": 15, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "16",
    "original": "Marco and his dad went strawberry picking. Together they collected strawberries that weighed 36 pounds. On the way back Marco ' dad lost 8 pounds of strawberries. Marco's strawberries now weighed 12 pounds.. How much did his dad's strawberries weigh now?",
    "variants": {
      "II": "Marco and his dad went strawberry picking. Together they collected strawberries that weighed 36 pounds. On the way back Marco ' dad lost 8 pounds of strawberries. Marco's strawberries now weighed 12 pounds. Strawberry picking is a popular family activity at farm parks during the summer season. How much did his dad's strawberries weigh now?",
      "SR": "Together they collected strawberries that weighed 36 pounds. On the way back Marco ' dad lost 8 pounds of strawberries. Marco's strawberries now weighed 12 pounds. Marco and his dad went strawberry picking. How much did his dad's strawberries weigh now?",
      "PP": "Marco and his dad picked a combined 36 pounds of strawberries. On the way home, Dad accidentally lost 8 pounds of his share, while Marco's portion remained at 12 pounds. How many pounds of strawberries does Dad have now?",
      "EC": "A multi-step subtraction problem from a fruit-picking scenario reads as follows. Marco and his dad went strawberry picking. Together they collected strawberries that weighed 36 pounds. On the way back Marco ' dad lost 8 pounds of strawberries. Marco's strawberries now weighed 12 pounds.. How much did his dad's strawberries weigh now?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000016", "source_index": 16, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "469",
    "original": "In a school there are 697 girls and the rest are boys. If there are 228 more girls than boys. How many boys are there in that school?",
    "variants": {
      "II": "In a school there are 697 girls and the rest are boys. If there are 228 more girls than boys. Gender-balanced enrolment is a goal that many school systems actively pursue. How many boys are there in that school?",
      "SR": "If there are 228 more girls than boys. In a school there are 697 girls and the rest are boys. How many boys are there in that school?",
      "PP": "A school's 697 girls outnumber its boys by 228. How many boys attend the school?",
      "EC": "An arithmetic difference problem from a school census worksheet reads as follows. In a school there are 697 girls and the rest are boys. If there are 228 more girls than boys. How many boys are there in that school?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000017", "source_index": 17, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "1414",
    "original": "In a school there are 732 girls and 761 boys. 682 more girls and 8 more boys joined the school.. How many girls are there in the school now?",
    "variants": {
      "II": "In a school there are 732 girls and 761 boys. 682 more girls and 8 more boys joined the school. Schools in rapidly growing communities often see large mid-year enrolment increases. How many girls are there in the school now?",
      "SR": "682 more girls and 8 more boys joined the school. In a school there are 732 girls and 761 boys. How many girls are there in the school now?",
      "PP": "A school originally enrolled 732 girls and 761 boys. An intake of 682 additional girls and 8 more boys then joined. What is the new total number of girls?",
      "EC": "A selective addition problem from a school enrolment maths exercise reads as follows. In a school there are 732 girls and 761 boys. 682 more girls and 8 more boys joined the school.. How many girls are there in the school now?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000018", "source_index": 18, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "27",
    "original": "Danny collects bottle caps and wrappers. He found 22 bottle caps and 30 wrappers at the park. Now he has 17 bottle caps and 57 wrappers in his collection.. How many wrappers did danny have at first?",
    "variants": {
      "II": "Danny collects bottle caps and wrappers. He found 22 bottle caps and 30 wrappers at the park. Now he has 17 bottle caps and 57 wrappers in his collection. Collecting small everyday objects like bottle caps is a hobby that encourages organisation and categorisation skills. How many wrappers did danny have at first?",
      "SR": "He found 22 bottle caps and 30 wrappers at the park. Now he has 17 bottle caps and 57 wrappers in his collection. Danny collects bottle caps and wrappers. How many wrappers did danny have at first?",
      "PP": "Danny is a collector of bottle caps and wrappers. After finding 22 bottle caps and 30 wrappers in the park, he now has 17 bottle caps and 57 wrappers altogether. How many wrappers were already in his collection before the park visit?",
      "EC": "A reverse subtraction problem from a hobby-themed maths worksheet reads as follows. Danny collects bottle caps and wrappers. He found 22 bottle caps and 30 wrappers at the park. Now he has 17 bottle caps and 57 wrappers in his collection.. How many wrappers did danny have at first?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000019", "source_index": 19, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "66",
    "original": "Paul got a box of 457 erasers and 617 crayons for his birthday. At the end of the school year he only had 523 crayons left while not having lost a single eraser.. How many more crayons than erasers did he have left?",
    "variants": {
      "II": "Paul got a box of 457 erasers and 617 crayons for his birthday. At the end of the school year he only had 523 crayons left while not having lost a single eraser. School supplies are popular birthday gifts for children starting a new academic year. How many more crayons than erasers did he have left?",
      "SR": "At the end of the school year he only had 523 crayons left while not having lost a single eraser. Paul got a box of 457 erasers and 617 crayons for his birthday. How many more crayons than erasers did he have left?",
      "PP": "For his birthday Paul received 457 erasers and 617 crayons. By the time the school year ended, he had used some crayons and had 523 left, while all 457 erasers were still intact. By how many did the remaining crayons outnumber the erasers?",
      "EC": "A comparison maths problem from a back-to-school exercise reads as follows. Paul got a box of 457 erasers and 617 crayons for his birthday. At the end of the school year he only had 523 crayons left while not having lost a single eraser.. How many more crayons than erasers did he have left?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000020", "source_index": 20, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "186",
    "original": "Baker made 121 cakes. He sold 105 of them and bought 170 new cakes.. How many cakes does baker still have?",
    "variants": {
      "II": "Baker made 121 cakes. He sold 105 of them and bought 170 new cakes. Artisan bakeries often produce fresh batches daily to meet customer demand. How many cakes does baker still have?",
      "SR": "He sold 105 of them and bought 170 new cakes. Baker made 121 cakes. How many cakes does baker still have?",
      "PP": "A baker started with 121 cakes, sold 105, and then purchased an additional 170. How many cakes does he have now?",
      "EC": "A multi-step addition and subtraction problem from a bakery scenario reads as follows. Baker made 121 cakes. He sold 105 of them and bought 170 new cakes.. How many cakes does baker still have?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000021", "source_index": 21, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "20",
    "original": "An industrial machine worked for 5 minutes. It can make 4 shirts a minute.. How many shirts did machine make?",
    "variants": {
      "II": "An industrial machine worked for 5 minutes. It can make 4 shirts a minute. Industrial textile machinery can produce hundreds of garments in a single working hour. How many shirts did machine make?",
      "SR": "It can make 4 shirts a minute. An industrial machine worked for 5 minutes. How many shirts did machine make?",
      "PP": "A shirt-making machine runs at a rate of 4 shirts per minute. If it operated for 5 minutes, how many shirts were produced in total?",
      "EC": "A multiplication problem from a manufacturing scenario reads as follows. An industrial machine worked for 5 minutes. It can make 4 shirts a minute.. How many shirts did machine make?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000022", "source_index": 22, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "10",
    "original": "The bananas in Philip's collection are organized into groups of size 18. If there are a total of 180 bananas in Philip's banana collection. How many groups are there?",
    "variants": {
      "II": "The bananas in Philip's collection are organized into groups of size 18. If there are a total of 180 bananas in Philip's banana collection. Bananas are one of the most widely consumed fruits in the world and are grown commercially in tropical regions. How many groups are there?",
      "SR": "If there are a total of 180 bananas in Philip's banana collection. The bananas in Philip's collection are organized into groups of size 18. How many groups are there?",
      "PP": "Philip has 180 bananas arranged into equal groups of 18. How many groups does he have?",
      "EC": "A division word problem from an elementary maths lesson reads as follows. The bananas in Philip's collection are organized into groups of size 18. If there are a total of 180 bananas in Philip's banana collection. How many groups are there?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000023", "source_index": 23, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "1",
    "original": "There were some birds sitting on the fence. 4 more birds came to join them. If there are a total of 5 birds on the fence now. How many birds had been sitting on the fence at the start?",
    "variants": {
      "II": "There were some birds sitting on the fence. 4 more birds came to join them. If there are a total of 5 birds on the fence now. Birds often gather on fences and wires as convenient vantage points for spotting food. How many birds had been sitting on the fence at the start?",
      "SR": "4 more birds came to join them. If there are a total of 5 birds on the fence now. There were some birds sitting on the fence. How many birds had been sitting on the fence at the start?",
      "PP": "Some birds were perched on a fence. After 4 more flew over to join them, the total on the fence reached 5. How many birds were there to begin with?",
      "EC": "A missing-addend problem from a year-one maths lesson reads as follows. There were some birds sitting on the fence. 4 more birds came to join them. If there are a total of 5 birds on the fence now. How many birds had been sitting on the fence at the start?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000024", "source_index": 24, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "1",
    "original": "Jerry had 3 action figures on a shelf in his room. Later he added 4 more action figures to the shelf and removed some of the old ones. If there are 6 action figures on his shelf now. How many action figures did he remove from the shelf?",
    "variants": {
      "II": "Jerry had 3 action figures on a shelf in his room. Later he added 4 more action figures to the shelf and removed some of the old ones. If there are 6 action figures on his shelf now. Children often rearrange their toy collections regularly to make room for new additions. How many action figures did he remove from the shelf?",
      "SR": "Later he added 4 more action figures to the shelf and removed some of the old ones. If there are 6 action figures on his shelf now. Jerry had 3 action figures on a shelf in his room. How many action figures did he remove from the shelf?",
      "PP": "Jerry's shelf originally held 3 action figures. He placed 4 more on it but also took some away, leaving 6 figures in total. How many did he remove?",
      "EC": "A reverse-operation problem from a toy-themed maths worksheet reads as follows. Jerry had 3 action figures on a shelf in his room. Later he added 4 more action figures to the shelf and removed some of the old ones. If there are 6 action figures on his shelf now. How many action figures did he remove from the shelf?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
]

if __name__ == "__main__":
    out = ROOT / "data" / "processed" / "hq_part5_svamp_0_24.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(RECORDS, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(RECORDS)} records -> {out}")
