VALID = {'kode_mk': 'IF2110', 'nama_mk': 'Pemrograman Web', 'sks': 3, 'semester': 3}


def buat(testapp, **override):
    data = {**VALID, **override}
    return testapp.post_json('/api/matakuliah', data, status=200)


def test_list_kosong(testapp):
    res = testapp.get('/api/matakuliah', status=200)
    assert res.json == {'matakuliahs': []}


def test_create_dan_read(testapp):
    res = buat(testapp)
    assert res.json['success'] is True
    id_baru = res.json['matakuliah']['id']

    detail = testapp.get(f'/api/matakuliah/{id_baru}', status=200)
    assert detail.json['matakuliah']['kode_mk'] == 'IF2110'

    daftar = testapp.get('/api/matakuliah', status=200)
    assert len(daftar.json['matakuliahs']) == 1


def test_create_field_wajib_hilang_400(testapp):
    for field in ('kode_mk', 'nama_mk', 'sks', 'semester'):
        data = {k: v for k, v in VALID.items() if k != field}
        res = testapp.post_json('/api/matakuliah', data, status=400)
        assert field in res.json['error']


def test_create_sks_atau_semester_tidak_valid_400(testapp):
    for field in ('sks', 'semester'):
        for nilai in (0, -1, 'abc', 2.5, True):
            testapp.post_json('/api/matakuliah', {**VALID, field: nilai}, status=400)


def test_create_kode_duplikat_400(testapp):
    buat(testapp)
    res = testapp.post_json('/api/matakuliah', VALID, status=400)
    assert 'sudah terdaftar' in res.json['error']


def test_create_body_bukan_json_400(testapp):
    testapp.post('/api/matakuliah', 'bukan json',
                 headers={'Content-Type': 'application/json'}, status=400)


def test_detail_tidak_ditemukan_404(testapp):
    res = testapp.get('/api/matakuliah/999', status=404)
    assert 'tidak ditemukan' in res.json['error']


def test_update(testapp):
    id_baru = buat(testapp).json['matakuliah']['id']
    res = testapp.put_json(f'/api/matakuliah/{id_baru}',
                           {'nama_mk': 'Pengembangan Aplikasi Web', 'sks': 4}, status=200)
    assert res.json['matakuliah']['nama_mk'] == 'Pengembangan Aplikasi Web'
    assert res.json['matakuliah']['sks'] == 4
    assert res.json['matakuliah']['kode_mk'] == 'IF2110'  # tidak berubah


def test_update_nilai_tidak_valid_400(testapp):
    id_baru = buat(testapp).json['matakuliah']['id']
    testapp.put_json(f'/api/matakuliah/{id_baru}', {'sks': 0}, status=400)


def test_update_tidak_ditemukan_404(testapp):
    testapp.put_json('/api/matakuliah/999', {'sks': 3}, status=404)


def test_delete_lalu_404(testapp):
    id_baru = buat(testapp).json['matakuliah']['id']
    res = testapp.delete(f'/api/matakuliah/{id_baru}', status=200)
    assert res.json['success'] is True
    testapp.get(f'/api/matakuliah/{id_baru}', status=404)


def test_delete_tidak_ditemukan_404(testapp):
    testapp.delete('/api/matakuliah/999', status=404)
