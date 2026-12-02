"""Directly edit the lab database using Python's built-in sqlite3 module."""

import sqlite3
from datetime import date
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / 'blog' / 'db.sqlite3'


def main():
    if not DB_PATH.exists():
        raise SystemExit(f'База данных не найдена: {DB_PATH}. Сначала выполните миграции.')

    with sqlite3.connect(DB_PATH) as connection:
        articles = connection.execute(
            'SELECT id FROM articles_article ORDER BY id LIMIT 2'
        ).fetchall()
        if len(articles) < 2:
            raise SystemExit('Нужно создать минимум две статьи через админку перед запуском скрипта.')

        first_id, second_id = articles[0][0], articles[1][0]
        author = connection.execute(
            'SELECT id FROM auth_user ORDER BY id LIMIT 1'
        ).fetchone()
        if author is None:
            raise SystemExit('В базе нет пользователей. Сначала создайте суперпользователя.')

        connection.execute(
            'UPDATE articles_article SET text = ? WHERE id = ?',
            ('Текст этой статьи изменён напрямую в SQLite.', first_id),
        )
        second_title = connection.execute(
            'SELECT title FROM articles_article WHERE id = ?', (second_id,)
        ).fetchone()[0]
        if not second_title.endswith(' (изменено в SQLite)'):
            connection.execute(
                'UPDATE articles_article SET title = title || ? WHERE id = ?',
                (' (изменено в SQLite)', second_id),
            )

        new_title = 'Статья, добавленная напрямую в SQLite'
        already_added = connection.execute(
            'SELECT 1 FROM articles_article WHERE title = ?', (new_title,)
        ).fetchone()
        if not already_added:
            connection.execute(
                '''INSERT INTO articles_article (title, author_id, text, created_date)
                   VALUES (?, ?, ?, ?)''',
                (
                    new_title,
                    author[0],
                    'Эта запись создана прямым SQL-запросом к базе данных SQLite.',
                    date.today().isoformat(),
                ),
            )

    print('Готово: текст первой и заголовок второй статьи обновлены; новая запись добавлена (либо уже была создана ранее).')
    print(f'База данных: {DB_PATH}')


if __name__ == '__main__':
    main()
