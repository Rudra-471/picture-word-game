"""Prompts used to generate the picture-book illustration for every word (assets/art/LS###.jpg).

    python3 tools/art_prompts.py          # prints id<TAB>prompt for all 300 words

Each subject says exactly what to draw, so ambiguous words (Kite, Bat, Date,
Crane, Seal, Drumstick...) come out as the right thing.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from word_data import rows  # noqa: E402

STYLE = ("children's picture-book illustration, the whole subject shown and centered, "
         "soft flat colours with gentle shading and clean outlines, on a plain light cream background. "
         "No text, no letters, no border, nothing else in the picture.")

# what to draw, when the plain word could be misread or is a regional name
SUBJECT = {
    "Ox": "a strong ox with horns", "Cub": "a baby lion cub", "Pup": "a puppy", "Yak": "a shaggy yak with horns",
    "Ram": "a ram, a male sheep with big curly horns", "Calf": "a baby cow calf", "Bat": "a bat, the flying animal, with wings open",
    "Bull": "a bull with horns", "Worm": "an earthworm", "Pony": "a small pony",
    "Hen": "a hen", "Crow": "a black crow", "Dove": "a white dove", "Chick": "a fluffy yellow baby chick",
    "Pea": "a green pea pod, open, showing the peas", "Yam": "a yam tuber, with one cut slice", "Corn": "a corn cob with green husks",
    "Bean": "a green bean pod", "Beet": "a beetroot with its leaves", "Okra": "two okra (ladyfinger) pods",
    "Fig": "a fig fruit with one cut half beside it", "Plum": "a purple plum", "Lime": "a green lime with a cut half",
    "Kiwi": "a kiwi fruit with a cut half", "Date": "a few brown date fruits", "Lily": "a white lily flower",
    "Lotus": "a pink lotus flower on a lily pad", "Seal": "a seal, the sea animal", "Mole": "a mole, the small digging animal",
    "Hare": "a hare with long ears", "Fawn": "a baby deer fawn with white spots", "Moth": "a moth with brown wings",
    "Whale": "a blue whale", "Hippo": "a hippopotamus", "Rhino": "a rhinoceros", "Beetle": "a beetle insect",
    "Emu": "an emu bird", "Myna": "an Indian myna bird", "Kite": "a kite bird of prey, brown, wings spread",
    "Hawk": "a hawk bird", "Gull": "a seagull", "Koel": "an Asian koel bird, black with red eyes",
    "Robin": "a robin bird with an orange-red chest", "Crane": "a crane bird, tall with long legs and neck",
    "Heron": "a grey heron bird", "Stork": "a white stork bird", "Turkey": "a turkey bird",
    "Peacock": "a peacock with its colourful tail feathers fanned open",
    "Leek": "a leek vegetable", "Kale": "a bunch of curly kale leaves", "Taro": "a taro root (arbi), with one cut",
    "Chilli": "two red chillies", "Ginger": "a ginger root", "Radish": "a white radish (mooli) with leaves", "Turnip": "a turnip with leaves",
    "Amla": "a few amla fruits, the light green Indian gooseberry", "Guava": "a green guava with a pink cut half",
    "Jamun": "a bunch of jamun fruits, the dark purple Indian blackberry", "Olive": "a sprig of green olives",
    "Melon": "a muskmelon with a cut slice", "Papaya": "a papaya with a cut half showing black seeds", "Cherry": "two red cherries",
    "Iris": "a purple iris flower", "Poppy": "a red poppy flower", "Pansy": "a purple and yellow pansy flower",
    "Gecko": "a green gecko lizard", "Bison": "a bison", "Sloth": "a sloth hanging from a branch", "Skunk": "a skunk",
    "Hyena": "a spotted hyena", "Lemur": "a ring-tailed lemur", "Squid": "a squid", "Beaver": "a beaver", "Jackal": "a jackal",
    "Badger": "a badger", "Walrus": "a walrus with tusks", "Salmon": "a salmon fish", "Lobster": "a red lobster",
    "Buffalo": "a water buffalo", "Meerkat": "a meerkat standing up", "Raccoon": "a raccoon",
    "Quail": "a quail bird", "Raven": "a black raven bird", "Egret": "a white egret bird", "Finch": "a small finch bird",
    "Macaw": "a red macaw parrot", "Falcon": "a falcon bird", "Toucan": "a toucan bird with a big orange beak",
    "Puffin": "a puffin bird", "Magpie": "a black and white magpie bird", "Cuckoo": "a cuckoo bird",
    "Canary": "a yellow canary bird", "Hoopoe": "a hoopoe bird with its crest raised", "Rooster": "a rooster",
    "Ostrich": "an ostrich", "Pelican": "a pelican", "Vulture": "a vulture bird", "Swallow": "a swallow bird",
    "Sunbird": "a purple sunbird, a tiny shiny bird", "Duckling": "a fluffy yellow duckling", "Flamingo": "a pink flamingo",
    "Celery": "a bunch of celery", "Squash": "a butternut squash", "Pumpkin": "an orange pumpkin", "Cabbage": "a green cabbage",
    "Brinjal": "a purple brinjal (eggplant)", "Spinach": "a bunch of spinach leaves", "Lettuce": "a head of lettuce",
    "Parsnip": "a parsnip root", "Cassava": "cassava roots, with one cut", "Chayote": "a green chayote squash",
    "Mushroom": "a mushroom", "Capsicum": "a green capsicum (bell pepper)", "Broccoli": "a broccoli head", "Cucumber": "a cucumber",
    "Litchi": "a few litchi fruits, one peeled", "Sapota": "a sapota (chikoo) fruit with a cut half",
    "Pomelo": "a pomelo fruit with a peeled section", "Durian": "a spiky durian fruit", "Loquat": "a few orange loquat fruits",
    "Apricot": "an apricot with a cut half", "Coconut": "a coconut with a cut half", "Avocado": "an avocado with a cut half",
    "Kumquat": "a few small orange kumquats", "Mulberry": "a few dark mulberries", "Rambutan": "a red hairy rambutan fruit, one opened",
    "Aster": "a purple aster flower", "Peony": "a pink peony flower", "Zinnia": "a red zinnia flower", "Dahlia": "a dahlia flower",
    "Orchid": "a purple orchid flower stem", "Crocus": "a purple crocus flower", "Cosmos": "a pink cosmos flower",
    "Jasmine": "a sprig of white jasmine flowers", "Petunia": "a pink petunia flower", "Gerbera": "an orange gerbera daisy",
    "Begonia": "a red begonia flower", "Daffodil": "a yellow daffodil flower", "Marigold": "an orange marigold flower",
    "Bluebell": "a stem of blue bluebell flowers", "Hibiscus": "a red hibiscus flower",
    "Tortoise": "a land tortoise", "Starfish": "an orange starfish", "Scorpion": "a scorpion", "Mosquito": "a mosquito",
    "Platypus": "a platypus", "Chipmunk": "a chipmunk", "Porcupine": "a porcupine with its quills", "Jellyfish": "a jellyfish",
    "Dragonfly": "a dragonfly", "Chameleon": "a chameleon on a branch", "Armadillo": "an armadillo", "Polar Bear": "a polar bear",
    "Chimpanzee": "a chimpanzee", "Grasshopper": "a green grasshopper", "Caterpillar": "a green caterpillar",
    "Barn Owl": "a barn owl with a white heart-shaped face", "Hornbill": "a great hornbill bird with its big yellow beak",
    "Cockatoo": "a white cockatoo with a yellow crest", "Parakeet": "a green parakeet with a red beak",
    "Lovebird": "a lovebird parrot", "Goldfinch": "a goldfinch bird", "Albatross": "an albatross seabird",
    "Spoonbill": "a pink spoonbill bird", "Partridge": "a partridge bird", "Kingfisher": "a blue and orange kingfisher bird",
    "Woodpecker": "a woodpecker on a tree trunk", "Weaverbird": "a yellow weaver bird beside its hanging nest",
    "Tailorbird": "a tailorbird, a tiny green bird with a long tail", "Nightingale": "a nightingale bird on a branch",
    "Hummingbird": "a hummingbird beside a flower",
    "Snow Pea": "a flat snow pea pod", "Kohlrabi": "a kohlrabi vegetable", "Zucchini": "a green zucchini",
    "Ash Gourd": "an ash gourd (white gourd), pale green with a waxy coat", "Ivy Gourd": "a few small green ivy gourds (tindora)",
    "Baby Corn": "a few baby corn cobs", "Asparagus": "a bunch of green asparagus", "Artichoke": "a globe artichoke",
    "Drumstick": "a few long green drumstick pods (moringa)", "Lotus Root": "a lotus root with a cut slice showing its holes",
    "Ridge Gourd": "a ridge gourd (turai)", "Snake Gourd": "a long snake gourd", "Red Cabbage": "a red cabbage",
    "Cauliflower": "a cauliflower", "Sweet Potato": "a sweet potato", "Bottle Gourd": "a light green bottle gourd (lauki)",
    "Bitter Gourd": "a bitter gourd (karela)", "Spring Onion": "a bunch of spring onions",
    "Pineapple": "a pineapple", "Jackfruit": "a jackfruit", "Blueberry": "a few blueberries", "Raspberry": "a few raspberries",
    "Cranberry": "a few red cranberries", "Tangerine": "a tangerine with a leaf", "Persimmon": "an orange persimmon fruit",
    "Star Fruit": "a star fruit with a star-shaped slice", "Wood Apple": "a wood apple (bael), a hard round fruit, with a cut half",
    "Watermelon": "a watermelon with a slice", "Strawberry": "a strawberry", "Blackberry": "a few blackberries",
    "Grapefruit": "a grapefruit with a cut half", "Mangosteen": "a purple mangosteen with an opened half showing white segments",
    "Breadfruit": "a green breadfruit", "Pomegranate": "a pomegranate with an opened half showing red seeds",
    "Dragon Fruit": "a pink dragon fruit with a cut half", "Custard Apple": "a custard apple (sitaphal) with an opened half",
    "Passion Fruit": "a purple passion fruit with a cut half",
    "Lavender": "a sprig of purple lavender", "Magnolia": "a white magnolia flower", "Geranium": "a red geranium flower",
    "Gardenia": "a white gardenia flower", "Camellia": "a pink camellia flower", "Hyacinth": "a purple hyacinth flower",
    "Tuberose": "a stem of white tuberose flowers (rajnigandha)", "Sunflower": "a sunflower", "Carnation": "a pink carnation flower",
    "Buttercup": "a yellow buttercup flower", "Dandelion": "a yellow dandelion flower", "Water Lily": "a white water lily on a lily pad",
    "Hydrangea": "a blue hydrangea flower head", "Gladiolus": "a pink gladiolus flower stem", "Snapdragon": "a stem of pink snapdragon flowers",
    "Periwinkle": "a pink periwinkle flower (sadabahar)", "Morning Glory": "a purple morning glory flower",
}


def prompt(r):
    subj = SUBJECT.get(r["word"], ("an " if r["word"][0] in "AEIOU" else "a ") + r["word"].lower())
    friendly = " The animal looks friendly and cute." if r["cat"] in ("Animals", "Birds") else ""
    return f"{subj[0].upper()}{subj[1:]}, " + STYLE + friendly


if __name__ == "__main__":
    for r in rows():
        print(r["id"], prompt(r), sep="\t")
