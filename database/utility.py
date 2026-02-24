from database.init_db import database_config, cursor

# add user function
def addUser(username: str, email: str, password: str):
    try:
        add_user_query = """
            INSERT INTO USERS (USERNAME, EMAIL, PASSWORD)
            VALUES (?, ?, ?);
        """
        cursor.execute(add_user_query, (username, email, password))
        database_config.commit()
        return True
    except Exception as e:
        return f"Something wrong in database/utility.py: {e}"


# check user exists in users table
def checkUserStatus(username: str):
    try:
        check_user_query = """
            SELECT USERID FROM USERS 
            WHERE EMAIL = ?;
        """
        cursor.execute(check_user_query, (username,))
        userid = cursor.fetchone()
        return True if userid else False
    except Exception as e:
        return f"Something wrong in database/utility.py: {e}"


# get password from db
def getPassowordFromDB(username: str):
    try:
        check_user_query = """
            SELECT PASSWORD FROM USERS 
            WHERE EMAIL = ?;
        """
        cursor.execute(check_user_query, (username,))
        result = cursor.fetchone()
        return result[0] if result else None
    except Exception as e:
        return f"Something wrong in database/utility.py: {e}"


# update password in database
def updatePassword(email: str, password: str):
    try:
        update_password_query = """
            UPDATE USERS SET PASSWORD = ?
            WHERE EMAIL = ?;
        """
        cursor.execute(update_password_query, (password, email))
        if cursor.rowcount == 1:
            database_config.commit()
            return True
        else:
            database_config.rollback()
            return False
    except Exception as e:
        return f"Something wrong in database/utility.updatePassword: {e}"


# add notes
def addNotesInDB(email: str, title: str, content: str):
    try:
        # get userid
        get_userid_query = """
            SELECT USERID FROM USERS WHERE EMAIL = ?;
        """
        cursor.execute(get_userid_query, (email,))
        result = cursor.fetchone()
        
        if not result:
            return False
        
        userid = result[0]

        add_notes_query = """
            INSERT INTO NOTES (USERID, EMAIL, TITLE, CONTENT)
            VALUES (?, ?, ?, ?);
        """
        cursor.execute(add_notes_query, (userid, email, title, content))
        database_config.commit()
        return True
    except Exception as e:
        database_config.rollback()
        return f"Something wrong in database/utility.py: {e}"