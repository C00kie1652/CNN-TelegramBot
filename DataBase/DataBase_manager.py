import sqlite3


class DataBase:
    def __init__(self, file='DataBase/users_tg_bot.db'):  # TODO
        self.__connection = sqlite3.connect(file, check_same_thread=False)
        self.__cursor = self.__connection.cursor()

    def create_table_users(self):
        query_create = '''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL UNIQUE,
            first_name TEXT,
            last_name TEXT,
            username TEXT,
            language_code TEXT
        )
        '''
        self.__cursor.execute(query_create)
        self.__connection.commit()

    def create_table_blacklist(self):
        query_create = '''
            CREATE TABLE IF NOT EXISTS blacklist(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                black_list_status TEXT,
                FOREIGN KEY (user_id) REFERENCES users (user_id),
                UNIQUE (user_id)
        )
        '''
        self.__cursor.execute(query_create)
        self.__connection.commit()

    def create_table_admins(self):
        query_create = '''
            CREATE TABLE IF NOT EXISTS admins(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                admin_status TEXT,
                FOREIGN KEY (user_id) REFERENCES users (user_id),
                UNIQUE (user_id)
        )
        '''
        self.__cursor.execute(query_create)
        self.__connection.commit()

    def save_user(self, user):
        query_create = '''
            INSERT OR IGNORE INTO users (user_id, first_name, last_name, username, language_code)
            VALUES (?, ?, ?, ?, ?)
            '''
        self.__cursor.execute(query_create,
                              (user.id, user.first_name, user.last_name, user.username, user.language_code))
        self.__connection.commit()

    def save_black_list(self, user_id, black_list_status):
        query_create = '''
            INSERT OR IGNORE INTO blacklist (user_id, black_list_status)
            VALUES (?, ?)
            '''
        self.__cursor.execute(query_create, (user_id, black_list_status))
        self.__connection.commit()

    def save_admin(self, user_id, admin_status):
        query_create = '''
             INSERT OR IGNORE INTO admins (user_id, admin_status)
             VALUES (?, ?)
             '''
        self.__cursor.execute(query_create,
                              (user_id, admin_status))
        self.__connection.commit()

    def set_admin(self, admin_status, user_id):
        query_create = '''
            UPDATE admins SET admin_status = ?
            WHERE user_id = ?
            '''
        self.__cursor.execute(query_create, (admin_status, user_id))
        self.__connection.commit()

    def give_black_list(self, black_list, user_id):
        query_create = '''
            UPDATE black_list_status SET black_list = ?
            WHERE user_id = ?
        '''
        self.__cursor.execute(query_create, (black_list, user_id))
        self.__connection.commit()

    def get_admin_status(self, user_id):
        query_create = '''
                SELECT admin_status FROM admins
                WHERE user_id = ?
                '''
        self.__cursor.execute(query_create, user_id)
        return self.__cursor.fetchall()

    def get_black_list(self, user_id):
        query_create = '''
                    SELECT black_list_status FROM black_list
                    WHERE user_id = ?
                    '''
        self.__cursor.execute(query_create, user_id)
        self.__connection.commit()
