/* ------------------------------------------------------------------
   Front‑end JavaScript
   - Loads services from the back‑end API
   - Sends contact‑form data to the API
------------------------------------------------------------------- */
document.addEventListener('DOMContentLoaded', () => {
    loadServices();

    const form = document.getElementById('contact-form');
    const result = document.getElementById('form-result');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const data = Object.fromEntries(new FormData(form));
        try {
            const resp = await fetch('/api/contact', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            const json = await resp.json();
            result.textContent = json.message;
            form.reset();
        } catch (err) {
            result.textContent = 'Error al enviar el mensaje.';
        }
    });
});

/* ------------------------------------------------------------------
   Load the list of services from the back‑end
------------------------------------------------------------------- */
async function loadServices() {
    const container = document.getElementById('service-list');
    try {
        const resp = await fetch('/api/services');
        const services = await resp.json();

        services.forEach(s => {
            const card = document.createElement('div');
            card.className = 'card';
            card.innerHTML = `
                <h3>${s.title}</h3>
                <p>${s.description}</p>
                <p><strong>Precio:</strong> ${s.price}</p>
            `;
            container.appendChild(card);
        });
    } catch (err) {
        container.innerHTML = '<p>No se pudieron cargar los servicios.</p>';
    }
}
