# Importerar tid-modulen så jag kan använda mig av en timer och time.sleep
import time

# Använder tid-modulen för att spara tiden när spelet startar. 
start_time = time.time()
time_limit = 600 # Använder tid-modulen för att sätta en tidsgräns på 10 minuter. (Spelaren har 10 minuter på sig att klara spelet)

dog_found = 0 # Variabel som används senare för att se om hunden hittats.

# Funktion som räknar hur mycket tid som har gått sedan spelet startade
def time_passed():
  current_time = time.time() # Nuvarande tid
  elapsed_time = current_time - start_time # Räknar ut tiden som har gått
  
  return elapsed_time # Skickar tillbaka tiden

# ------ Funkar bra inga problem
def start():
    # Introdution till spelet
    print('''
    Hej och välkommen till Djurviskaren!
        Introduktion:
        ^ Du är en hundvakt vid namnet Elsa, som vaktar för familjen Bengtson, och deras hund Lingon. 
          Hon har även krafter som gör att hon kan prata med djur.
        ^ Hunden Lingon rymmer medans Elsa sitter vakt, och då får hon ta sig ut i skogen för att hitta honom. 
        ^ I skogen möter Elsa djur som ska hjälpa henne att hitta Lingon.
          Vissa av djuren kommer kräva föremål för att kunna hjälpa till.     
        Regler:
        - Spelet går ut på tid, så du ska försöka hitta hunden Lingon innan tiden går ut
        - För att komma vidare i spelet måste du svara med ett alternativ som besvaras endast med en bokstav.  
          ''')
    
    # Spelaren måste skriva "a" för att visa att de förstår reglerna
    answer = input('Ifall du förstår reglerna skriv: a ').lower()

    # Loopen fortsätter tills spelaren skriver rätt
    while answer != 'a': 
      print('Ah, du skrev nog fel, testa igen')
      answer = input('Ifall du förstår reglerna skriv: a ').lower()
  
    print('Va bra! Låt spelet börja')

# Kontrollerar om tiden har gått ut
def check_timer():
  if time_passed() >= time_limit:

    if 'mobiltelefon' in inventory:
      print('Du hör något ringa')
      print('Det är mobilen i din ryggsäck')

      print('Du tar upp mobilen och det är Lingons ägare som ringer')
      print('De är hemma och undrar vart Lingon är')

      print('Vad svarar du?')
      
      choice = input('a) Du berättar sanningen, att du har tappat bort Lingon och inte kan hitta henne \nb) Du ljuger, och säger att du och Lingon är ute på en promenad ').lower()

      if choice == 'a':
        print('Du berättar att du tappat bort Lingon')
        print('Det visar sig att ägarna har en spårare på henne')
        print('De tar sig dit, och ni hittar Lingon tillsammans')

        print('\nDu har vunnit, grattis!')

      elif choice == 'b':
        print('Du ljuger och säger att du är ute på en promenad med Lingon')
        print('Det visar sig att de har en spårare på henne')
        print('De vet att du ljuger')

        print('\nDu förlorar...')
        print('Varför ljög du...')

      else:
        print('Du skrev fel. Försök igen.')
        choice = input('a) Du berättar sanningen, att du har tappat bort Lingon och inte kan hitta henne \nb) Du ljuger, och säger att du och Lingon är ute på en promenad ').lower()

    else:
      print('Tiden är slut')
      print('Du har inte hittat Lingon')
      print('Djuren runt dig omringar dig och äter upp dig')
      print('\nDu förlorar...')

    exit()

# ------ Funkar bra inga problem
def choose_items():
    check_timer() # Kollar om tiden gått ut
    print('''
        Nu är det dags att välja vilka förmål du ska ha med dig för att hitta hunden Lingon
        Framför dig ligger en rad föremål du har att välja på, du måste välja 3 föremål att ha med dig. 
        För lägga föremålet i din ryggsäck, skriver du namnet på ditt föremål (Ett föremål i taget). 
        (Detta är en enda scenen du ska skriva namnet på sakerna, istället för bokstavs-alternativ)
        ''')

    inventory = [] # Lista som kommer innehålla spelarens föremål
    items = ['mobiltelefon', 'blåbär', 'påse med svamp','påse med örter','rep','köttbit'] # Alla föremål som går att välja

    # Loopen körs tills spelaren har valt tre föremål
    while len(inventory) < 3:
     choice = input(f'Vad för föremål vill du ta med dig? {items} ').lower()
    
     if choice in inventory:
        print('Du har redan detta föremålet i din ryggsäck') # Om spelaren redan har föremålet
     elif choice in items: 
        inventory.append(choice)
        print(f'{choice} har lagts i din ryggsäck') # Om föremålet finns i listan
     else:
        print('Detta föremålet finns inte') # Om spelaren skriver fel eller något som inte finns 

    print(f'Nu har du fyllt din ryggsäck! Detta är förmålen du har med {inventory}')
    return inventory # Skickar tillbaka inventory till resten av spelet

