"""
Comando de gerenciamento para criar a tabela core_fotopet se ela não existir.
Execute: python manage.py fix_fotopet_table
"""
from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = 'Cria a tabela core_fotopet se ela não existir'

    def handle(self, *args, **options):
        with connection.cursor() as cursor:
            # Verificar se a tabela existe
            cursor.execute("""
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name='core_fotopet'
            """)
            table_exists = cursor.fetchone()
            
            if table_exists:
                # Verificar se tem dados
                cursor.execute("SELECT COUNT(*) FROM core_fotopet")
                count = cursor.fetchone()[0]
                if count > 0:
                    self.stdout.write(
                        self.style.WARNING(
                            f'Tabela core_fotopet já existe com {count} registros. '
                            'Não será recriada para evitar perda de dados.'
                        )
                    )
                    return
                else:
                    # Dropar a tabela se estiver vazia para recriar com estrutura correta
                    self.stdout.write('Tabela existe mas está vazia. Recriando com estrutura correta...')
                    cursor.execute("DROP TABLE core_fotopet")
                    # Dropar índice se existir
                    cursor.execute("""
                        SELECT name FROM sqlite_master 
                        WHERE type='index' AND name LIKE 'core_fotopet%'
                    """)
                    indexes = cursor.fetchall()
                    for idx in indexes:
                        cursor.execute(f"DROP INDEX IF EXISTS {idx[0]}")
            
            # Criar a tabela com a estrutura exata da migração
            cursor.execute("""
                CREATE TABLE "core_fotopet" (
                    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
                    "imagem" varchar(100) NOT NULL,
                    "principal" bool NOT NULL,
                    "data_upload" datetime NOT NULL,
                    "pet_id" bigint NOT NULL REFERENCES "core_pet" ("id") DEFERRABLE INITIALLY DEFERRED
                )
            """)
            # Criar o índice
            cursor.execute("""
                CREATE INDEX "core_fotopet_pet_id_78491050" ON "core_fotopet" ("pet_id")
            """)
            self.stdout.write(
                self.style.SUCCESS('Tabela core_fotopet criada com sucesso!')
            )

