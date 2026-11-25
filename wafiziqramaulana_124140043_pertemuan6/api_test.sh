#!/usr/bin/env bash
# Menjalankan seluruh skenario uji Matakuliah via cURL (macOS/Linux/Git Bash).
# Pakai:  bash api_test.sh        (server harus sudah jalan: pserve development.ini --reload)
BASE="${BASE:-http://localhost:6543}"
J='Content-Type: application/json'

req() {  # req "judul" curl-args...
  echo; echo "=== $1 ==="; shift
  curl -s -w "\n[HTTP %{http_code}]\n" "$@"
}

req "1. READ ALL"                   -X GET "$BASE/api/matakuliah"
req "2. READ ONE (id 1)"            -X GET "$BASE/api/matakuliah/1"

echo; echo "=== 3. CREATE ==="
OUT=$(curl -s -w "\n[HTTP %{http_code}]" -X POST "$BASE/api/matakuliah" -H "$J" \
  -d '{"kode_mk":"IF4999","nama_mk":"Kerja Praktik","sks":2,"semester":6}')
echo "$OUT"
NEW_ID=$(echo "$OUT" | grep -o '"id": *[0-9]*' | head -1 | grep -o '[0-9]*$')

req "4. VALIDASI 400 (tanpa kode_mk)" -X POST "$BASE/api/matakuliah" -H "$J" \
  -d '{"nama_mk":"Tanpa Kode","sks":3,"semester":3}'
req "5. VALIDASI 400 (sks = 0)"       -X POST "$BASE/api/matakuliah" -H "$J" \
  -d '{"kode_mk":"IF0000","nama_mk":"SKS Nol","sks":0,"semester":3}'
req "6. VALIDASI 400 (kode duplikat)" -X POST "$BASE/api/matakuliah" -H "$J" \
  -d '{"kode_mk":"IF4999","nama_mk":"Duplikat","sks":2,"semester":6}'
req "7. UPDATE (id $NEW_ID)"          -X PUT "$BASE/api/matakuliah/$NEW_ID" -H "$J" \
  -d '{"nama_mk":"Kerja Praktik Industri","sks":3}'
req "8. DELETE (id $NEW_ID)"          -X DELETE "$BASE/api/matakuliah/$NEW_ID"
req "9. NOT FOUND 404 (id $NEW_ID)"   -X GET "$BASE/api/matakuliah/$NEW_ID"
