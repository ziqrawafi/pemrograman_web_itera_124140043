from pyramid.view import view_config
from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPNotFound,
)

from ..models import Matakuliah

TEXT_FIELDS = ('kode_mk', 'nama_mk')
INT_FIELDS = ('sks', 'semester')


# ---------- fungsi bantu ----------

def _bad_request(message):
    return HTTPBadRequest(json_body={'error': message})


def _not_found(matakuliah_id):
    return HTTPNotFound(json_body={
        'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'})


def _positive_int(value):
    """Mengembalikan bilangan bulat > 0, atau None jika nilai tidak valid."""
    if isinstance(value, bool):          # True/False bukan angka yang sah
        return None
    if isinstance(value, int):
        number = value
    elif isinstance(value, str) and value.strip().isdigit():
        number = int(value.strip())
    else:
        return None
    return number if number > 0 else None


def _clean_payload(data, require_all):
    """Validasi payload JSON.

    require_all=True  -> dipakai POST: keempat field wajib ada.
    require_all=False -> dipakai PUT : hanya field yang dikirim yang divalidasi.
    Mengembalikan (data_bersih, pesan_error).
    """
    clean = {}

    for field in TEXT_FIELDS:
        if field in data:
            value = data[field]
            if not isinstance(value, str) or not value.strip():
                return None, f'Field {field} wajib diisi dan berupa teks!'
            clean[field] = value.strip()
        elif require_all:
            return None, f'Field {field} wajib diisi!'

    for field in INT_FIELDS:
        if field in data:
            number = _positive_int(data[field])
            if number is None:
                return None, f'Field {field} harus berupa bilangan bulat positif (lebih dari 0)!'
            clean[field] = number
        elif require_all:
            return None, f'Field {field} wajib diisi!'

    return clean, None


def _read_json(request):
    """Mengambil body JSON berupa objek. Mengembalikan (data, pesan_error)."""
    try:
        data = request.json_body
    except ValueError:
        return None, 'Body request bukan JSON yang valid'
    if not isinstance(data, dict):
        return None, 'Body harus berupa objek JSON'
    return data, None


# ---------- views ----------

# 1. READ ALL: Menampilkan daftar seluruh mata kuliah
@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request):
    """View untuk mengambil semua data mata kuliah"""
    dbsession = request.dbsession
    rows = dbsession.query(Matakuliah).order_by(Matakuliah.id.asc()).all()
    return {'matakuliahs': [m.to_dict() for m in rows]}


# 2. READ ONE: Menampilkan detail satu mata kuliah berdasarkan ID
@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    """View untuk melihat detail satu mata kuliah berdasarkan ID di URL"""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']
    matakuliah = dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()

    if matakuliah is None:
        return _not_found(matakuliah_id)

    return {'matakuliah': matakuliah.to_dict()}


# 3. CREATE: Menambahkan data mata kuliah baru
@view_config(route_name='matakuliah_add', request_method='POST', renderer='json')
def matakuliah_add(request):
    """View untuk menambahkan mata kuliah baru dari payload JSON"""
    json_data, error = _read_json(request)
    if error:
        return _bad_request(error)

    clean, error = _clean_payload(json_data, require_all=True)
    if error:
        return _bad_request(error)

    dbsession = request.dbsession

    # kode_mk harus unik
    if dbsession.query(Matakuliah).filter_by(kode_mk=clean['kode_mk']).first():
        return _bad_request(f"Kode mata kuliah {clean['kode_mk']} sudah terdaftar")

    matakuliah = Matakuliah(**clean)
    dbsession.add(matakuliah)
    # Flush agar INSERT dieksekusi dan nilai id (autoincrement) langsung terisi
    dbsession.flush()

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


# 4. UPDATE: Mengubah data mata kuliah yang sudah ada
@view_config(route_name='matakuliah_update', request_method='PUT', renderer='json')
def matakuliah_update(request):
    """View untuk mengupdate data mata kuliah berdasarkan ID"""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']

    matakuliah = dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()
    if matakuliah is None:
        return _not_found(matakuliah_id)

    json_data, error = _read_json(request)
    if error:
        return _bad_request(error)

    clean, error = _clean_payload(json_data, require_all=False)
    if error:
        return _bad_request(error)

    if 'kode_mk' in clean:
        duplikat = dbsession.query(Matakuliah).filter(
            Matakuliah.kode_mk == clean['kode_mk'],
            Matakuliah.id != matakuliah.id).first()
        if duplikat:
            return _bad_request(f"Kode mata kuliah {clean['kode_mk']} sudah terdaftar")

    for field, value in clean.items():
        setattr(matakuliah, field, value)

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


# 5. DELETE: Menghapus data mata kuliah
@view_config(route_name='matakuliah_delete', request_method='DELETE', renderer='json')
def matakuliah_delete(request):
    """View untuk menghapus mata kuliah berdasarkan ID"""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']

    matakuliah = dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()
    if matakuliah is None:
        return _not_found(matakuliah_id)

    dbsession.delete(matakuliah)

    return {'success': True, 'message': f'Matakuliah dengan ID {matakuliah_id} berhasil dihapus'}
