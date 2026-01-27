const API = 'http://backend:5000/api';

async function reviewDoc() {
  const text = document.getElementById('docText').value;

  const res = await fetch(`${API}/review`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text })
  });

  const data = await res.json();
  document.getElementById('result').innerText =
    JSON.stringify(data, null, 2);
}
