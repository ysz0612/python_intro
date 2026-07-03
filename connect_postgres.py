import pandas as pd
from sqlalchemy import create_engine, text
engine = create_engine('postgresql://ysz0612:12345@localhost:5432/mydb')

table = [
    {"name": "John", "age": 28},
    {"name": "Smith", "age": 27},
    {"name": "Michael", "age": 25 },
    {"name": "Victor", "age": 30}
]


if __name__ == '__main__':

    sql = text('''
        delete from scores casade;
    ''')
    with engine.connect() as conn:
        conn.execute(sql)
        conn.commit()
        exit()

    sql = text('''
        update scores set english = 100 where name = 'Peter';
    ''')
    with engine.connect() as conn:
        conn.execute(sql)
        conn.commit()
        exit()

    sql = text('''
        insert into scores(name, english, korean) values ('Peter', 90, 80);
    ''')
    with engine.connect() as conn:
        conn.execute(sql)
        conn.commit()
        exit()

    sql='''
        create table if not exists scores(
            id serial primary key,
            name varchar(20),
            english integer,
            korean integer
        );
    '''
    with engine.connect() as conn:
        conn.execute(text(sql))
        conn.commit()
    exit()


    students = pd.DataFrame(table)
    students.to_sql('student', con=engine, if_exists='append', index=False)
    students = pd.read_sql_table('student', con=engine)
    print(students)