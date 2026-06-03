class SessionService:
    _user_id = None
    _username = None

    @staticmethod
    def login(user_id, username):
        SessionService._user_id = user_id
        SessionService._username = username

    @staticmethod
    def logout():
        SessionService._user_id = None
        SessionService._username = None

    @staticmethod
    def get_user_id():
        return SessionService._user_id

    @staticmethod
    def get_username():
        return SessionService._username

    @staticmethod
    def is_logged_in():
        return SessionService._user_id is not None