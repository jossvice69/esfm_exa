let quizData = [];
let userAnswers = [];
let availableCategories = [];
let examTimer;

// Fisher-Yates shuffle
function shuffleArray(arr) {
    for (let i = arr.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [arr[i], arr[j]] = [arr[j], arr[i]];
    }
}

// Detectar categorías cuando cambia el área seleccionada
document.getElementById('area').addEventListener('change', async () => {
    const area = document.getElementById('area').value;
    try {
        const response = await fetch(area + '?t=' + Date.now());
        const data = await response.json();
        
        // Obtener categorías únicas
        const categories = [...new Set(data.preguntas.map(q => q.categoria))];
        availableCategories = categories;
        
        const categoryContainer = document.getElementById('categoryContainer');
        const categorySelect = document.getElementById('category');
        
        if (categories.length > 1) {
            // Si hay más de una categoría, mostrar el selector
            categoryContainer.style.display = 'block';
            categorySelect.innerHTML = '<option value="">Todas las categorías</option>';
            categories.forEach(cat => {
                const option = document.createElement('option');
                option.value = cat;
                option.textContent = cat;
                categorySelect.appendChild(option);
            });
        } else {
            // Si hay solo una categoría, ocultarlo
            categoryContainer.style.display = 'none';
        }
    } catch (error) {
        console.error('Error detecting categories:', error);
    }
});

function loadQuiz(area, numQuestions, selectedCategory = '') {
    return fetch(area + '?t=' + Date.now())
        .then(response => response.json())
        .then(data => {
            let allQuestions = data.preguntas;
            
            // Filtrar por categoría si se seleccionó una específica
            if (selectedCategory) {
                allQuestions = allQuestions.filter(q => q.categoria === selectedCategory);
            }
            
            allQuestions = allQuestions.filter(q => q.respuesta_correcta && q.opciones && q.opciones.includes(q.respuesta_correcta)).map(q => {
                let correctIndex = q.opciones.indexOf(q.respuesta_correcta);
                let shuffledOptions = [...q.opciones];
                shuffleArray(shuffledOptions);
                let shuffledCorrect = shuffledOptions.indexOf(q.respuesta_correcta);
                return {
                    question: q.pregunta,
                    category: q.categoria,
                    options: shuffledOptions,
                    correct: shuffledCorrect
                };
            });
            shuffleArray(allQuestions);
            quizData = allQuestions.slice(0, numQuestions);
        })
        .catch(error => {
            console.error('Error loading quiz:', error);
            alert('Error al cargar las preguntas. Revisa la consola.');
        });
}

function loadFullExam() {
    const areas = [
        { file: 'comprension_lectora.json', num: 30 },
        { file: 'razonamiento_logico.json', num: 30 },
        { file: 'conocimientos_generales.json', num: 20 },
        { file: 'habilidades_socioemocionales.json', num: 20 }
    ];
    let promises = areas.map(area => 
        fetch(area.file + '?t=' + Date.now())
            .then(response => response.json())
            .then(data => {
                let questions = data.preguntas.filter(q => q.respuesta_correcta && q.opciones && q.opciones.includes(q.respuesta_correcta)).map(q => {
                    let correctIndex = q.opciones.indexOf(q.respuesta_correcta);
                    let shuffledOptions = [...q.opciones];
                    shuffleArray(shuffledOptions);
                    let shuffledCorrect = shuffledOptions.indexOf(q.respuesta_correcta);
                    return {
                        question: q.pregunta,
                        category: q.categoria,
                        options: shuffledOptions,
                        correct: shuffledCorrect
                    };
                });
                shuffleArray(questions);
                return questions.slice(0, area.num);
            })
    );
    return Promise.all(promises).then(results => {
        quizData = results.flat();
        startExamTimer(120 * 60 * 1000); // 120 minutos en ms
    }).catch(error => {
        console.error('Error loading full exam:', error);
        alert('Error al cargar el examen completo. Revisa la consola.');
    });
}

function startExamTimer(duration) {
    let timeLeft = duration / 1000; // en segundos
    const timerElement = document.getElementById('time-left');
    document.getElementById('timer').style.display = 'block';
    
    examTimer = setInterval(() => {
        const minutes = Math.floor(timeLeft / 60);
        const seconds = timeLeft % 60;
        timerElement.textContent = `${minutes}:${seconds.toString().padStart(2, '0')}`;
        timeLeft--;
        if (timeLeft < 0) {
            clearInterval(examTimer);
            showResults();
        }
    }, 1000);
}

