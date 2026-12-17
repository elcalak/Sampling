"""

This file controls the Menu for the Sampling proyect

Created by:

Calak de Astora gh: https://github.com/elcalak

Suggest:
Compile in environment: Use Environment.sh to install all dependencies
This file needs tk pack for work if you dont have this pack use (in Arch): sudo pacman -S tk

This is the refactorization to menu-old.old

"""

import os #Import os library
from time import sleep #From module time import sleep function
from rich.console import Console #Import rich library as r for better terminal output
import audio_bank as ab #Call the module from Control audio banks
import record_sample as rs #Call the module from Record Samples
import play_modes as pm #Call the module from Play Modes
import edit_sample as es #Call the module from Edit Sample

class Menu: #Start class Menu

    """
    This class manages the main user interface and navigation for the Sampling project.
    It provides nested menus for recording samples, editing audio, managing audio banks,
    and accessing different play modes like finger drumming and step sequencing.
    """

    def __init__(self): #Init contructor for Menu
        """
        Initializes the Menu instance, clears the console, and displays the main 
        welcome screen with high-level navigation options.
        """

        console = Console() #Create console object from rich library

        print("Menu initialized") #Work check

        #sleep(1) #Sleep 1 second
        console.clear() #Clear the terminal screen

        title = r"""

        ███████╗ █████╗ ███╗   ███╗██████╗ ██╗     ██╗███╗   ██╗ ██████╗ 
        ██╔════╝██╔══██╗████╗ ████║██╔══██╗██║     ██║████╗  ██║██╔════╝ 
        ███████╗███████║██╔████╔██║██████╔╝██║     ██║██╔██╗ ██║██║  ███╗
        ╚════██║██╔══██║██║╚██╔╝██║██╔═══╝ ██║     ██║██║╚██╗██║██║   ██║
        ███████║██║  ██║██║ ╚═╝ ██║██║     ███████╗██║██║ ╚████║╚██████╔╝
        ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝     ╚══════╝╚═╝╚═╝  ╚═══╝ ╚═════╝ 

        """ #Title ascii art

        console.rule(title = "Welcome to: ", characters = "=") #Print rule with rich library
        console.print(title, style="bold blue", justify="center") #Print title with rich style
        console.rule(title = "By: Calak de Astora", characters = "=") #Print rule with rich library
        #print("\n\tWelcome to Sampling Proyect") #Welcome message

        #Print select option message
        console.print("\nSelect an option:", style="bold", justify = "center")
        console.print("1. Sample Menu", style = "bold magenta", justify = "full") #Print option 1
        #Print option 2
        console.print("2. Audio Bank Menu", style = "bold magenta", justify = "full")
        console.print("0. Exit", style = "bold red", justify = "full") #Print option 3

        option = console.input("\n[bold]Enter option number:[/bold] ")
        option = self.verify(option)

        if (option or option == 0) and (0 <= option <= 2):

            self.menu_modes(option)

        else:

            #Print error message if input is not a number
            console.print("[bold red]Invalid option, please enter a number[/bold red]")
            sleep(1) #Sleep 1 second to read error menssage
            self.__init__()

    #End contructor

    def verify(self, option): #Start function verify with option parameter

        """
        Verify user inputs and if that input is interger
        return the option as integer, if not return None to indicate invalid input.
        """

        try: #Try to convert option to integer and return it if successful

            option = int(option) #Convert option to integer

            return option #Return option if conversion is successful

        except ValueError: #If conversion fails, print error message and return None

            return None #Return none if conversion fails

    #End verify

    def menu_modes(self, option):

        """
        Processes the user's selection from the main menu and navigates to either 
        the Sample Menu, the Audio Bank Menu, or exits the application.
        """

        console = Console() #Create console object from rich library

        if option == 1: #If option is 1

            print("Sample Menu selected") #Print sample menu selected message
            console.clear() #Clear the terminal screen

            title = r"""

███████╗ █████╗ ███╗   ███╗██████╗ ██╗     ███████╗██████╗ 
██╔════╝██╔══██╗████╗ ████║██╔══██╗██║     ██╔════╝██╔══██╗
███████╗███████║██╔████╔██║██████╔╝██║     █████╗  ██████╔╝
╚════██║██╔══██║██║╚██╔╝██║██╔═══╝ ██║     ██╔══╝  ██╔══██╗
███████║██║  ██║██║ ╚═╝ ██║██║     ███████╗███████╗██║  ██║
╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝     ╚══════╝╚══════╝╚═╝  ╚═╝

            """ #Title ascii art

            #Print rule with rich library
            console.rule(title = "You are in: Sampler Menu", characters = "=")
            console.print(title, style="bold blue", justify="center") #Print title with rich style
            #Print rule with rich library
            console.rule(title = "Back to: Main Menu", characters = "=")

            #Print select option message
            console.print("\nSelect an option:", style="bold", justify = "center")
            #Print option 1
            console.print("1. Record Mic Sample", style = "bold purple", justify = "full")
            #Print option 2
            console.print("2. Record Desk Sample", style = "bold purple", justify = "full")
            console.print("3. Easy Chop", style = "bold blue", justify = "full") #Print option 3
            console.print("4. Audio effects to sample", style = "bold green", justify = "full")
            console.print("0. Back", style = "bold yellow", justify = "full") #Print option 3

            #Input new option number
            new_option = console.input("\n[bold]Enter option number:[/bold] ")

            new_option = self.verify(new_option) #Verify if the input is a valid integer option

            if (new_option or new_option == 0) and (0 <= new_option <= 4):

                self.menu_sampler(new_option)
            
            else:

                #Print error message if input is not a number
                console.print("[bold red]Invalid option, please enter a number[/bold red]")
                sleep(1) #Sleep 1 second to read error menssage
                self.menu_modes(1) #Return to Sampler menu


        elif option == 2: #Else if option is 2

            print("AudioBank Menu selected") #Print sample menu selected message
            console.clear() #Clear the terminal screen

            title = r"""

██████╗  █████╗ ███╗   ██╗██╗  ██╗███████╗
██╔══██╗██╔══██╗████╗  ██║██║ ██╔╝██╔════╝
██████╔╝███████║██╔██╗ ██║█████╔╝ ███████╗
██╔══██╗██╔══██║██║╚██╗██║██╔═██╗ ╚════██║
██████╔╝██║  ██║██║ ╚████║██║  ██╗███████║
╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝

            """

            #Print rule with rich library
            console.rule(title = "You are in: Banks Menu", characters = "=")
            console.print(title, style="bold blue", justify="center") #Print title with rich style
            #Print rule with rich library
            console.rule(title = "Back to: Main Menu", characters = "=")

            #Print select option message
            console.print("\nSelect an option:", style="bold", justify = "full")
            console.print("1. Create Bank", style="bold white", justify = "full") #Print option 1
            console.print("2. Load Bank", style="bold blue", justify = "full") #Print option 2
            console.print("0. Back", style="bold yellow", justify = "full") #Print option 3

            #Input new option number
            new_option = console.input("\n[bold]Enter option number:[/bold] ")

            new_option = self.verify(new_option) #Verify if the input is a valid integer option

            if (new_option or new_option == 0) and (0 <= new_option <= 2):

                self.menu_bank(new_option)
            
            else:

                #Print error message if input is not a number
                console.print("[bold red]Invalid option, please enter a number[/bold red]")
                sleep(1) #Sleep 1 second to read error menssage
                self.menu_modes(2) #Return to Sampler menu

        elif option == 0: #Else if option is 0

            print("Exiting...") #Print exiting message
            sleep(1) #Sleep 1 second
            os.system('clear' if os.name == 'posix' else 'cls') #Clear the terminal screen
            exit() #Exit the program

    #End menu_modes

    def menu_sampler(self, option):

        """
        Handles the logic for the Sample Menu, allowing users to record from 
        microphone/desktop, chop existing samples, or access the audio effects submenu.
        """

        console = Console() #Create console object from rich library

        if option == 1: #If option is 1

            print("Record Mic Sample selected") #Print record sample selected message

            recorder = rs.RecordSamp() #Create object RecordSamp from RecordSamp module
            console.clear() #Clear the terminal screen

            title = r"""

██████╗ ███████╗ ██████╗███╗   ███╗██╗ ██████╗██╗
██╔══██╗██╔════╝██╔════╝████╗ ████║██║██╔════╝██║
██████╔╝█████╗  ██║     ██╔████╔██║██║██║     ██║
██╔══██╗██╔══╝  ██║     ██║╚██╔╝██║██║██║     ╚═╝
██║  ██║███████╗╚██████╗██║ ╚═╝ ██║██║╚██████╗██╗
╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝     ╚═╝╚═╝ ╚═════╝╚═╝

            """

            #Print rule with rich library
            console.rule(title = "You are in: RecMic Menu", characters = "=")
            console.print(title, style="bold blue", justify="center") #Print title with rich style
            #Print rule with rich library
            console.rule(title = "Back to: Sampler Menu", characters = "=")

            new_option = console.input("\n[bold]Select time rec: [/bold]") #Input option number

            new_option = self.verify(new_option) #Verify if the input is a valid integer option

            if (new_option or new_option == 0) and (0 <= new_option):

                recorder.rec_mic(duration = new_option)
                self.menu_modes(1)

            else:

                #Print error message if input is not a number
                console.print("[bold red]Invalid option, please enter a number[/bold red]")
                sleep(1) #Sleep 1 second to read error menssage
                self.menu_sampler(1) #Call MenuSample function again with option 1 parameter to show record mic menu again


        elif option == 2: #Else if option is 2

            print("Record Desktop Sample selected") #Print record sample selected message
            console.clear() #Clear the terminal screen

            title = r"""

██████╗ ███████╗ ██████╗██████╗ ███████╗███████╗██╗  ██╗██╗
██╔══██╗██╔════╝██╔════╝██╔══██╗██╔════╝██╔════╝██║ ██╔╝██║
██████╔╝█████╗  ██║     ██║  ██║█████╗  ███████╗█████╔╝ ██║
██╔══██╗██╔══╝  ██║     ██║  ██║██╔══╝  ╚════██║██╔═██╗ ╚═╝
██║  ██║███████╗╚██████╗██████╔╝███████╗███████║██║  ██╗██╗
╚═╝  ╚═╝╚══════╝ ╚═════╝╚═════╝ ╚══════╝╚══════╝╚═╝  ╚═╝╚═╝

            """

            #Print rule with rich library
            console.rule(title = "You are in: RecDesk Menu", characters = "=")
            console.print(title, style="bold blue", justify="center") #Print title with rich style
            #Print rule with rich library
            console.rule(title = "Back to: Sampler Menu", characters = "=")

            console.print("WIP Coming soon...", style="bold yellow", justify = "center") #Print coming soon message
            sleep(3) #Sleep 3 seconds

            #Input option number
            #option = int(input("\nSelect time rec: "))
            #Call RecMic function from RecordSamp module with duration parameter
            #rs.RecordSamp.RecDesk(duration=option)

            #Call menucontrols function with option 1 parameter to show sample menu again
            self.menu_modes(1)

        elif option == 3: #Else if option is 3

            edit_sample = es.EditSamp() #Create object EditSample from EditSamp module

            print("Chop Sample selected") #Print chop sample selected messages
            console.clear() #Clear the terminal screen

            title = r"""

███████╗███████╗ ██████╗██╗  ██╗ ██████╗ ██████╗ ██╗
██╔════╝╚══███╔╝██╔════╝██║  ██║██╔═══██╗██╔══██╗██║
█████╗    ███╔╝ ██║     ███████║██║   ██║██████╔╝██║
██╔══╝   ███╔╝  ██║     ██╔══██║██║   ██║██╔═══╝ ╚═╝
███████╗███████╗╚██████╗██║  ██║╚██████╔╝██║     ██╗
╚══════╝╚══════╝ ╚═════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝ 

            """

            #Print rule with rich library
            console.rule(title = "You are in: EasyChop Menu", characters = "=")
            #Print title with rich style
            console.print(title, style = "bold blue", justify = "center")
            #Print rule with rich library
            console.rule(title = "Back to: Sampler Menu", characters = "=")

            #Input option number
            new_option = console.input("\n[bold]Select number of slices: [/bold]")

            new_option = self.verify(new_option) #Verify if the input is a valid integer option

            if (new_option or new_option == 0) and (0 <= new_option):

                edit_sample.ez_chop(num_slices = new_option)
                self.menu_modes(1)

            else:

                #Print error message if input is not a number
                console.print("[bold red]Invalid option, please enter a number[/bold red]")
                sleep(1) #Sleep 1 second to read error menssage
                self.menu_sampler(3) #Call MenuSample function again with option 1 parameter to show record mic menu again     

        elif option == 4: #Else if option is 4

            print("Audio effects to sample Menu") #Print audio effects to sample selected message
            console.clear() #Clear the terminal screen

            title = r"""

███████╗███████╗███████╗███████╗ ██████╗████████╗███████╗
██╔════╝██╔════╝██╔════╝██╔════╝██╔════╝╚══██╔══╝██╔════╝
█████╗  █████╗  █████╗  █████╗  ██║        ██║   ███████╗
██╔══╝  ██╔══╝  ██╔══╝  ██╔══╝  ██║        ██║   ╚════██║
███████╗██║     ██║     ███████╗╚██████╗   ██║   ███████║
╚══════╝╚═╝     ╚═╝     ╚══════╝ ╚═════╝   ╚═╝   ╚══════╝

            """

            #Print rule with rich library
            console.rule(title = "You are in: Effects SubMenu", characters = "=")
             #Print title with rich style
            console.print(title, style = "bold blue", justify = "center")
            #Print rule with rich library
            console.rule(title = "Back to: Sampler Menu", characters = "=")

            #Print select option message
            console.print("\nSelect an option:", style="bold", justify = "center")
            console.print("1. Pass Filter", style="bold black", justify = "full") #Print option 1
            console.print("2. Pitch Control", style="bold green", justify = "full") #Print option 2
            console.print("0. Back", style="bold yellow", justify = "full") #Print option 3

            #Input option number
            new_option = console.input("\n[bold]Enter option: [/bold]")

            new_option = self.verify(new_option) #Verify if the input is a valid integer option

            if (new_option or new_option == 0) and (0 <= new_option <= 2):

                self.effects_menu(new_option)
                self.menu_modes(4)                

            else:

                #Print error message if input is not a number
                console.print("[bold red]Invalid option, please enter a number[/bold red]")
                sleep(1) #Sleep 1 second to read error menssage
                self.menu_sampler(4) #Call MenuSample function again with option 1 parameter to show record mic menu again     

        elif option == 0:

            console.print("[bold yellow]Backing...[/bold yellow]")
            self.__init__()

    #End menu_sampler

    def effects_menu(self, option):

        """
        Manages the audio effects submenu, providing options for applying filters 
        or pitch control to selected audio samples.
        """

        console = Console() #Create console object from rich library

        if option == 1: #If option is 1

            edit_sample = es.EditSamp() #Create object EditSample from EditSamp module

            print("Filter Sample selected") #Print filter sample selected message
            console.clear() #Clear the terminal screen

            title = r"""

██╗  ██╗██████╗ ██╗    ██╗██╗     ██████╗ ██╗
██║  ██║██╔══██╗██║   ██╔╝██║     ██╔══██╗██║
███████║██████╔╝██║  ██╔╝ ██║     ██████╔╝██║
██╔══██║██╔═══╝ ╚═╝ ██╔╝  ██║     ██╔═══╝ ╚═╝
██║  ██║██║     ██╗██╔╝   ███████╗██║     ██╗
╚═╝  ╚═╝╚═╝     ╚═╝╚═╝    ╚══════╝╚═╝     ╚═╝ 

            """

            #Print rule with rich library
            console.rule(title = "You are in: Filter Menu", characters = "=")
            console.print(title, style="bold blue", justify="center") #Print title with rich style
            #Print rule with rich library
            console.rule(title = "Back to: Effects SubMenu", characters = "=")

            #Call Catch function from EditSamp object with True
            # parameter to indicate it was called from the main menu
            edit_sample.catch(True)

            #Call menucontrols function with option 1 parameter to show sample menu again
            self.menu_sampler(4)

        elif option == 2: #if option is 2

            edit_sample = es.EditSamp() #Create object EditSample from EditSamp module

            print("Pitch Control selected") #Print pitch control selected message
            console.clear() #Clear the terminal screen

            title = r"""

██████╗ ██╗████████╗ ██████╗██╗  ██╗██╗
██╔══██╗██║╚══██╔══╝██╔════╝██║  ██║██║
██████╔╝██║   ██║   ██║     ███████║██║
██╔═══╝ ██║   ██║   ██║     ██╔══██║╚═╝
██║     ██║   ██║   ╚██████╗██║  ██║██╗
╚═╝     ╚═╝   ╚═╝    ╚═════╝╚═╝  ╚═╝╚═╝

            """

            #Print rule with rich library
            console.rule(title = "You are in: Pitch Menu", characters = "=")
            console.print(title, style="bold blue", justify="center") #Print title with rich style
            #Print rule with rich library
            console.rule(title = "Back to: Effects SubMenu", characters = "=")

            #Call PitchControl function from EditSamp object
            #with False parameter to indicate it was called from the main menu
            edit_sample.catch(False)

            #Call menucontrols function with option 1 parameter to show sample menu again
            self.menu_sampler(4)

        elif option == 0:

            console.print("[bold yellow]Backing...[/bold yellow]")
            sleep(1)
            self.menu_modes(1)            

    #End effects_menu

    def menu_bank(self, option):

        """
        Coordinates the Audio Bank Menu, enabling users to create new sound banks, 
        load existing configurations, and subsequently enter the Play Menu.
        """

        audio_bank = ab.AudioBank() #Create object AudioBank from AudioBank module
        console = Console() #Create console object from rich library

        if option == 1: #If option is 1

            print("\tCreate Bank") #Print create bank selected message
            console.clear() #Clear the terminal screen

            title = r"""

 ██████╗██████╗ ███████╗ █████╗ ████████╗███████╗██╗
██╔════╝██╔══██╗██╔════╝██╔══██╗╚══██╔══╝██╔════╝██║
██║     ██████╔╝█████╗  ███████║   ██║   █████╗  ██║
██║     ██╔══██╗██╔══╝  ██╔══██║   ██║   ██╔══╝  ╚═╝
╚██████╗██║  ██║███████╗██║  ██║   ██║   ███████╗██╗
 ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝

            """

            #Print rule with rich library
            console.rule(title = "You are in: Bank Create Menu", characters = "=")
            console.print(title, style="bold blue", justify="center") #Print title with rich style
            #Print rule with rich library
            console.rule(title = "Back to: Banks Menu", characters = "=")

            #Call CreateBank function from AudioBank object and saves the returned sounds
            sound = audio_bank.create_bank()

            #If sound is None it means that the user canceled the
            #bank creation process and we need to go back to the bank menu
            if sound:

                self.play_menu(sound)

            else:

                #Print cancel message
                console.print("" \
                "\nBank creation canceled, going back to Banks Menu...",
                style="bold red", justify="center"
                )
                sleep(1) #Sleep 3 seconds
                #Call MenuBank function with option 2 parameter to show bank menu again
                self.menu_modes(2)

        elif option == 2: #Else if option is 2

            print("\tLoad Bank") #Print load bank selected message
            console.clear() #Clear the terminal screen

            title = r"""

██╗      ██████╗  █████╗ ██████╗ 
██║     ██╔═══██╗██╔══██╗██╔══██╗
██║     ██║   ██║███████║██║  ██║
██║     ██║   ██║██╔══██║██║  ██║
███████╗╚██████╔╝██║  ██║██████╔╝
╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚═════╝ 

            """

            #Print rule with rich library
            console.rule(title = "You are in: Bank Load Menu", characters = "=")
            console.print(title, style="bold blue", justify="center") #Print title with rich style
            #Print rule with rich library
            console.rule(title = "Back to: Banks Menu", characters = "=")

            sound = audio_bank.load_bank() #Call LoadBank function from AudioBank object

            #If sound is None it means that the user canceled the bank
            #creation process and we need to go back to the bank menu
            if sound:

                self.play_menu(sound)

            else:

                #Print cancel message
                console.print(
                    "\nBank Load canceled, going back to Banks Menu...",
                    style="bold red", justify="center"
                    )
                sleep(1) #Sleep 3 seconds
                #Call MenuBank function with option 2 parameter to show bank menu again
                self.menu_modes(2)

        elif option == 0:

            console.print("[bold yellow]Backing...[/bold yellow]")
            self.__init__()

    #End of menu_bank

    def play_menu(self, sound):

        """
        Displays the available play modes (Finger Drumming or Step Sequencer) 
        after an audio bank has been successfully created or loaded and 
        executes the chosen play mode (Finger Drumming or Step Sequencer) using 
        the provided sound bank data and handles returning to previous menus.
        """

        console = Console() #Create console object from rich library

        print("\tPlay Menu") #Print play menu message
        console.clear() #Clear the terminal screen

        title = r"""

██████╗ ██╗      █████╗ ██╗   ██╗██╗████████╗██╗
██╔══██╗██║     ██╔══██╗╚██╗ ██╔╝██║╚══██╔══╝██║
██████╔╝██║     ███████║ ╚████╔╝ ██║   ██║   ██║
██╔═══╝ ██║     ██╔══██║  ╚██╔╝  ██║   ██║   ╚═╝
██║     ███████╗██║  ██║   ██║   ██║   ██║   ██╗
╚═╝     ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝   ╚═╝   ╚═╝

            """

        #Print rule with rich library
        console.rule(title = "You are in: Play Menu", characters = "=")
        console.print(title, style="bold blue", justify="center") #Print title with rich style
        #Print rule with rich library
        console.rule(title = "Back to: Banks Menu", characters = "=")

        #Print select option message
        console.print("\nSelect an option:", style="bold", justify="center")
        console.print("1. Finger Drumming", style="bold white", justify="full") #Print option 1
        console.print("2. Step Seq", style="bold blue", justify="full") #Print option 2
        console.print("0. Back", style="bold yellow", justify="full") #Print option 3

        option = console.input("\n[bold]Enter option: [/bold]") #Input option number

        option = self.verify(option) #Verify if the input is a valid integer option

        if (option or option == 0) and (0 <= option <= 2):

            os.system('clear' if os.name == 'posix' else 'cls') #Clear the terminal screen
            play_modes = pm.PlayModes() #Create object PlayModes from PlayMode module
            console = Console() #Create console object from rich library

            if option == 1:

                #Call FingerDrum function from PlayModes object with sound parameter
                play_modes.finger_drum(sound)
                self.play_menu(sound) #Call ShowPlayMenu function

            elif option == 2:

                play_modes.step_seq(sound)
                self.play_menu(sound)
            
            elif option == 0:

                console.print("\n[bold yellow]Backing...[/bold yellow]") #Input option number
                self.menu_modes(2)

        else:

            #Print error message if input is not a number
            console.print("[bold red]Invalid option, please enter a number[/bold red]")
            sleep(1) #Sleep 1 second to read error menssage
            self.play_menu(sound) #Call MenuSample function again with option 1 parameter to show record mic menu again

    #End of play_menu