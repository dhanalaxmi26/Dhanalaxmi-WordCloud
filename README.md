# Word Cloud Maker

## Project description
Word Cloud Maker turns a paragraph, speech, poem, college notice, or other text into a colourful word-cloud picture. Words that appear more often are shown more prominently.

## Team members
1. **Dhanalaxmi** — Team Leader
2. **Dharani**
3. **Bhuvaneshwari**
4. **Dhiwahar**
5. **Dharani Dharan**

## Technologies used
- Python
- Google Colab
- WordCloud
- Matplotlib

## Features
- Creates a word cloud from text.
- Shows frequently used words in larger sizes.
- Uses a colourful style and white background.
- Displays the result and saves it as `word_cloud.png`.

## Run in Google Colab
1. Open [Google Colab](https://colab.research.google.com/).
2. Create a new notebook.
3. Install the required libraries in a code cell:

   ```python
   !pip install wordcloud matplotlib
   ```

4. Copy the code from `main.py` into another code cell.
5. Change the `TEXT` value to your paragraph, speech, poem, or college notice.
6. Run the cell. The word cloud will appear and be saved as `word_cloud.png`.

## Run on a computer
1. Install Python.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run:

   ```bash
   python main.py
   ```

## Project files
- `main.py` — Python program.
- `requirements.txt` — Required Python libraries.
- `sample_text.txt` — Example text to try.
- `README.md` — Project documentation.

## Future improvements
- Add a text box for entering paragraphs.
- Allow users to upload `.txt` files.
- Add options for different colours and background styles.
- Add an option to download the generated image.

## Output
The program displays a colourful word cloud and saves the image as `word_cloud.png`.