# Första området i spelet, där spelaren måste hitta en räv för att ta sig vidare
def the_first_path():
  step = 'start' # Step håller koll på var i området spelaren är
  secret_path = 0 # När denna blir 1 avslutas loopen
  
  # Loopen fortsätter tills räven hittas
  while secret_path == 0:
    check_timer() # Kontrollerar om tiden har gått ut
    # Startplats
    if step == 'start': 
      time.sleep(1)
      print('\nDu befinner dig i en mystisk skog.')
      time.sleep(1)
      print('Dimman ligger lågt över marken.')
      time.sleep(1)
      print('Brevid dig finns det två stigar, en till höger och en till vänster.') 
      time.sleep(1)
      print('Framför dig en grotta.')     
      time.sleep(1)

      choose_path = input('\nVilken väg skulle du vela ta? a) Höger b) Vänster c) Rakt fram ').lower()
      
      if choose_path == 'a':
        print('Du har valt höger.')
        step = 'right_1'
      elif choose_path == 'b':
        print('Du har valt vänster.')
        step = 'left_1'
      elif choose_path == 'c':
        print('Du har valt rakt fram.')
        print('Du kan inte gå hit ännu, testa en annan väg.')
      else:
        print('Du har nog skrivit fel, försök igen.')

    # Höger väg
    elif step == 'right_1': 
      print('\nStigen du har gått på har delat sig i två.')
      time.sleep(1)
      print('Höger ser ganska lugn ut, och vänster följer en flod.')
      time.sleep(1)
      choose_path = input('Vilken väg vill du ta? a) Höger b) Vänster c) Tillbaka ').lower()

      if choose_path == 'a':
        print('Du har valt höger.')
        step = 'right_right'
      elif choose_path == 'b':
        print('Du har valt vänster.')
        step = 'right_left'
      elif choose_path == 'c':
        print('Du går tillbaka till start.')
        step = 'start'
      else:
        print('Du har nog skrivit fel, försök igen.')

    # Ekorren och kaninhålen
    elif step == 'right_right':
      print('Du ser många små kaninhål på vägen som gör att du inte kan gå längre.')
      time.sleep(1)
      print('Den enda möjliga vägen att gå är höger.')
      time.sleep(1)
      choose_path = input('Vilken väg vill du ta? a) Höger b) Tillbaka ').lower()

      # Ekorren ger en ledtråd (berättar vägen till räven)
      if choose_path == 'a':
        print('Jag kan visa dig vägen till räven.')
        time.sleep(1)
        print('Lyssna noga nu')
        time.sleep(1)
        print('Gå tillbaka')
        time.sleep(1)
        print('Höger')
        time.sleep(1)
        print('Vänster')
        time.sleep(1)
        print('Vänster')
        time.sleep(1)
        print('Sist höger')
        time.sleep(1)
        step = 'right_1'
      elif choose_path == 'b':
        print('Du backar tillbaka till korsningen.')
        step = 'right_1'
      else:
        print('Du har nog skrivit fel, försök igen.')

    # Floden
    elif step == 'right_left':
      print('Stigen längs floden delar sig i två: höger och vänster.')
      time.sleep(1)
      choose_path = input('Vilken väg vill du ta? a) Höger b) Vänster c) Gå tillbaka ').lower()

      if choose_path == 'a':
        print('Ett träd har fallit och blockerar vägen. Du måste gå tillbaka.')
        step = 'right_1'
      elif choose_path == 'b':
        print('Du går mot sjön och en bro av stenar. På vänster finns en liten kulle.')
        step = 'right_left_left'
      elif choose_path == 'c':
        print('Du går tillbaka till korsningen.')
        step = 'right_1'
      else:
        print('Du har nog skrivit fel, försök igen.')

    # Sjön
    elif step == 'right_left_left':
      choose_path = input('Vilken väg vill du ta? a) Höger b) Vänster c) Gå tillbaka ').lower()
      if choose_path == 'a':
        print('Du går över bron och hittar räven!')
        secret_path = 1
      elif choose_path == 'b':
        print('Vattenfall blockerar vägen, du måste gå tillbaka.')
        step = 'right_left'
      elif choose_path == 'c':
        print('Du går tillbaka till korsningen vid floden.')
        step = 'right_left'
      else:
        print('Du har nog skrivit fel, försök igen.')

    # Vänster väg
    elif step == 'left_1':
      print('På höger finns en damm där du måste hoppa på trädstammar.')
      time.sleep(1)
      print('På vänster finns en backe.')
      time.sleep(1)
      choose_path = input('Vilken väg vill du ta? a) Höger b) Vänster c) Gå tillbaka ').lower()

      if choose_path == 'a':
        print('Du har valt höger mot trädet.')
        step = 'left_apple_tree'
      elif choose_path == 'b':
        print('Du har valt vänster mot backen.')
        step = 'left_hill_stone_bridge'
      elif choose_path == 'c':
        print('Du går tillbaka till start.')
        step = 'start'
      else:
        print('Du har nog skrivit fel, försök igen.')

    # Äppelträd - Spelaren kan klättra upp i trädet ifall de har rep
    elif step == 'left_apple_tree':
      if 'rep' in inventory:
        choice = input('Vill du klättra trädet? a) Ja b) Nej ').lower()
        if choice == 'a':
          print('Du klättrar upp i trädet och plockar upp ett äpple!')
          inventory.append('äpple')
          inventory.remove('rep')
        elif choice == 'b':
          print('Du låter bli att klättra.')
        else:
          print('Du har nog skrivit fel, försök igen.')
      else:
        print('Trädet är för högt, du kan inte klättra.')
      print('Du är tillbaka vid trädet och kan välja nästa väg.')
      step = 'left_1'

    # Kulle och stenbro
    elif step == 'left_hill_stone_bridge':
      print('Du står vid en kulle och en stenbro.')
      time.sleep(1)
      choose_path = input('Vilken väg vill du ta? a) Höger över kullen b) Vänster över stenbron c) Gå tillbaka ').lower()

      if choose_path == 'a':
        print('Återvändsgränd! Du måste gå tillbaka.')
        step = 'left_1'
      elif choose_path == 'b':
        print('Du går över stenbron och hittar räven!')
        secret_path = 1
      elif choose_path == 'c':
        print('Du går tillbaka till korsningen vid dammen och backen.')
        step = 'left_1'
      else:
        print('Du har nog skrivit fel, försök igen.')

  # När spelarenhar hittat räven avslutass loopen och de går till nästa område. 
  print('Du har låst upp en ny väg!')

