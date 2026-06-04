# core/command_processor.py


from commands.web_commands import open_youtube

commands = {

    

    "open youtube": open_youtube,
}

def process(command):

    if command in commands:

        commands[command]()

        return True

    return False