class Email:
    def __init__(self, from_email, to_email, subject, body):
        self.from_email = from_email
        self.to_email = to_email
        self.subject = subject
        self.body = body

    def get_sender(self):
        return self.from_email

    def get_recipient(self):
        return self.to_email

    def get_subject(self):
        return self.subject

    def get_body(self):
        return self.body


class EmailAccount:
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.mailbox = []

    def receive_email(self, email):
        self.mailbox.append(email)

    def delete_email(self, subject):
        for email in self.mailbox:
            if email.subject == subject:
                self.mailbox.remove(email)
                print("The message is deleted!")
                return True
        print("Message not found")
        return False

    def list_emails(self):
        if not self.mailbox:
            print("There is no message")
            return
        for email in self.mailbox:
            print(email.subject)


class EmailManager:
    def __init__(self):
        self._accounts = {}
        self.__total_emails = 0

    def create_account(self, username, email):
        if username in self._accounts:
            print("The username already exists!")
            return False
        self._accounts[username] = EmailAccount(username, email)
        return True

    def get_total_emails(self):
        return self.__total_emails

    def send_email(self, from_username, to_username, subject, body):
        if from_username not in self._accounts:
            print("The sender account is not valid")
            return False
        if to_username not in self._accounts:
            print("The recipient account is not valid")
            return False
        sender = self._accounts[from_username]
        receiver = self._accounts[to_username]
        email = Email(sender.email, receiver.email, subject, body)
        receiver.receive_email(email)
        self.__total_emails += 1
        print("Email sent")
        return True

    def delete_email(self, username, subject):
        if username not in self._accounts:
            print("User not found")
            return False
        deleted = self._accounts[username].delete_email(subject)
        if deleted:
            self.__total_emails -= 1
        return deleted

    def list_emails(self, username):
        if username not in self._accounts:
            print("Invalid username")
            return
        self._accounts[username].list_emails()


if __name__ == "__main__":
    manager = EmailManager()
    manager.create_account("Lilit", "lilit@example.com")
    manager.create_account("Nelly", "nelly@example.com")
    manager.send_email("Lilit", "Nelly", "URGENT", "It is time to prepare for midterms :(")
    manager.list_emails("Nelly")
    manager.delete_email("Nelly", "URGENT")
