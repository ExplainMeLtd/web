"""Copy for the Parent guides section. Run scripts/build-parent-guides.py after editing."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Guide:
    slug: str
    topic: str
    title: str
    description: str
    opener: str
    quote: str
    sections: tuple
    example: str
    video: str
    video_title: str
    related: str


GUIDES = [
    Guide(
        'after-school', 'After school', 'What to ask instead of “How was school?”',
        'Try three smaller questions after school and give your child a choice about when to talk about their day.',
        'You’ve spent the journey to the school gate wondering how the day went. Your child gets in, says “fine” and asks what’s for tea. Start with tea. You can come back to school later.',
        'I’m glad to see you. Shall we talk on the way home or have a quiet walk?',
        (
            ('Pick one small part of the day',
             'If they fancy talking, choose just one question. “Who did you sit with at lunch?” gives them a moment to picture. “What would you do again tomorrow?” leaves room for a game, a lesson or five minutes with a friend.'),
            ('Leave room for a mixed answer',
             'Try “Was there a bit you’d like to change?” If they say lunch was fun but the hall was too loud, let both things stand. “You liked being with Sam and wished it was quieter. Have I got that right?”'),
            ('Come back to what they asked for',
             'If they wanted quiet, give them some. Later, you could ask, “Did walking home quietly help today? Shall we do that again tomorrow?” Their answer gives you something concrete to try together.'),
        ),
        'In our example week, Noah records a check-in after school about noise at lunchtime. The time he shared it and the time it happened are different.',
        '/tutorials/insights/', 'See how to read a week of shared check-ins', 'emotional-check-ins'),
    Guide(
        'finding-words', 'Naming feelings', 'How can I help my child name a feeling?',
        'Start with a familiar moment, offer a couple of possible feeling words and give your child the last word.',
        'A half-built tower comes down and the bricks go back in the box. You could guess that your child is cross. Before you settle on a word, give them a chance to tell you what the tower meant to them.',
        'I saw you put the bricks away when the tower fell. I wonder how that felt.',
        (
            ('Try a word of your own first',
             'Tell a short story from your day. “I missed my bus. I felt frustrated because I’d hurried all the way there.” Then stop. Your child can borrow the word, offer another or carry on playing.'),
            ('Make it easy to correct you',
             'If they ask for help, try two possibilities. “Was it frustrating, disappointing, or something else?” If they say “embarrassing”, use their word. Perhaps someone was watching when the tower fell.'),
            ('Ask what would help now',
             'A perfectly chosen word can wait. “Would you like me to help rebuild it, sit here with you or leave the bricks for tomorrow?” If they pick tomorrow, putting the box somewhere safe can be the end of the conversation.'),
        ),
        'In ExplainMe, a child can start by pointing to a face. Before saving a standard child check-in, explain that their guardian can see it.',
        '/tutorials/children/', 'Watch a parent introduce the faces', 'without-words'),
    Guide(
        'i-dont-know', 'When answers are hard', 'When your child says “I don’t know”',
        'What to say when your child cannot explain what happened, and how to return to the conversation later without pressing for an answer.',
        'You ask why they left the birthday party early. “I don’t know.” You ask whether something happened. “I don’t know.” This is a good place to pause. You can help with the next few minutes even if the story stays unfinished.',
        'That’s OK. You don’t have to work it out now. Would you like me to stay?',
        (
            ('Let the answer stand',
             '“I don’t know” might be the whole answer they have. Resist listing everything that could have gone wrong. Put the bags down, get a drink or sit together for a while.'),
            ('Check one thing you noticed',
             'If they bring the party up again, start with something you both saw. “We went outside when the music started. What was it like out there?” They may tell you about the garden. Follow that thread.'),
            ('Agree on a way back in',
             '“If you want to tell me later, you can leave a note by my mug.” Agree when you’ll look for it. If you find one, thank them before asking whether they want to talk about it.'),
        ),
        'Noah’s example shows how a child can ask for a quiet break before they have a full explanation ready.',
        '/tutorials/noah/', 'Follow Noah’s first check-in', 'finding-words'),
    Guide(
        'without-words', 'Different ways to communicate', 'Helping a child share feelings without talking',
        'Use pointing, drawing or a simple choice to give your child a way to show you what they need when talking feels difficult.',
        'If your child already has a way to communicate, start there. They might use signs, pictures, a device or a familiar gesture. Give them time to use it, even when you think you know what they mean.',
        'You can show me, draw it or leave it for later.',
        (
            ('Make a choice together',
             'At a quiet moment, draw two options on paper. A chair might mean “sit with me” and an open door might mean “give me space”. Ask your child what pictures they would choose. Leave a blank space for another idea.'),
            ('Check the meaning',
             'If your child points to the chair, try “Do you want me to sit here?” Wait for their usual way of saying yes or no. A point can mean different things on different days.'),
            ('Act on the answer',
             'Sit down if that’s what they asked for. You can spend a few minutes drawing side by side. They don’t have to explain the picture out loud to make the choice count.'),
        ),
        'If your child likes using a screen, try looking at the faces together in Child Mode. Tell them who can see a standard check-in before they start.',
        '/tutorials/children/', 'See how to offer a choice on a shared phone', 'i-dont-know'),
    Guide(
        'teen-conversations', 'Talking with teens', 'How to give a teenager room to open up',
        'Try a low-pressure invitation, ask what kind of response your teen wants and follow up without taking over.',
        'Your teen sends a message from upstairs. “Today was awful.” You’re halfway through writing a list of questions when another message arrives. “Please don’t make a big thing of it.” What could you send back?',
        'I’m glad you told me. Want me to listen, help think it through or just bring you some toast?',
        (
            ('Stay with the way they started',
             'If they texted, try replying by text first. Ask before going upstairs. A conversation can carry on in short messages while you’re both doing other things.'),
            ('Check before offering advice',
             'If they choose listening, try repeating one thing you heard. “You were really looking forward to going, and then the plans changed.” Let them correct you. Save possible solutions until they ask for ideas.'),
            ('Make the next conversation predictable',
             'Before you finish, try “Would you like me to ask how it went tomorrow, or leave it with you?” If they ask you to check in, pick a time and remember it.'),
        ),
        'In the fictional example, Isla previews a message and chooses to keep it private. Her guardian can still offer time together without asking to read it.',
        '/tutorials/isla/', 'Watch Isla decide what to share', 'teen-privacy'),
    Guide(
        'teen-privacy', 'Teen Trust', 'How to talk about privacy with your teen',
        'Agree what a parent can see before a teen starts a check-in. Learn how sharing, private records and optional AI work in ExplainMe.',
        'Imagine handing your teen a phone and saying, “You can write down anything you like.” Their first question might be, “Will you read it?” Answer that together before they type anything personal.',
        'Let’s check what I can see first. We can use a made-up example.',
        (
            ('Check which mode you’re using',
             'Guardians can see standard child check-ins. With Teen Trust enabled by a guardian on an eligible linked profile, a teen can preview what they would share and choose whether to share it or keep it private. Try a fictional example such as missing the bus.'),
            ('Explain what private means',
             'A private check-in can sync to the teen’s ExplainMe account. Turning Teen Trust off leaves existing private records private. New check-ins then become visible to guardians, and the app explains the change before entry.'),
            ('Decide about AI separately',
             'Guided check-ins work without AI. EM is optional within Teen Trust. Both the guardian and teen must agree before AI processing, and either can withdraw permission. You can skip EM and still talk about what to share.'),
        ),
        'Try the conversation in the Teen Trust video together. Pause at the sharing preview and ask what each of you expects to see.',
        '/tutorials/teens/', 'Watch the Teen Trust walkthrough', 'teen-conversations'),
    Guide(
        'emotional-check-ins', 'Getting started', 'What is an emotional check-in for children?',
        'Try a short family check-in with three simple prompts about feelings, what happened and what might help. No phone required.',
        'An emotional check-in is a short pause to notice how someone feels and what they might need. It can be as small as a thumbs down at breakfast and a request for a quieter start.',
        'Shall I go first? I’m a bit rushed because we’re leaving soon. I’d like a hand finding the keys.',
        (
            ('How do you feel right now?',
             'Choose an ordinary moment when you have time to listen. You can each pick a word, draw a face or use a hand signal. Agree that anyone can pass, including the grown-ups.'),
            ('Was there a moment that stood out?',
             'Your child might say, “I couldn’t find my PE kit.” You can check what mattered to them. “Was it the searching, or getting to the lesson late?” Leave space for a different answer or a shrug.'),
            ('What would help next time?',
             'If they want a hand, make the plan small. “Let’s hang the PE bag by the door tonight.” On the next PE day, ask whether it helped. One useful change is plenty for a first check-in.'),
        ),
        'If you’d like prompts on an iPhone, you can set up ExplainMe Family and use Child Mode together. Standard child check-ins are visible to guardians.',
        '/tutorials/', 'See how to set up a family check-in', 'after-school'),
    Guide(
        'homework', 'Homework', 'When homework feels overwhelming',
        'Try a short conversation about where homework got difficult and agree on one manageable next step with your child.',
        'The worksheet is open. The pencil hasn’t moved. “Just get started” might be the first thing you feel like saying. Instead, see whether your child can point to the place where they got stuck.',
        'Would you like a break, or shall we look at the first line together?',
        (
            ('Find the sticking point',
             'Ask them to show you one part they recognise. If they point to the numbers but skip the instructions, offer to read the question aloud. If they know what to do but want company, try sitting beside them.'),
            ('Give the break an ending you both know',
             'If they choose a break, agree what comes next before you walk away. “After your snack, I’ll come back and we’ll look at question one.” Try to be there when you said you would.'),
            ('Agree who does which bit',
             '“I’ll read the question. You pick the first step.” If it still feels confusing, write down the exact question your child wants to ask their teacher. That gives you a useful place to stop.'),
        ),
        'In Noah’s story, he finds the words to ask Mum for a break and then a hand with the first question. You can borrow his wording or make up your own.',
        '/watch/', 'Watch Noah’s homework story', 'after-school'),
]
