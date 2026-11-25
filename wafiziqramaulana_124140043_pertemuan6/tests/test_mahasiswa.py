VALID = {
    'nim': '67890',
    'nama': 'Ahmad Fadli',
    'jurusan': 'Teknik Elektro',
    'tanggal_lahir': '2001-11-05',
    'alamat': 'Jl. Mawar No. 10, Surabaya',
}


def test_crud_mahasiswa(testapp):
    # CREATE
    res = testapp.post_json('/api/mahasiswa', VALID, status=200)
    id_baru = res.json['mahasiswa']['id']
    assert res.json['mahasiswa']['tanggal_lahir'] == '2001-11-05'

    # READ
    assert len(testapp.get('/api/mahasiswa', status=200).json['mahasiswas']) == 1
    testapp.get(f'/api/mahasiswa/{id_baru}', status=200)

    # UPDATE
    res = testapp.put_json(f'/api/mahasiswa/{id_baru}', {'jurusan': 'Informatika Medis'}, status=200)
    assert res.json['mahasiswa']['jurusan'] == 'Informatika Medis'

    # DELETE
    testapp.delete(f'/api/mahasiswa/{id_baru}', status=200)
    testapp.get(f'/api/mahasiswa/{id_baru}', status=404)


def test_create_tanpa_nim_400(testapp):
    res = testapp.post_json('/api/mahasiswa',
                            {'nama': 'Mahasiswa Tanpa NIM', 'jurusan': 'Informatika'}, status=400)
    assert res.json == {'error': 'Field nim wajib diisi!'}


def test_create_tanggal_salah_400(testapp):
    testapp.post_json('/api/mahasiswa', {**VALID, 'tanggal_lahir': '05-11-2001'}, status=400)


def test_create_nim_duplikat_400(testapp):
    testapp.post_json('/api/mahasiswa', VALID, status=200)
    testapp.post_json('/api/mahasiswa', VALID, status=400)


def test_detail_tidak_ditemukan_404(testapp):
    testapp.get('/api/mahasiswa/999', status=404)
