"""SVAMP records 25-49."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

RECORDS = [
  {
    "id": "svamp_main_all_00000025", "source_index": 25, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "60",
    "original": "Danny collects bottle caps and wrappers. He found 65 wrappers and 5 bottle caps at the park. Now he has 31 bottle caps and 9 wrappers in his collection.. How many more wrappers than bottle caps did danny find at the park?",
    "variants": {
      "II": "Danny collects bottle caps and wrappers. He found 65 wrappers and 5 bottle caps at the park. Now he has 31 bottle caps and 9 wrappers in his collection. Park clean-up events sometimes yield surprising numbers of discarded bottle caps and wrappers. How many more wrappers than bottle caps did danny find at the park?",
      "SR": "He found 65 wrappers and 5 bottle caps at the park. Now he has 31 bottle caps and 9 wrappers in his collection. Danny collects bottle caps and wrappers. How many more wrappers than bottle caps did danny find at the park?",
      "PP": "At the park, Danny picked up 65 wrappers and 5 bottle caps for his collection. His collection now totals 31 bottle caps and 9 wrappers. By how many did the wrappers he found outnumber the bottle caps he found?",
      "EC": "A comparison subtraction problem from a collecting hobby worksheet reads as follows. Danny collects bottle caps and wrappers. He found 65 wrappers and 5 bottle caps at the park. Now he has 31 bottle caps and 9 wrappers in his collection.. How many more wrappers than bottle caps did danny find at the park?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000026", "source_index": 26, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "488",
    "original": "Because of the decision Sofia asked the students to suggest specific types of food from a total of 66 choices. If 450 students suggested adding mashed potatoes 38 suggested adding bacon to the menu and the rest did not participate. How many students participated in the suggestion of new food items?",
    "variants": {
      "II": "Because of the decision Sofia asked the students to suggest specific types of food from a total of 66 choices. If 450 students suggested adding mashed potatoes 38 suggested adding bacon to the menu and the rest did not participate. Student councils regularly hold votes on cafeteria menu improvements. How many students participated in the suggestion of new food items?",
      "SR": "If 450 students suggested adding mashed potatoes 38 suggested adding bacon to the menu and the rest did not participate. Because of the decision Sofia asked the students to suggest specific types of food from a total of 66 choices. How many students participated in the suggestion of new food items?",
      "PP": "Sofia invited students to vote on new cafeteria foods from 66 options. Of those who responded, 450 voted for mashed potatoes and 38 voted for bacon, while the remaining students did not take part. How many students cast a vote in total?",
      "EC": "A student council maths problem from a school decision-making scenario reads as follows. Because of the decision Sofia asked the students to suggest specific types of food from a total of 66 choices. If 450 students suggested adding mashed potatoes 38 suggested adding bacon to the menu and the rest did not participate. How many students participated in the suggestion of new food items?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000027", "source_index": 27, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "1",
    "original": "Matthew gave equal numbers of crackers and cakes to his 28 friends. If he had 13 crackers and 15 cakes initially. How many crackers and cakes did each person eat?",
    "variants": {
      "II": "Matthew gave equal numbers of crackers and cakes to his 28 friends. If he had 13 crackers and 15 cakes initially. Sharing snacks equally among a group is a practical application of division. How many crackers and cakes did each person eat?",
      "SR": "If he had 13 crackers and 15 cakes initially. Matthew gave equal numbers of crackers and cakes to his 28 friends. How many crackers and cakes did each person eat?",
      "PP": "Matthew had 13 crackers and 15 cakes in total. He divided them equally among his 28 friends. How many treats did each friend receive?",
      "EC": "A division-with-sharing problem from a party planning maths exercise reads as follows. Matthew gave equal numbers of crackers and cakes to his 28 friends. If he had 13 crackers and 15 cakes initially. How many crackers and cakes did each person eat?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000028", "source_index": 28, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "89",
    "original": "A grocery store had 49 bottles of regular soda, 40 bottles of diet soda and 6 bottles of lite soda.. How many bottles of regular soda and diet soda did they have altogether?",
    "variants": {
      "II": "A grocery store had 49 bottles of regular soda, 40 bottles of diet soda and 6 bottles of lite soda. Supermarkets typically stock multiple varieties of soft drinks to cater to different dietary preferences. How many bottles of regular soda and diet soda did they have altogether?",
      "SR": "SINGLE_SENTENCE",
      "PP": "In a grocery store's drinks aisle there were 49 bottles of regular soda, 40 of diet soda, and 6 of lite soda. What is the combined count of regular and diet soda bottles?",
      "EC": "A selective addition problem from a retail maths worksheet reads as follows. A grocery store had 49 bottles of regular soda, 40 bottles of diet soda and 6 bottles of lite soda.. How many bottles of regular soda and diet soda did they have altogether?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000029", "source_index": 29, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "2",
    "original": "Dan has $ 3. He bought 2 candy bar for $ 4, each one costing the same amount of money.. How much did each candy bar cost?",
    "variants": {
      "II": "Dan has $ 3. He bought 2 candy bar for $ 4, each one costing the same amount of money. Candy bars are among the most common confectionery items sold at convenience stores. How much did each candy bar cost?",
      "SR": "He bought 2 candy bar for $ 4, each one costing the same amount of money. Dan has $ 3. How much did each candy bar cost?",
      "PP": "Dan purchased 2 identically priced candy bars for a combined total of $ 4. What was the price of each individual candy bar?",
      "EC": "A basic division problem about equal sharing of cost reads as follows. Dan has $ 3. He bought 2 candy bar for $ 4, each one costing the same amount of money.. How much did each candy bar cost?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000030", "source_index": 30, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "5",
    "original": "Tiffany was collecting cans for recycling. On monday she had 7 bags of cans. The next day she found 12 more bags worth of cans.. How many more bags did she find on the next day than she had on monday?",
    "variants": {
      "II": "Tiffany was collecting cans for recycling. On monday she had 7 bags of cans. The next day she found 12 more bags worth of cans. Aluminium can recycling conserves a significant amount of energy compared to producing new cans from raw materials. How many more bags did she find on the next day than she had on monday?",
      "SR": "On monday she had 7 bags of cans. The next day she found 12 more bags worth of cans. Tiffany was collecting cans for recycling. How many more bags did she find on the next day than she had on monday?",
      "PP": "Tiffany collects cans for recycling. She bagged 7 bags' worth on Monday and 12 on Tuesday. How many more bags did Tuesday yield compared to Monday?",
      "EC": "A comparison subtraction problem from an environmental maths exercise reads as follows. Tiffany was collecting cans for recycling. On monday she had 7 bags of cans. The next day she found 12 more bags worth of cans.. How many more bags did she find on the next day than she had on monday?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000031", "source_index": 31, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "2",
    "original": "There were 15 roses and 62 orchids in the vase. Jessica cut some more roses and orchids from her flower garden. There are now 17 roses and 96 orchids in the vase.. How many roses did she cut?",
    "variants": {
      "II": "There were 15 roses and 62 orchids in the vase. Jessica cut some more roses and orchids from her flower garden. There are now 17 roses and 96 orchids in the vase. Home gardeners often cultivate roses and orchids together as they both thrive in similar light conditions. How many roses did she cut?",
      "SR": "Jessica cut some more roses and orchids from her flower garden. There were 15 roses and 62 orchids in the vase. There are now 17 roses and 96 orchids in the vase. How many roses did she cut?",
      "PP": "A vase originally contained 15 roses and 62 orchids. After Jessica snipped some from her garden, the vase now holds 17 roses and 96 orchids. How many roses did she cut?",
      "EC": "A selective addition problem from a gardening maths exercise reads as follows. There were 15 roses and 62 orchids in the vase. Jessica cut some more roses and orchids from her flower garden. There are now 17 roses and 96 orchids in the vase.. How many roses did she cut?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000032", "source_index": 32, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "1",
    "original": "There are some baskets of peaches. Each basket has 4 red peaches and 3 green peaches. If there are a total of 7 peaches in all baskets. How many baskets of peaches are there?",
    "variants": {
      "II": "There are some baskets of peaches. Each basket has 4 red peaches and 3 green peaches. If there are a total of 7 peaches in all baskets. Peaches are a stone fruit that ripen in summer and are commonly sold at farmers markets. How many baskets of peaches are there?",
      "SR": "Each basket has 4 red peaches and 3 green peaches. If there are a total of 7 peaches in all baskets. There are some baskets of peaches. How many baskets of peaches are there?",
      "PP": "Each basket of peaches contains 4 red peaches and 3 green peaches. The total number of peaches across all baskets is 7. How many baskets are there?",
      "EC": "A division problem from a fruit-market maths worksheet reads as follows. There are some baskets of peaches. Each basket has 4 red peaches and 3 green peaches. If there are a total of 7 peaches in all baskets. How many baskets of peaches are there?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000033", "source_index": 33, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "63",
    "original": "There were 78 dollars in Olivia's wallet. She spent 15 dollars at a supermarket.. How much money does she have left?",
    "variants": {
      "II": "There were 78 dollars in Olivia's wallet. She spent 15 dollars at a supermarket. Supermarkets are the most common destination for everyday grocery shopping in most countries. How much money does she have left?",
      "SR": "She spent 15 dollars at a supermarket. There were 78 dollars in Olivia's wallet. How much money does she have left?",
      "PP": "Olivia had 78 dollars with her. After purchasing groceries for 15 dollars, how much money remained?",
      "EC": "A basic subtraction problem from a spending scenario reads as follows. There were 78 dollars in Olivia's wallet. She spent 15 dollars at a supermarket.. How much money does she have left?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000034", "source_index": 34, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "1",
    "original": "Jack received 6 emails in the morning, 3 emails in the afternoon and some more in the evening. If he received a total of 10 emails in the day. How many emails did Jack receive in the afternoon?",
    "variants": {
      "II": "Jack received 6 emails in the morning, 3 emails in the afternoon and some more in the evening. If he received a total of 10 emails in the day. Email is the most widely used form of written digital communication in professional settings. How many emails did Jack receive in the afternoon?",
      "SR": "If he received a total of 10 emails in the day. Jack received 6 emails in the morning, 3 emails in the afternoon and some more in the evening. How many emails did Jack receive in the afternoon?",
      "PP": "Throughout the day Jack received emails: 6 in the morning, 3 in the afternoon, and some more in the evening. His total for the day was 10. How many did he receive in the evening?",
      "EC": "A missing-value word problem from a daily routine maths exercise reads as follows. Jack received 6 emails in the morning, 3 emails in the afternoon and some more in the evening. If he received a total of 10 emails in the day. How many emails did Jack receive in the afternoon?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000035", "source_index": 35, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "1",
    "original": "Dan has $ 4. He bought a candy bar for $ 8. Then his friend have him $ 5. How much money is left?",
    "variants": {
      "II": "Dan has $ 4. He bought a candy bar for $ 8. Then his friend have him $ 5. Borrowing money from friends is a common informal transaction among children and teenagers. How much money is left?",
      "SR": "He bought a candy bar for $ 8. Then his friend have him $ 5. Dan has $ 4. How much money is left?",
      "PP": "Dan started with $ 4 and spent $ 8 on a candy bar, going into debt. His friend then gave him $ 5. How much money does he have now?",
      "EC": "A multi-step money problem involving debt reads as follows. Dan has $ 4. He bought a candy bar for $ 8. Then his friend have him $ 5. How much money is left?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000036", "source_index": 36, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "949",
    "original": "After eating a hearty meal they went to see the Buckingham palace. There, Rachel learned that 703 visitors came to the Buckingham palace on the previous day. If there were 246 visitors on that day. How many visited the Buckingham palace within 25 days?",
    "variants": {
      "II": "After eating a hearty meal they went to see the Buckingham palace. There, Rachel learned that 703 visitors came to the Buckingham palace on the previous day. If there were 246 visitors on that day. Buckingham Palace is one of the most visited landmarks in the United Kingdom. How many visited the Buckingham palace within 25 days?",
      "SR": "There, Rachel learned that 703 visitors came to the Buckingham palace on the previous day. If there were 246 visitors on that day. After eating a hearty meal they went to see the Buckingham palace. How many visited the Buckingham palace within 25 days?",
      "PP": "During a visit to Buckingham Palace, Rachel discovered that 703 people had visited the day before, and there were 246 visitors that same day. How many people visited across those 25 days in total?",
      "EC": "A tourism maths problem about visitor counts reads as follows. After eating a hearty meal they went to see the Buckingham palace. There, Rachel learned that 703 visitors came to the Buckingham palace on the previous day. If there were 246 visitors on that day. How many visited the Buckingham palace within 25 days?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000037", "source_index": 37, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "2",
    "original": "For Gwen's birthday she received 5 dollars from her dad. Her mom gave her 7 more dollars. If she spent 4 dollars.. How much more money did she receive from her mom than she did from her dad?",
    "variants": {
      "II": "For Gwen's birthday she received 5 dollars from her dad. Her mom gave her 7 more dollars. If she spent 4 dollars. Receiving money as a birthday gift gives children a practical introduction to saving and spending decisions. How much more money did she receive from her mom than she did from her dad?",
      "SR": "Her mom gave her 7 more dollars. For Gwen's birthday she received 5 dollars from her dad. If she spent 4 dollars.. How much more money did she receive from her mom than she did from her dad?",
      "PP": "On her birthday, Gwen's dad gave her 5 dollars and her mom gave her 7 dollars. She also spent 4 dollars. How much more did she get from her mom than from her dad?",
      "EC": "A comparison problem about birthday money reads as follows. For Gwen's birthday she received 5 dollars from her dad. Her mom gave her 7 more dollars. If she spent 4 dollars.. How much more money did she receive from her mom than she did from her dad?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000038", "source_index": 38, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "2",
    "original": "There are 142 bananas and 356 oranges in Philip's collection. If the bananas are organized into 47 groups and oranges are organized into 178 groups. How big is each group of oranges?",
    "variants": {
      "II": "There are 142 bananas and 356 oranges in Philip's collection. If the bananas are organized into 47 groups and oranges are organized into 178 groups. Organising fruits into groups is a common task in markets and grocery distribution centres. How big is each group of oranges?",
      "SR": "If the bananas are organized into 47 groups and oranges are organized into 178 groups. There are 142 bananas and 356 oranges in Philip's collection. How big is each group of oranges?",
      "PP": "Philip's fruit collection has 142 bananas split into 47 groups and 356 oranges split into 178 groups. What is the size of each orange group?",
      "EC": "A selective division problem from a sorting and grouping maths worksheet reads as follows. There are 142 bananas and 356 oranges in Philip's collection. If the bananas are organized into 47 groups and oranges are organized into 178 groups. How big is each group of oranges?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000039", "source_index": 39, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "3",
    "original": "There are 8 different books and 5 different movies in the ' crazy silly school ' series. If you read 19 of the movies and watched 16 of the books. How many more movies than books have you read?",
    "variants": {
      "II": "There are 8 different books and 5 different movies in the ' crazy silly school ' series. If you read 19 of the movies and watched 16 of the books. Book and film adaptations of popular series are among the most purchased items in children's media. How many more movies than books have you read?",
      "SR": "If you read 19 of the movies and watched 16 of the books. There are 8 different books and 5 different movies in the ' crazy silly school ' series. How many more movies than books have you read?",
      "PP": "The 'crazy silly school' series includes 8 books and 5 movies. You have read 19 movies and watched 16 books. How many more movies than books have you gone through?",
      "EC": "A comparison problem from a reading and media tracking exercise reads as follows. There are 8 different books and 5 different movies in the ' crazy silly school ' series. If you read 19 of the movies and watched 16 of the books. How many more movies than books have you read?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000040", "source_index": 40, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "10",
    "original": "Mary is baking a cake. The recipe calls for 12 cups of flour and 5 cups of sugar. She already put in some cups of flour. If she still needs 2 more cups of flour. How many cups of flour did she put in?",
    "variants": {
      "II": "Mary is baking a cake. The recipe calls for 12 cups of flour and 5 cups of sugar. She already put in some cups of flour. If she still needs 2 more cups of flour. Measuring ingredients accurately is critical to achieving the correct texture in baked goods. How many cups of flour did she put in?",
      "SR": "The recipe calls for 12 cups of flour and 5 cups of sugar. She already put in some cups of flour. Mary is baking a cake. If she still needs 2 more cups of flour. How many cups of flour did she put in?",
      "PP": "A cake recipe requires 12 cups of flour and 5 cups of sugar. Mary has already added some flour and only needs 2 more cups to reach the required amount. How many cups of flour has she added so far?",
      "EC": "A reverse subtraction problem from a baking scenario reads as follows. Mary is baking a cake. The recipe calls for 12 cups of flour and 5 cups of sugar. She already put in some cups of flour. If she still needs 2 more cups of flour. How many cups of flour did she put in?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000041", "source_index": 41, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "4",
    "original": "Danny collects bottle caps and wrappers. He found 46 wrappers and 50 bottle caps at the park. Now he has 21 bottle caps and 52 wrappers in his collection.. How many more bottle caps than wrappers did danny find at the park?",
    "variants": {
      "II": "Danny collects bottle caps and wrappers. He found 46 wrappers and 50 bottle caps at the park. Now he has 21 bottle caps and 52 wrappers in his collection. Many collectors keep detailed logs of where and when they found each item in their collection. How many more bottle caps than wrappers did danny find at the park?",
      "SR": "He found 46 wrappers and 50 bottle caps at the park. Now he has 21 bottle caps and 52 wrappers in his collection. Danny collects bottle caps and wrappers. How many more bottle caps than wrappers did danny find at the park?",
      "PP": "At the park, Danny collected 50 bottle caps and 46 wrappers. His current totals are 21 bottle caps and 52 wrappers. By how many did the bottle caps he found exceed the wrappers he found?",
      "EC": "A comparison subtraction problem from a collecting maths exercise reads as follows. Danny collects bottle caps and wrappers. He found 46 wrappers and 50 bottle caps at the park. Now he has 21 bottle caps and 52 wrappers in his collection.. How many more bottle caps than wrappers did danny find at the park?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000042", "source_index": 42, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "8142",
    "original": "Luke played 177 rounds of a trivia game. If he gained 46 points in each round. How many points did he score in the game?",
    "variants": {
      "II": "Luke played 177 rounds of a trivia game. If he gained 46 points in each round. Trivia games are popular as a social activity and as a tool for learning new facts. How many points did he score in the game?",
      "SR": "If he gained 46 points in each round. Luke played 177 rounds of a trivia game. How many points did he score in the game?",
      "PP": "In a trivia game, Luke completed 177 rounds and earned 46 points per round. What was his final total score?",
      "EC": "A multiplication problem from a games and scoring worksheet reads as follows. Luke played 177 rounds of a trivia game. If he gained 46 points in each round. How many points did he score in the game?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000043", "source_index": 43, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "1",
    "original": "3 birds and 4 storks were sitting on the fence. 2 more birds came to join them.. How many more birds than storks are sitting on the fence?",
    "variants": {
      "II": "3 birds and 4 storks were sitting on the fence. 2 more birds came to join them. Storks are known for their distinctive long legs and are a symbol of good luck in many European cultures. How many more birds than storks are sitting on the fence?",
      "SR": "2 more birds came to join them. 3 birds and 4 storks were sitting on the fence. How many more birds than storks are sitting on the fence?",
      "PP": "Initially 3 birds and 4 storks perched on a fence. When 2 more birds arrived, how many more birds than storks were on the fence?",
      "EC": "A comparison problem from a nature observation maths exercise reads as follows. 3 birds and 4 storks were sitting on the fence. 2 more birds came to join them.. How many more birds than storks are sitting on the fence?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000044", "source_index": 44, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "39",
    "original": "The grasshopper, the frog and the mouse had a jumping contest. The grasshopper jumped 9 inches. The mouse jumped 3 inches lesser than the frog who jumped 33 inches farther than the grasshopper.. How far did the mouse jump?",
    "variants": {
      "II": "The grasshopper, the frog and the mouse had a jumping contest. The grasshopper jumped 9 inches. The mouse jumped 3 inches lesser than the frog who jumped 33 inches farther than the grasshopper. Frogs are among the most accomplished jumpers in the animal kingdom relative to their body size. How far did the mouse jump?",
      "SR": "The grasshopper jumped 9 inches. The mouse jumped 3 inches lesser than the frog who jumped 33 inches farther than the grasshopper. The grasshopper, the frog and the mouse had a jumping contest. How far did the mouse jump?",
      "PP": "In a jumping competition among three animals, the grasshopper leaped 9 inches. The frog went 33 inches farther than the grasshopper, and the mouse jumped 3 inches less than the frog. How far did the mouse jump?",
      "EC": "A multi-step word problem from a fun animals maths worksheet reads as follows. The grasshopper, the frog and the mouse had a jumping contest. The grasshopper jumped 9 inches. The mouse jumped 3 inches lesser than the frog who jumped 33 inches farther than the grasshopper.. How far did the mouse jump?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000045", "source_index": 45, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "32",
    "original": "Zachary did 35 push-ups and 3 crunches in gym class today. David did 58 more push-ups but 87 less crunches than zachary.. How many more push-ups than crunches did Zachary do?",
    "variants": {
      "II": "Zachary did 35 push-ups and 3 crunches in gym class today. David did 58 more push-ups but 87 less crunches than zachary. Physical education classes are an important part of maintaining students' health and fitness. How many more push-ups than crunches did Zachary do?",
      "SR": "David did 58 more push-ups but 87 less crunches than zachary. Zachary did 35 push-ups and 3 crunches in gym class today. How many more push-ups than crunches did Zachary do?",
      "PP": "In today's gym class, Zachary performed 35 push-ups and 3 crunches. David's numbers were 58 more push-ups and 87 fewer crunches than Zachary's. By how many did Zachary's push-up count exceed his crunch count?",
      "EC": "A comparison subtraction problem from a physical education maths activity reads as follows. Zachary did 35 push-ups and 3 crunches in gym class today. David did 58 more push-ups but 87 less crunches than zachary.. How many more push-ups than crunches did Zachary do?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000046", "source_index": 46, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "13",
    "original": "Jack received 4 emails in the morning, 5 emails in the afternoon and 8 emails in the evening.. How many emails did Jack receive in the afternoon and evening?",
    "variants": {
      "II": "Jack received 4 emails in the morning, 5 emails in the afternoon and 8 emails in the evening. The volume of email received tends to be higher during working hours and early evening. How many emails did Jack receive in the afternoon and evening?",
      "SR": "SINGLE_SENTENCE",
      "PP": "Throughout the day, Jack's inbox received 4 emails in the morning, 5 in the afternoon, and 8 in the evening. What is the combined number of emails he received after midday?",
      "EC": "A selective addition problem from a daily routine maths worksheet reads as follows. Jack received 4 emails in the morning, 5 emails in the afternoon and 8 emails in the evening.. How many emails did Jack receive in the afternoon and evening?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000047", "source_index": 47, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "11",
    "original": "Jerry had 7 action figures on a shelf in his room. Later he added some more action figures to the shelf and removed 10 of the old ones. If there are 8 action figures on his shelf now. How many action figures did he add to the shelf?",
    "variants": {
      "II": "Jerry had 7 action figures on a shelf in his room. Later he added some more action figures to the shelf and removed 10 of the old ones. If there are 8 action figures on his shelf now. Collecting and displaying action figures is a hobby that spans multiple generations of fans. How many action figures did he add to the shelf?",
      "SR": "Later he added some more action figures to the shelf and removed 10 of the old ones. If there are 8 action figures on his shelf now. Jerry had 7 action figures on a shelf in his room. How many action figures did he add to the shelf?",
      "PP": "Jerry's shelf started with 7 action figures. He removed 10 and added an unknown number, ending up with 8. How many did he add?",
      "EC": "A reverse operations problem from a toys and collections maths worksheet reads as follows. Jerry had 7 action figures on a shelf in his room. Later he added some more action figures to the shelf and removed 10 of the old ones. If there are 8 action figures on his shelf now. How many action figures did he add to the shelf?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000048", "source_index": 48, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "26",
    "original": "Julia played tag with 12 kids on monday. She played tag with 14 kids on tuesday. She spent a total of 34 hours to play tag on both days.. How many kids did she play with altogether?",
    "variants": {
      "II": "Julia played tag with 12 kids on monday. She played tag with 14 kids on tuesday. She spent a total of 34 hours to play tag on both days. Tag is a classic playground game that encourages physical activity and social interaction among children. How many kids did she play with altogether?",
      "SR": "She played tag with 14 kids on tuesday. Julia played tag with 12 kids on monday. She spent a total of 34 hours to play tag on both days.. How many kids did she play with altogether?",
      "PP": "Over two days, Julia played tag — joining 12 children on Monday and 14 on Tuesday. How many children did she play with across both days?",
      "EC": "An addition problem from a physical activity maths exercise reads as follows. Julia played tag with 12 kids on monday. She played tag with 14 kids on tuesday. She spent a total of 34 hours to play tag on both days.. How many kids did she play with altogether?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
  {
    "id": "svamp_main_all_00000049", "source_index": 49, "dataset": "svamp",
    "generated_by": "claude-sonnet-4-6", "gold_answer": "266",
    "original": "Nell collects cards. She had 309 baseball cards and 356 Ace cards. She gave some of her cards to Jeff and now has 415 baseball cards and Ace cards left.. How many more baseball cards than Ace cards does Nell have?",
    "variants": {
      "II": "Nell collects cards. She had 309 baseball cards and 356 Ace cards. She gave some of her cards to Jeff and now has 415 baseball cards and Ace cards left. Trading card collections can appreciate significantly in value over time if the cards are kept in mint condition. How many more baseball cards than Ace cards does Nell have?",
      "SR": "She had 309 baseball cards and 356 Ace cards. She gave some of her cards to Jeff and now has 415 baseball cards and Ace cards left. Nell collects cards. How many more baseball cards than Ace cards does Nell have?",
      "PP": "Card collector Nell originally owned 309 baseball cards and 356 Ace cards. After giving some to Jeff, her combined total dropped to 415. By how many do her remaining baseball cards outnumber her remaining Ace cards?",
      "EC": "A multi-step problem from a card collecting maths exercise reads as follows. Nell collects cards. She had 309 baseball cards and 356 Ace cards. She gave some of her cards to Jeff and now has 415 baseball cards and Ace cards left.. How many more baseball cards than Ace cards does Nell have?"
    },
    "quality": {"same_answer": True, "same_numbers": True, "issues": [], "passed": True}
  },
]

if __name__ == "__main__":
    out = ROOT / "data" / "processed" / "hq_part6_svamp_25_49.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(RECORDS, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(RECORDS)} records -> {out}")
