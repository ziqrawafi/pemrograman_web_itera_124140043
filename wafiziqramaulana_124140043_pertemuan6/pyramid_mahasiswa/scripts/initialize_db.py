import argparse
import sys
from datetime import date

from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from .. import models


def setup_models(dbsession):
    """Menambahkan data awal (seeding) mahasiswa & mata kuliah ke database.

    Aman dijalankan berulang kali: data yang sudah ada (NIM / kode MK sama)
    tidak akan dimasukkan lagi.
    """
    # ----- Seeding Mahasiswa -----
    data_mahasiswa = [
        dict(nim='12345', nama='Budi Santoso', jurusan='Teknik Informatika',
             tanggal_lahir=date(2000, 5, 15), alamat='Jl. Merdeka No. 123, Bandung'),
        dict(nim='54321', nama='Siti Aminah', jurusan='Sistem Informasi',
             tanggal_lahir=date(2001, 8, 22), alamat='Jl. Mawar No. 45, Jakarta'),
    ]
    for item in data_mahasiswa:
        sudah_ada = dbsession.query(models.Mahasiswa).filter_by(nim=item['nim']).first()
        if not sudah_ada:
            dbsession.add(models.Mahasiswa(**item))

    # ----- Seeding Matakuliah (minimal 3 data) -----
    data_matakuliah = [
        dict(kode_mk='IF2110', nama_mk='Pemrograman Web', sks=3, semester=3),
        dict(kode_mk='IF3140', nama_mk='Basis Data', sks=4, semester=5),
        dict(kode_mk='IF2210', nama_mk='Struktur Data', sks=3, semester=3),
        dict(kode_mk='IF3170', nama_mk='Inteligensi Buatan', sks=3, semester=5),
    ]
    for item in data_matakuliah:
        sudah_ada = dbsession.query(models.Matakuliah).filter_by(kode_mk=item['kode_mk']).first()
        if not sudah_ada:
            dbsession.add(models.Matakuliah(**item))


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'config_uri',
        help='Configuration file, e.g., development.ini',
    )
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)

    try:
        with env['request'].tm:
            dbsession = env['request'].dbsession
            setup_models(dbsession)
        print("Berhasil memasukkan data seeding awal mahasiswa & matakuliah!")
    except OperationalError:
        print("Pyramid gagal terhubung ke database SQL.")
        print("Pastikan service PostgreSQL berjalan dan connection string di development.ini benar.")
    finally:
        env['closer']()


if __name__ == '__main__':
    main()