document.getElementById('practice').addEventListener('click', () => {
    const area = document.getElementById('area').value;
    const selectedCategory = document.getElementById('category').value;
    loadQuiz(area, 50, selectedCategory).then(() => {
        document.getElementById('selection').style.display = 'none';
        document.getElementById('quiz-section').style.display = 'block';
        displayQuiz();
        document.getElementById('submit').style.display = 'block';
    });
});

document.getElementById('exam').addEventListener('click', () => {
    loadFullExam().then(() => {
        document.getElementById('selection').style.display = 'none';
        document.getElementById('quiz-section').style.display = 'block';
        displayQuiz();
        document.getElementById('submit').style.display = 'block';
    });
});

document.getElementById('back').addEventListener('click', () => {
    if (examTimer) {
        clearInterval(examTimer);
    }
    location.reload();
});

function displayQuiz() {
    const quizDiv = document.getElementById('quiz');
    // Limpiar contenido previo antes de renderizar
    quizDiv.innerHTML = '';
    quizData.forEach((q, index) => {
        const questionDiv = document.createElement('div');
        questionDiv.className = 'card';
        
        const header = document.createElement('div');
        header.className = 'card-header';
        const categoryBadge = q.category ? `<span class="badge bg-info ms-2">${q.category}</span>` : '';
        header.innerHTML = `Pregunta ${index + 1}${categoryBadge}`;
        
        const body = document.createElement('div');
        body.className = 'card-body';
        
        const p = document.createElement('p');
        p.className = 'card-text';
        p.textContent = q.question;
        body.appendChild(p);
        
        q.options.forEach((option, i) => {
            const checkDiv = document.createElement('div');
            checkDiv.className = 'form-check';
            
            const input = document.createElement('input');
            input.className = 'form-check-input';
            input.type = 'radio';
            input.name = `q${index}`;
            input.value = i;
            input.id = `q${index}o${i}`;
            
            const label = document.createElement('label');
            label.className = 'form-check-label';
            label.htmlFor = `q${index}o${i}`;
            label.textContent = option;
            
            checkDiv.appendChild(input);
            checkDiv.appendChild(label);
            body.appendChild(checkDiv);
        });
        
        questionDiv.appendChild(header);
        questionDiv.appendChild(body);
        quizDiv.appendChild(questionDiv);
    });
}

document.getElementById('submit').addEventListener('click', () => {
    userAnswers = [];
    quizData.forEach((q, index) => {
        const selected = document.querySelector(`input[name="q${index}"]:checked`);
        userAnswers.push(selected ? parseInt(selected.value) : -1);
    });
    showResults();
});

function showResults() {
    if (examTimer) {
        clearInterval(examTimer);
    }
    document.getElementById('quiz').style.display = 'none';
    document.getElementById('submit').style.display = 'none';
    document.getElementById('timer').style.display = 'none';
    document.getElementById('results').style.display = 'block';

    let correctCount = 0;
    const detailsDiv = document.getElementById('details');
    detailsDiv.innerHTML = '';

    quizData.forEach((q, index) => {
        const userAnswer = userAnswers[index];
        const isCorrect = userAnswer !== -1 && userAnswer === q.correct;
        if (isCorrect) correctCount++;
        const resultDiv = document.createElement('div');
        resultDiv.className = `alert ${isCorrect ? 'alert-success' : 'alert-danger'}`;
        
        let userAnswerText = userAnswer === -1 ? 'No respondida' : (q.options[userAnswer] || 'Respuesta inválida');
        let correctAnswerText = q.options[q.correct] || 'Error en respuesta correcta';
        
        resultDiv.innerHTML = `
            <strong>Pregunta ${index + 1}:</strong> ${q.question}<br>
            <strong>Tu respuesta:</strong> ${userAnswerText}<br>
            ${!isCorrect ? `<strong>Respuesta correcta:</strong> ${correctAnswerText}` : '<strong>¡Correcto!</strong>'}
        `;
        detailsDiv.appendChild(resultDiv);
    });

    const score = (correctCount / quizData.length * 100).toFixed(2);
    document.getElementById('score').innerHTML = `Nota: ${correctCount}/${quizData.length} (${score}%)`;
}