# Andra området där spelaren måste lösa björnens fråga för att ta sig vidare  
def the_second_path():
  secret_path = 0

  # Loopen fortsätter tills man löst björnens fråga
  while secret_path == 0:
    check_timer()
    print('\nDu går vidare i skogen.')
    time.sleep(1)

    print('Stigen delar sig igen mellan några stora träd.')
    time.sleep(1)

    print('\nVilken väg vill du ta?')
    choose_path = input('a) Höger b) Vänster c) Rakt fram ').lower()

    if choose_path == 'a':
      print('Du går längs en smal stig.')
      time.sleep(1)

      print('På marken ligger en gammal väska.')
      time.sleep(1)

      choice = input('Vill du öppna väskan? \na) Ja b) Nej ').lower()

      if choice == 'a':
        print('Du hittar en ficklampa.')
        inventory.append('ficklampa')
        time.sleep(1)

      elif choice == 'b':
        print('Du lämnar väskan.')
        time.sleep(1)

      else:
        print('Du har nog skrivit fel, försök igen')
        choice = input('Vill du öppna väskan? \na) Ja b) Nej ').lower()

      print('Du går tillbaka till korsningen.')
      time.sleep(1)

      choose_path = input('a) Höger b) Vänster c) Rakt fram ').lower()


    elif choose_path == 'b':
      print('Du går längs en liten bäck.')
      time.sleep(1)
      print('Ett träd lutar över stigen.')
      time.sleep(1)

      if 'rep' in inventory:
        choice = input('Vill du klättra upp i trädet? \na) Ja b) Nej ').lower()

        if choice == 'a':
          print('Du hittar några nötter.')
          inventory.append('nötter')
          time.sleep(1)

        elif choice == 'b':
          print('Du låter bli att klättra.')
          time.sleep(1)

        else:
          print('Du har nog skrivit fel, försök igen')
          choice = input('Vill du klättra upp i trädet? \na) Ja b) Nej ').lower()

      else:
        print('Trädet är för högt att klättra.')
        time.sleep(1)

      print('Stigen leder till en liten glänta.')
      time.sleep(1)
      # Björnen stoppar spelaren och ställer en fråga
      print('Plötsligt kliver en stor björn fram.')
      time.sleep(2)
      print('"Om du vill passera måste du svara på min fråga", säger björnen.')
      time.sleep(2)
      print('\nVad äter jag mest av?') 
      print('a) Fisk')
      print('b) Bär')
      print('c) Löv')

      answer = input('Ditt svar: ').lower() # Svarar spelaren rätt får de passera

      if answer == 'b':
        print('Björnen nickar och flyttar sig.')
        time.sleep(1)

        secret_path = 1

      else:
        print('Björnen skakar på huvudet.')
        time.sleep(1)

        print('Du backar tillbaka.')
        time.sleep(1)

        choose_path = input('a) Höger b) Vänster c) Rakt fram ').lower()


    elif choose_path == 'c':
      print('Stigen försvinner i tät skog.')
      time.sleep(1)

      print('Du går tillbaka.')
      time.sleep(1)

      choose_path = input('a) Höger b) Vänster c) Rakt fram ').lower()

    else:
      print('Du har nog skrivit fel, försök igen.')
      choose_path = input('a) Höger b) Vänster c) Rakt fram ').lower()

  print('Du har klarat björnens uppgift.')

