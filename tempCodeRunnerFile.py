  elif c.lower().startswith("say "):
    msg, person = parse_message(c)
    if msg and person:
        person = person.lower().strip()   
        
        if person in phone.num:
            kit.sendwhatmsg_instantly(
                phone.num[person],
                msg,
                wait_time=20,
                tab_close=True,
                close_time=3
            )
            speak(f"Sending message '{msg}' to {person}")
        else:
            speak(f"Sorry, I don't have {person}'s number saved.")