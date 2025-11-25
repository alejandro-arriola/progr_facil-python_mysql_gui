columnas = [
    {
        'name': 'id',
        'type': 'INT',
        'length': 10,
        'primary_key': True,
        'auto_increment': True,
        'not_null': True
    },
    {
        'name': 'nombre',
        'type': 'VARCHAR',
        'length': 32,
        'primary_key': False,
        'auto_increment': False,
        'not_null': True
    },
    {
        'name': 'url_image',
        'type': 'VARCHAR',
        'length': 255,
        'primary_key': False,
        'auto_increment': False,
        'not_null': False
    }
]