# Tredje området där spelaren måste hjälpa en lappuppgla för att ta sig vidare
def the_third_path():
  secret_path = 0
  owl_item = 0

  while secret_path == 0:
    check_timer()

    print('\nDu går längre in i skogen.')
    time.sleep(1)
    print('Du hör ett dovt hoande från ett träd.')
    time.sleep(1)

    # Spelaren måstte hitta ugglans fjäder 
    if owl_item == 0:
      print('En stor lappuggla sitter på en gren.')
      time.sleep(1)
      print('"Jag tappade en fjäder", säger ugglan.')
      time.sleep(1)
      print('"Kan du hitta den åt mig?"')
      time.sleep(1)

    elif owl_item == 1:
      print('Du kommer tillbaka till trädet där ugglan sitter.')
      time.sleep(1)

      # Har spelaren fjädern så ges den till ugglan och man kan passera
      if 'uggelfjäder' in inventory:
        print('Du ger fjädern till ugglan.')
        time.sleep(1)
        print('Ugglan nickar.')
        time.sleep(1)
        print('"Tack. Nu kan du fortsätta din resa."')
        time.sleep(1)

        secret_path = 1

      else:
        print('"Du har inte hittat min fjäder än", säger ugglan.')
        time.sleep(1)

    if secret_path == 0:
      print('\nStigen delar sig.')
      time.sleep(1)

      choose_path = input('a) Höger b) Vänster c) Rakt fram ').lower()

      if choose_path == 'a':

        print('Du går genom tät skog.')
        time.sleep(1)
        print('Under en buske ligger något.')
        time.sleep(1)

        choice = input('Vill du titta? \na) Ja b) Nej ').lower()

        if choice == 'a':
          print('Du hittar en gammal kompass.')
          inventory.append('kompass')
          time.sleep(1)

        elif choice == 'b':
          print('Du går vidare.')
          time.sleep(1)

        print('Du går tillbaka till trädet.')
        time.sleep(1)

        owl_item = 1


      elif choose_path == 'b':

        print('Du går uppför en liten kulle.')
        time.sleep(1)
        print('På marken ligger flera fjädrar.')
        time.sleep(1)

        choice = input('Vill du plocka upp en fjäder? \na) Ja b) Nej ').lower()  # Spelaren kan välja att plocka upp fjärden

        if choice == 'a':
          print('Du plockar upp en stor uggelfjäder.') 
          inventory.append('uggelfjäder')
          time.sleep(1)

        elif choice == 'b':
          print('Du låter fjädrarna ligga.')
          time.sleep(1)

        print('Du går tillbaka till trädet.')
        time.sleep(1)

        owl_item = 1


      elif choose_path == 'c':

        print('Du går längs en mörk stig.')
        time.sleep(1)
        print('Du hittar en gammal stubbe.')
        time.sleep(1)

        choice = input('Vill du undersöka stubben? \na) Ja b) Nej ').lower()

        if choice == 'a':
          print('Du hittar några svampar.')
          inventory.append('svampar')
          time.sleep(1)

        elif choice == 'b':
          print('Du går vidare.')
          time.sleep(1)

        print('Du går tillbaka till trädet.')
        time.sleep(1)

        owl_item = 1

      else:
        print('Du har nog skrivit fel, försök igen.')

  print('Du har hjälpt lappugglan och kan fortsätta vidare.')

