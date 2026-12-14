# import built-in re (Regular Expression) module
import re

# creates TaskParser class to create an object to find a specific text
class TaskParser:

    def parse_time(self, text_input):

        # sequence of characters used to find patterns
        find_pattern = r'\b\d{1,2}:\d{2}\s?(AM|PM|am|pm)?\b'

        match_pattern = re.search(find_pattern, text_input)

        if match_pattern:
            return match_pattern.group()

        return None # returns "None" if time not found