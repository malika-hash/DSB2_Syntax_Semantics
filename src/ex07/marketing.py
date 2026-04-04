import sys

def marketing():
    clients = [
               'andrew@gmail.com', 
               'jessica@gmail.com', 
               'ted@mosby.com', 
               'john@snow.is', 
               'bill_gates@live.com', 
               'mark@facebook.com', 
               'elon@paypal.com', 
               'jessica@gmail.com'
               ]
    participants = [
               'walter@heisenberg.com', 
               'vasily@mail.ru', 
               'pinkman@yo.org', 
               'jessica@gmail.com', 
               'elon@paypal.com', 
               'pinkman@yo.org', 
               'mr@robot.gov', 
               'eleven@yahoo.com'
               ]
    recipients = [
               'andrew@gmail.com', 
               'jessica@gmail.com', 
               'john@snow.is'
               ]

    if len(sys.argv) != 2:
        raise Exception("Faqat bitta argument kiriting")

    task = sys.argv[1]
    c_set, p_set, r_set = set(clients), set(participants), set(recipients)

    if task == 'call_center':
        print(list(c_set - r_set))
    elif task == 'potential_clients':
        print(list(p_set - c_set))
    elif task == 'loyalty_program':
        print(list(c_set - p_set))
    else:
        raise Exception("Nomalum vazifa!")

if __name__ == '__main__':
    marketing()