# Sista området där spelaren möter älgen och hittar hunden, ifall de lyckas passera
def the_forth_path():
  global dog_found
  secret_path = 0
  met_moose = 0

  while secret_path == 0:
    check_timer()

    print('\nDu kommer till en lugn del av skogen.')
    time.sleep(1)
    print('Mellan träden står en stor älg.')
    time.sleep(1)

    # Älgen vill ha mat innan de hjälper spelarn
    if met_moose == 0:
      print('Älgen tittar på dig.')
      time.sleep(1)
      print('"Jag är hungrig", säger den.')
      time.sleep(1)
      print('"Om du hittar något jag kan äta kan jag visa dig vägen vidare."')
      time.sleep(1)

    # Har spelaren mat så kan de få hjälp av älgen
    elif met_moose == 1:
      print('Du kommer tillbaka till älgen.')
      time.sleep(1)

      if 'äpplen' in inventory or 'blåbär' in inventory:
        print('Du ger något att äta till älgen.')
        time.sleep(1)
        print('Älgen nickar långsamt.')
        time.sleep(1)
        print('"Tack. Jag ska visa dig en hemlig stig."')
        time.sleep(1)

        secret_path = 1

      else:
        print('"Du har inget jag vill äta", säger älgen.')
        time.sleep(1)

    if secret_path == 0:

      print('\nStigen delar sig.')
      time.sleep(1)

      choose_path = input('a) Höger b) Vänster c) Rakt fram ')

      if choose_path == 'a':
        print('Du går genom några täta buskar.')
        time.sleep(1)
        print('På marken ligger några äpplen.')
        time.sleep(1)

        choice = input('Vill du plocka upp dem? \na) Ja b) Nej ')

        if choice == 'a':
          print('Du plockar upp några äpplen.')
          inventory.append('äpplen')
          time.sleep(1)

        elif choice == 'b':
          print('Du låter dem ligga.')
          time.sleep(1)

        print('Du går tillbaka till älgen.')
        time.sleep(1)

        met_moose = 1


      elif choose_path == 'b':
        print('Du går upp på en liten kulle.')
        time.sleep(1)
        print('Du hittar en gammal pinne.')
        time.sleep(1)

        choice = input('Vill du ta pinnen? \na) Ja b) Nej ').lower()

        if choice == 'a':
          print('Du lägger pinnen i din ryggsäck.')
          inventory.append('pinne')
          time.sleep(1)

        elif choice == 'b':
          print('Du låter pinnen ligga.')
          time.sleep(1)

        print('Du går tillbaka till älgen.')
        time.sleep(1)

        met_moose = 1


      elif choose_path == 'c':
        print('Du går mot en liten glänta.')
        time.sleep(1)
        print('Där växer några blåbär.')
        time.sleep(1)

        choice = input('Vill du plocka blåbär? \na) Ja b) Nej ').lower()

        if choice == 'a':
          print('Du plockar några blåbär.')
          inventory.append('blåbär')
          time.sleep(1)

        elif choice == 'b':
          print('Du går vidare.')
          time.sleep(1)

        print('Du går tillbaka till älgen.')
        time.sleep(1)

        met_moose = 1

      else:
        print('Du har nog skrivit fel, försök igen.')

  print('Älgen visar dig en hemlig stig vidare genom skogen.')
  time.sleep(2)
  print('\nDu ser Lingon, hon står framför dig. Det verkar som att älgen har skyddat henne')
  time.sleep(2)

  # Hunden hittas och spelet kan avslutas
  dog_found = 1
  print('Du har klarat det, du hittade Lingon.')
  print('Grattis du har vunnit!')

start()
inventory = choose_items()  

the_first_path()
the_second_path()
the_third_path()
the_forth_path()

