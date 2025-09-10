document.getElementById('start-btn').addEventListener('click', async () => {
    const status = document.getElementById('status');
    const output = document.getElementById('output');

    status.textContent = 'Mendengarkan...';
    const response = await fetch('/recognize', { method: 'POST' });
    const data = await response.json();

    if (data.status === 'success') {
        output.value = data.result;
        status.textContent = 'Pengolahan selesai.';
    } else {
        output.value = '';
        status.textContent = 'Gagal: ' + data.result;
    }
});

document.getElementById('save-btn').addEventListener('click', async () => {
    const text = document.getElementById('output').value;
    const filename = document.getElementById('filename').value || 'output.txt';

    if (text) {
        const formData = new FormData();
        formData.append('text', text);
        formData.append('filename', filename);

        const response = await fetch('/save', {
            method: 'POST',
            body: new URLSearchParams(formData)
        });
        const data = await response.json();

        alert(data.message);
    } else {
        alert('Tidak ada teks untuk disimpan.');
    }
});