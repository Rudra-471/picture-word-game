"""Source of truth for the 300-word list (from Kiddymaitri_300_Word_List.docx).

Each row: (number, word, emoji or None, wikipedia title for a photo or None).
A word with an emoji uses it as its picture; a word without one gets a photo
downloaded by fetch_images.py. Your own art in assets/images/LS###.(png|jpg|webp)
always wins over both.
"""

LEVELS = {
    1: "Very simple",
    2: "Easy",
    3: "Medium",
    4: "Hard",
}

# level -> category -> rows
DATA = {
1: {
"Animals": [
(1, "Ox", "🐂", None), (2, "Cat", "🐱", None), (3, "Dog", "🐶", None),
(4, "Cow", "🐄", None), (5, "Pig", "🐷", None), (6, "Rat", "🐀", None),
(7, "Fox", "🦊", None), (8, "Bat", "🦇", None), (9, "Ant", "🐜", None),
(10, "Bee", "🐝", None), (11, "Cub", None, "File:Female polar bear (Ursus maritimus) with cub, Svalbard.jpg"), (12, "Pup", "🐶", None),
(13, "Yak", None, "Domestic yak"), (14, "Ram", "🐏", None), (15, "Goat", "🐐", None),
(16, "Fish", "🐟", None), (17, "Frog", "🐸", None), (18, "Bear", "🐻", None),
(19, "Lion", "🦁", None), (20, "Deer", "🦌", None), (21, "Crab", "🦀", None),
(22, "Lamb", "🐑", None), (23, "Calf", None, "File:Kuh Kalb Weide Cow Calf Pasture.jpg"), (24, "Worm", "🪱", None),
(25, "Pony", "🐴", None), (26, "Bull", "🐂", None),
],
"Birds": [
(27, "Hen", "🐔", None), (28, "Owl", "🦉", None), (29, "Duck", "🦆", None),
(30, "Crow", None, "House crow"), (31, "Dove", "🕊️", None), (32, "Swan", "🦢", None),
(33, "Chick", "🐤", None),
],
"Vegetables": [
(34, "Pea", None, "Pea"), (35, "Yam", None, "Yam (vegetable)"), (36, "Corn", "🌽", None),
(37, "Bean", "🫘", None), (38, "Beet", None, "Beetroot"), (39, "Okra", None, "Okra"),
],
"Fruits": [
(40, "Fig", None, "File:Cut Fig 01.jpg"), (41, "Plum", None, "Plum"), (42, "Pear", "🍐", None),
(43, "Lime", None, "Key lime"), (44, "Kiwi", "🥝", None), (45, "Date", None, "Date palm"),
(46, "Apple", "🍎", None), (47, "Mango", "🥭", None),
],
"Flowers": [
(48, "Rose", "🌹", None), (49, "Lily", None, "Lilium"), (50, "Lotus", "🪷", None),
],
},
2: {
"Animals": [
(51, "Seal", "🦭", None), (52, "Mole", None, "European mole"), (53, "Wolf", "🐺", None),
(54, "Hare", "🐇", None), (55, "Fawn", "🦌", None), (56, "Moth", None, "Moth"),
(57, "Snail", "🐌", None), (58, "Tiger", "🐯", None), (59, "Zebra", "🦓", None),
(60, "Horse", "🐎", None), (61, "Panda", "🐼", None), (62, "Sheep", "🐑", None),
(63, "Snake", "🐍", None), (64, "Camel", "🐫", None), (65, "Mouse", "🐭", None),
(66, "Whale", "🐋", None), (67, "Shark", "🦈", None), (68, "Hippo", "🦛", None),
(69, "Rhino", "🦏", None), (70, "Koala", "🐨", None), (71, "Otter", "🦦", None),
(72, "Monkey", "🐒", None), (73, "Rabbit", "🐰", None), (74, "Donkey", None, "Donkey"),
(75, "Kitten", None, "Kitten"), (76, "Turtle", "🐢", None), (77, "Beetle", "🪲", None),
(78, "Lizard", "🦎", None), (79, "Spider", "🕷️", None),
],
"Birds": [
(80, "Emu", None, "Emu"), (81, "Myna", None, "Common myna"), (82, "Kite", None, "Black kite"),
(83, "Hawk", None, "Red-tailed hawk"), (84, "Gull", None, "Gull"), (85, "Koel", None, "Asian koel"),
(86, "Robin", None, "European robin"), (87, "Eagle", "🦅", None), (88, "Goose", None, "Greylag goose"),
(89, "Crane", None, "Sarus crane"), (90, "Heron", None, "Grey heron"), (91, "Stork", None, "White stork"),
(92, "Parrot", "🦜", None), (93, "Pigeon", None, "Rock dove"), (94, "Turkey", "🦃", None),
(95, "Sparrow", None, "House sparrow"), (96, "Peacock", "🦚", None),
],
"Vegetables": [
(97, "Leek", None, "Leek"), (98, "Kale", None, "Kale"), (99, "Taro", None, "File:Taro Root.jpg"),
(100, "Onion", "🧅", None), (101, "Chilli", "🌶️", None), (102, "Carrot", "🥕", None),
(103, "Tomato", "🍅", None), (104, "Potato", "🥔", None), (105, "Garlic", "🧄", None),
(106, "Ginger", None, "File:Ginger rhizome.jpg"), (107, "Radish", None, "Radish"), (108, "Turnip", None, "Turnip"),
],
"Fruits": [
(109, "Amla", None, "Phyllanthus emblica"), (110, "Grape", "🍇", None), (111, "Peach", "🍑", None),
(112, "Melon", "🍈", None), (113, "Lemon", "🍋", None), (114, "Guava", None, "Guava"),
(115, "Jamun", None, "File:Jamun Java plum.jpg"), (116, "Olive", "🫒", None), (117, "Orange", "🍊", None),
(118, "Banana", "🍌", None), (119, "Papaya", None, "File:Papaya half.jpg"), (120, "Cherry", "🍒", None),
],
"Flowers": [
(121, "Iris", None, "Iris (plant)"), (122, "Daisy", "🌼", None), (123, "Tulip", "🌷", None),
(124, "Poppy", None, "Papaver rhoeas"), (125, "Pansy", None, "Pansy"),
],
},
3: {
"Animals": [
(126, "Gecko", None, "Gecko"), (127, "Bison", "🦬", None), (128, "Sloth", "🦥", None),
(129, "Skunk", "🦨", None), (130, "Hyena", None, "Spotted hyena"), (131, "Lemur", None, "Ring-tailed lemur"),
(132, "Squid", "🦑", None), (133, "Beaver", "🦫", None), (134, "Jackal", None, "Golden jackal"),
(135, "Badger", "🦡", None), (136, "Walrus", None, "Walrus"), (137, "Salmon", None, "Atlantic salmon"),
(138, "Lobster", "🦞", None), (139, "Gorilla", "🦍", None), (140, "Giraffe", "🦒", None),
(141, "Dolphin", "🐬", None), (142, "Octopus", "🐙", None), (143, "Leopard", "🐆", None),
(144, "Cheetah", None, "Cheetah"), (145, "Buffalo", "🐃", None), (146, "Hamster", "🐹", None),
(147, "Meerkat", None, "Meerkat"), (148, "Raccoon", "🦝", None), (149, "Elephant", "🐘", None),
],
"Birds": [
(150, "Quail", None, "Common quail"), (151, "Raven", None, "Common raven"), (152, "Egret", None, "Little egret"),
(153, "Finch", None, "House finch"), (154, "Macaw", None, "Scarlet macaw"), (155, "Falcon", None, "Peregrine falcon"),
(156, "Toucan", None, "Toco toucan"), (157, "Puffin", None, "Atlantic puffin"), (158, "Magpie", None, "Eurasian magpie"),
(159, "Cuckoo", None, "Common cuckoo"), (160, "Canary", None, "Domestic canary"), (161, "Hoopoe", None, "Eurasian hoopoe"),
(162, "Rooster", "🐓", None), (163, "Penguin", "🐧", None), (164, "Ostrich", None, "Common ostrich"),
(165, "Pelican", None, "Great white pelican"), (166, "Vulture", None, "Griffon vulture"), (167, "Swallow", None, "Barn swallow"),
(168, "Sunbird", None, "Purple sunbird"), (169, "Duckling", None, "File:Pato bonito.jpg"), (170, "Flamingo", "🦩", None),
],
"Vegetables": [
(171, "Celery", None, "Celery"), (172, "Squash", None, "Butternut squash"), (173, "Pumpkin", None, "Pumpkin"),
(174, "Cabbage", None, "Cabbage"), (175, "Brinjal", "🍆", None), (176, "Spinach", None, "Spinach"),
(177, "Lettuce", "🥬", None), (178, "Parsnip", None, "File:Parsnips on a shelf.jpg"), (179, "Cassava", None, "File:YosriUbiKayu.jpg"),
(180, "Chayote", None, "Chayote"), (181, "Mushroom", "🍄", None), (182, "Capsicum", "🫑", None),
(183, "Broccoli", "🥦", None), (184, "Cucumber", "🥒", None),
],
"Fruits": [
(185, "Litchi", None, "Lychee"), (186, "Sapota", None, "Manilkara zapota"), (187, "Pomelo", None, "Pomelo"),
(188, "Durian", None, "Durian"), (189, "Loquat", None, "Loquat"), (190, "Apricot", None, "Apricot"),
(191, "Coconut", "🥥", None), (192, "Avocado", "🥑", None), (193, "Kumquat", None, "Kumquat"),
(194, "Mulberry", None, "File:Morus alba (white mulberry), fruit, view 2 (SaatPilot).jpg"), (195, "Rambutan", None, "File:Rambutans with seed.jpg"),
],
"Flowers": [
(196, "Aster", None, "Aster amellus"), (197, "Peony", None, "Paeonia lactiflora"), (198, "Zinnia", None, "Zinnia elegans"),
(199, "Dahlia", None, "Dahlia"), (200, "Orchid", None, "Phalaenopsis"), (201, "Crocus", None, "Crocus"),
(202, "Cosmos", None, "Cosmos bipinnatus"), (203, "Jasmine", None, "Jasminum sambac"), (204, "Petunia", None, "Petunia"),
(205, "Gerbera", None, "Gerbera"), (206, "Begonia", None, "File:Begonia-tuberhybride Red.jpg"), (207, "Daffodil", None, "Narcissus pseudonarcissus"),
(208, "Marigold", None, "Tagetes erecta"), (209, "Bluebell", None, "Hyacinthoides non-scripta"), (210, "Hibiscus", "🌺", None),
],
},
4: {
"Animals": [
(211, "Kangaroo", "🦘", None), (212, "Tortoise", None, "Tortoise"), (213, "Squirrel", "🐿️", None),
(214, "Hedgehog", "🦔", None), (215, "Reindeer", None, "Reindeer"), (216, "Starfish", None, "Starfish"),
(217, "Scorpion", "🦂", None), (218, "Mosquito", "🦟", None), (219, "Platypus", None, "Platypus"),
(220, "Chipmunk", None, "Eastern chipmunk"), (221, "Butterfly", "🦋", None), (222, "Crocodile", "🐊", None),
(223, "Porcupine", None, "Indian crested porcupine"), (224, "Jellyfish", None, "Jellyfish"), (225, "Dragonfly", None, "Dragonfly"),
(226, "Chameleon", None, "Chameleon"), (227, "Armadillo", None, "Nine-banded armadillo"), (228, "Polar Bear", "🐻‍❄️", None),
(229, "Chimpanzee", None, "Chimpanzee"), (230, "Grasshopper", "🦗", None), (231, "Caterpillar", "🐛", None),
],
"Birds": [
(232, "Barn Owl", None, "Barn owl"), (233, "Hornbill", None, "Great hornbill"), (234, "Cockatoo", None, "Sulphur-crested cockatoo"),
(235, "Parakeet", None, "Rose-ringed parakeet"), (236, "Lovebird", None, "Rosy-faced lovebird"), (237, "Goldfinch", None, "European goldfinch"),
(238, "Albatross", None, "Albatross"), (239, "Spoonbill", None, "Roseate spoonbill"), (240, "Partridge", None, "Grey partridge"),
(241, "Kingfisher", None, "Common kingfisher"), (242, "Woodpecker", None, "Great spotted woodpecker"), (243, "Weaverbird", None, "Baya weaver"),
(244, "Tailorbird", None, "Common tailorbird"), (245, "Nightingale", None, "Common nightingale"), (246, "Hummingbird", None, "File:20250813 ruby throated hummingbird pleasant valley PD204970.jpg"),
],
"Vegetables": [
(247, "Snow Pea", None, "Snow pea"), (248, "Kohlrabi", None, "Kohlrabi"), (249, "Zucchini", None, "Zucchini"),
(250, "Ash Gourd", None, "File:Benincasa hispida-2-selvapuram-coimbatore-India.jpg"), (251, "Ivy Gourd", None, "Coccinia grandis"), (252, "Baby Corn", None, "Baby corn"),
(253, "Asparagus", None, "File:Asparagus (5661403316).jpg"), (254, "Artichoke", None, "Artichoke"), (255, "Drumstick", None, "File:Moringa oleifera drumstick pods.JPG"),
(256, "Lotus Root", None, "File:Pickled lotus root.jpg"), (257, "Ridge Gourd", None, "Luffa acutangula"), (258, "Snake Gourd", None, "File:Snake gourd (चचेंड़ा ).JPG"),
(259, "Red Cabbage", None, "Red cabbage"), (260, "Cauliflower", None, "Cauliflower"), (261, "Sweet Potato", "🍠", None),
(262, "Bottle Gourd", None, "Calabash"), (263, "Bitter Gourd", None, "File:Bittergourd.jpg"), (264, "Spring Onion", None, "Scallion"),
],
"Fruits": [
(265, "Pineapple", "🍍", None), (266, "Jackfruit", None, "Jackfruit"), (267, "Blueberry", "🫐", None),
(268, "Raspberry", None, "Raspberry"), (269, "Cranberry", None, "Cranberry"), (270, "Tangerine", None, "Tangerine"),
(271, "Persimmon", None, "Persimmon"), (272, "Star Fruit", None, "Carambola"), (273, "Wood Apple", None, "File:Limonia acidissima syn Limonia elephantum or Fernonia limonia (wood-apple) in Talakona forest, AP W IMG 8333.jpg"),
(274, "Watermelon", "🍉", None), (275, "Strawberry", "🍓", None), (276, "Blackberry", None, "Blackberry"),
(277, "Grapefruit", None, "Grapefruit"), (278, "Mangosteen", None, "File:Sweet mangosteen.jpg"), (279, "Breadfruit", None, "Breadfruit"),
(280, "Pomegranate", None, "Pomegranate"), (281, "Dragon Fruit", None, "Pitaya"), (282, "Custard Apple", None, "Sugar-apple"),
(283, "Passion Fruit", None, "Passiflora edulis"),
],
"Flowers": [
(284, "Lavender", None, "File:Lavandula stoechas (French lavender), close-up of a dark purple flower head topped with violet bracts (SaatPilot).jpg"), (285, "Magnolia", None, "Magnolia grandiflora"), (286, "Geranium", None, "Pelargonium"),
(287, "Gardenia", None, "Gardenia jasminoides"), (288, "Camellia", None, "Camellia japonica"), (289, "Hyacinth", None, "Hyacinthus orientalis"),
(290, "Tuberose", None, "Agave amica"), (291, "Sunflower", "🌻", None), (292, "Carnation", None, "Dianthus caryophyllus"),
(293, "Buttercup", None, "File:Meadow buttercup Ranunculus acris (8965232628).jpg"), (294, "Dandelion", None, "File:Taraxacum - Makrofotografie 004 2022 05 01.jpg"), (295, "Water Lily", None, "Nymphaea alba"),
(296, "Hydrangea", None, "Hydrangea macrophylla"), (297, "Gladiolus", None, "Gladiolus"), (298, "Snapdragon", None, "Antirrhinum majus"),
(299, "Periwinkle", None, "Catharanthus roseus"), (300, "Morning Glory", None, "Ipomoea purpurea"),
],
},
}


def rows():
    for level, cats in DATA.items():
        for cat, items in cats.items():
            for num, word, emoji, wiki in items:
                yield {
                    "id": f"LS{num:03d}",
                    "word": word,
                    "level": level,
                    "cat": cat,
                    "emoji": emoji,
                    "wiki": wiki,
                }
