import google.generativeai as genai

genai.configure(api_key="AIzaSyAZ8Ov7mF1HCp57e3plsrxpWYo1ANUYpWI")
model = genai.GenerativeModel("gemini-2.5-flash")

def generate_story_segment(genre, protagonist, setting, theme, is_beginning=False, current_story="", choice="", is_ending=False):
    if is_beginning:
        prompt = f"""
        Create an engaging opening segment for a "{genre}" choose-your-own-adventure story.
        
        Protagonist: {protagonist}
        Setting: {setting}
        Theme: {theme}
        
        Write a compelling opening (2-3 paragraphs) that:
        1. Introduces the protagonist and setting
        2. Establishes the mood and tone appropriate for the genre
        3. Creates intrigue and sets up the adventure
        4. Ends with a situation that requires a choice
        
        Make it immersive and engaging, with vivid descriptions and character development.
        """
    elif is_ending:
        prompt = f"""
        Create a satisfying conclusion for this "{genre}" choose-your-own-adventure story.
        
        Protagonist: {protagonist}
        Full Story So Far: {current_story}
        
        Write a conclusion (2-3 paragraphs) that:
        1. Resolves the main conflict
        2. Shows the consequences of the protagonist's choices
        3. Provides closure while staying true to the genre
        4. Reflects the journey and growth of the protagonist
        
        Make it emotionally satisfying and thematically consistent.
        """
    else:
        prompt = f"""
        Continue this "{genre}" choose-your-own-adventure story based on the player's choice.
        
        Protagonist: {protagonist}
        Current Story: {current_story}
        Player's Choice: {choice}
        
        Write the next segment (2-3 paragraphs) that:
        1. Follows logically from the player's choice
        2. Advances the plot and develops the story
        3. Maintains the genre's tone and style
        4. Creates new challenges or opportunities
        5. Ends with a situation requiring another choice
        
        Make it engaging and ensure the choice has meaningful consequences.
        """

    output = model.generate_content(prompt)
    return output.text

def generate_choices(story_segment, genre):
    prompt = f"""
    Based on this story segment from a "{genre}" choose-your-own-adventure story, generate 3 compelling choices for the reader.
    
    Story Segment: {story_segment}
    
    Generate 3 distinct choices that:
    1. Are clearly different from each other
    2. Have meaningful consequences
    3. Fit the genre's tone and style
    4. Are engaging and make the reader want to choose
    5. Lead to different story directions
    
    Format each choice as a short, clear action or decision (1-2 sentences max).
    Make them exciting and varied - include different types of choices (action, dialogue, exploration, etc.).
    """
    
    output = model.generate_content(prompt)
    
    # Parse the choices from the AI response
    choices_text = output.text.strip()
    
    # Split by common delimiters and clean up
    choices = []
    lines = choices_text.split('\n')
    
    for line in lines:
        line = line.strip()
        if line and not line.startswith(('#', '-', '*', '1.', '2.', '3.')):
            # Remove common prefixes
            for prefix in ['Choice', 'Option', 'A)', 'B)', 'C)', '1)', '2)', '3)']:
                if line.startswith(prefix):
                    line = line[len(prefix):].strip()
                    break
            if line:
                choices.append(line)
    
    # Ensure we have exactly 3 choices
    if len(choices) < 3:
        # Fallback choices if parsing fails
        choices = [
            "Take the adventurous path",
            "Choose the safer option", 
            "Investigate further"
        ]
    elif len(choices) > 3:
        choices = choices[:3]
    
    return choices
