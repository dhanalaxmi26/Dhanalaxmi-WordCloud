"""
Word Cloud Maker
Create a colourful word-cloud image from any paragraph or text file.
"""

from pathlib import Path
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Option 1: Enter your own paragraph here.
TEXT = """
Python is a popular programming language.
Word clouds make important and frequently used words easy to see.
This project creates a colourful word cloud from speeches, poems,
college notices, stories, and other text.
"""

# Option 2: To use a text file, uncomment the next two lines
# and place your .txt file in the same folder as this Python file.
# TEXT = Path("input.txt").read_text(encoding="utf-8")

if not TEXT.strip():
    raise ValueError("Please enter some text before creating the word cloud.")

wordcloud = WordCloud(
    width=1200,
    height=700,
    background_color="white",
    colormap="plasma",
    max_words=150,
    collocations=False
).generate(TEXT)

# Display the word cloud.
plt.figure(figsize=(14, 8))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud Maker", fontsize=20)
plt.show()

# Save the image in the project folder.
output_file = "word_cloud.png"
wordcloud.to_file(output_file)
print(f"Word cloud saved as: {output_file}")
