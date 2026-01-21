from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    hasil = None
    error = None
    
    # Mengecek apakah ada request POST (saat tombol hitung ditekan)
    if request.method == 'POST':
        try:
            # Mengambil data dari form HTML
            angka1 = float(request.form['angka1'])
            angka2 = float(request.form['angka2'])
            operasi = request.form['operasi']

            # Logika perhitungan
            if operasi == 'tambah':
                hasil = angka1 + angka2
            elif operasi == 'kurang':
                hasil = angka1 - angka2
            elif operasi == 'kali':
                hasil = angka1 * angka2
            elif operasi == 'bagi':
                if angka2 == 0:
                    error = "Tidak bisa membagi dengan nol!"
                else:
                    hasil = angka1 / angka2
            
            # Memformat hasil agar tidak ada koma jika bulat (contoh: 5.0 jadi 5)
            if hasil is not None and hasil.is_integer():
                hasil = int(hasil)

        except ValueError:
            error = "Masukkan angka yang valid!"

    return render_template('index.html', hasil=hasil, error=error)

if __name__ == '__main__':
    app.run(debug=False)