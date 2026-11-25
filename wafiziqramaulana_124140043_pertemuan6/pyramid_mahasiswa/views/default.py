from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
def home(request):
    """Halaman awal: ringkasan endpoint API yang tersedia"""
    return {
        'aplikasi': 'RESTful API Mahasiswa & Matakuliah (Pyramid + PostgreSQL)',
        'endpoints': {
            'mahasiswa': '/api/mahasiswa',
            'matakuliah': '/api/matakuliah',
        },
    }
