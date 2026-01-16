#Programmer: Arantxa Marquez
#Start time: 1/16/2026 2:44pm

import pygame

#intialize Pygame

pygame.init()

#Display
screen = pygame.display.set_mode((1000, 900))
pygame.display.set_caption("Jaeger Program: Synergy Test")

#define font
font = pygame.font.Font(None, 36)

#scores for "player 1"
scores_Pilot = {

#Reaction Style
"Instincive_P": 0,
"Calculated_P": 0,

#Risk Tolerance
"Agressive_P" : 0,
"Defensive_P" : 0,

#Moral Compass
"Rules-first_P" : 0,
"Result-first_P" : 0,

#Cognitive style
"Analytical_P" : 0,
"Intuitive_P" : 0,

#Emotional Regulation
"Stoic_P" : 0,
"Expressive_P" : 0,


}
#scores for "player 2"
scores_Co = {

#Reaction Style
"Instincive_Co": 0,
"Calculated_Co": 0,

#Risk Tolerance
"Agressive_Co" : 0,
"Defensive_Co" : 0,

#Moral Compass
"Rules-first_Co" : 0,
"Result-first_Co" : 0,

#Cognitive style
"Analytical_Co" : 0,
"Intuitive_Co" : 0,

#Emotional Regulation
"Stoic_Co" : 0,
"Expressive_Co" : 0,

}

#Questions for player 1/Pilot

questions_P = [

{
    "question": "After arriving on the drop site you receive a distress call from a nearby fishing boat, the location of a Kaiju is nearby, but you are not sure where the Kaiju may be hiding in the water. The fishing boat is very small, it will most likely not survive if a blowout brawl breaks out between your Jaeger and the Kaiju.",
    "options": ["A) Help out", "B) Spotting the Kaiju is the priority"]

}



]


#Questions for player 2/Co-pilot

questions_Co = [
    {"question": "After arriving on the drop site you receive a distress call from a nearby fishing boat, the location of a Kaiju is nearby, but you are not sure where the Kaiju may be hiding in the water. The fishing boat is very small, it will most likely not survive if a blowout brawl breaks out between your Jaeger and the Kaiju.",
    "options": ["A) Help out", "B) Spotting the Kaiju is the priority"]
}
]

#answers to player 1/Pilot questions

answers_P = [

    {"A": ["Expressive_P"], "B":["Calculated_P"] }
    
]

#answers to player 2/Co-pilot questions

answers_Co = [

    {"A": ["Expressive_P"], "B":["Calculated_P"] }
]

def ask_question(question_info, answer_mapping):
    screen.fill((255, 255, 255))
    question_text = font.render(question_info["question"], True, (0, 0, 0))