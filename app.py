from flask import Flask, render_template, request
import sqlite3
from sqlite3 import Error

app = Flask(__name__)
DATABASE = 'yugioh.db'


def create_connection(db_file):
    """
    Creates a connection to the database
    :param db_file: the name of the file
    :return: connection - a connection to the database
    """
    try:
        connection = sqlite3.connect(db_file)
        return connection
    except Error as e:
        print(e)
    return None


def get_data_list(database, query, field_parameter=''):
    con = create_connection(database)
    cur = con.cursor()
    if field_parameter != '':
        cur.execute(query, (field_parameter,))
    else:
        cur.execute(query)
    tag_list = cur.fetchall()  # contains all the tags that fulfill the query command
    con.close()
    return tag_list


def get_types():
    con = create_connection(DATABASE)
    query = "SELECT DISTINCT type FROM html_tags ORDER BY type ASC"
    cur = con.cursor()
    cur.execute(query)
    types = cur.fetchall()

    for i in range(len(types)):
        types[i] = types[i][0]

    return types


@app.route('/')
def render_base():  # put application's code here
    return render_template("base.html")


@app.route('/cards')
def render_cards():
    query = "SELECT * FROM tbl_cards "
    cards = get_data_list(DATABASE, query)
    print(cards)
    return render_template("cards.html", cards=cards)


if __name__ == '__main__':
    app.run()
