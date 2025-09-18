document.addEventListener('DOMContentLoaded', function () {

    const categoriaField = document.querySelector('#id_categoria');

    const cargaHorariaField = document.querySelector('.form-row.field-carga_horaria');
    const organizadorField = document.querySelector('.form-row.field-organizador');
    const localField = document.querySelector('.form-row.field-local');
    const dataEventoField = document.querySelector('.form-row.field-data_evento');

    function toggleFields() {
        const categoria = categoriaField.value;

        cargaHorariaField.style.display = 'none';
        organizadorField.style.display = 'none';
        localField.style.display = 'none';
        dataEventoField.style.display = 'none';

        if(categoria === 'curso') {
            cargaHorariaField.style.display = '';
            organizadorField.style.display = '';
        } else if (categoria === 'congresso' || categoria === 'submissao') {
            localField.style.display = '';
            dataEventoField.style.display = '';
        }
    }

    toggleFields();
    categoriaField.addEventListener('change', toggleFields);

})