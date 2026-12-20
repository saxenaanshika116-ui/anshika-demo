const questions =[
    {
        question :"What does HTML stand for?",
        answers : [
            { text:"High Tech Markup Language" ,correct: false},
            { text: " Hyperlink and Text Markup Language",correct:false },
            { text:"Hyper Text Markup Language" ,correct:true},
            { text:"Home Tool Markup Language" ,correct:false},
        ]
    },
    {
        question :"Which tag is used for the largest heading in HTML?",
        answers : [
            { text:"heading" ,correct:false},
            { text:" h1" ,correct:true},
            { text:"h6" ,correct:false},
            { text:"head" ,correct:false},
        ]
    },
    {
        question :"Which element is used to create a hyperlink?",
        answers : [
            { text:"link" ,correct:false},
            { text:"a" ,correct:true},
            { text:"href" ,correct:false},
            { text:"button" ,correct:false},
        ]
    },
    {
        question :"What does CSS stand for?",
        answers : [
            { text:"Cascading Style Sheets" ,correct:true},
            { text:"Coloured Special Sheets" ,correct:false},
            { text:" Color and Style Sheets" ,correct:false},
            { text:"Computer Style Sheets" ,correct:false},
        ]
    },
    {
        question :"Which property is used to change the text color of an element?",
        answers : [
            { text:"font-color" ,correct:false},
            { text:"text-color" ,correct:false},
            { text:"color" ,correct:true},
            { text:"background-color" ,correct:false},
        ]
    },
    {
        question :"Which property is used to create space between an element's content and its border?",
        answers : [
            { text:"margin" ,correct:false},
            { text:"padding" ,correct:true},
            { text:"border-spacing" ,correct:false},
            { text:"gap" ,correct:false},
        ]
    },
    {
        question :"How do you select an element with the ID  header in CSS?",
        answers : [
            { text:".header" ,correct:false},
            { text:"#header" ,correct:true},
            { text:"header" ,correct:false},
            { text:"header" ,correct:false},
        ]
    },
    {
        question :"Which JavaScript method is used to write a message in a popup box?",
        answers : [
            { text:" msg()" ,correct:false},
            { text:"alert()" ,correct:true},
            { text:"popup()" ,correct:false},
            { text:"console.log()" ,correct:false},
        ]
    },
    {
        question :"Which keyword is used to declare a block-scoped variable in modern JavaScript?",
        answers : [
            { text:"var" ,correct:false},
            { text:"let" ,correct:true},
            { text:"constant" ,correct:false},
            { text:"function" ,correct:false},
        ]
    },
    {
        question :"Which event occurs when a user clicks on an HTML element?",
        answers : [
            { text:"onmouseclick" ,correct:false},
            { text:"onclick" ,correct:true},
            { text:"onhover" ,correct:false},
            { text:"onchange" ,correct:false},
        ]
    },
];

const questionElement = document.getElementById("question");
const answerButtons = document.getElementById("answer-buttons");
const nextButton = document.getElementById("next-btn");

let currentQuestionIndex = 0;
let score = 0;

function startQuiz(){
    currentQuestionIndex = 0;
    score= 0;
    nextButton.innerHTML="Next";
    showQuestion();
}

function showQuestion(){
    resetState();
    let currentQuestion = questions[currentQuestionIndex];
    let questionNo = currentQuestionIndex+1;
    questionElement.innerHTML = questionNo + "." + currentQuestion.question;
    currentQuestion.answers.forEach(answer=>{
        const button = document.createElement("button");
        button.innerHTML = answer.text;
        button.classList.add("btn");
        answerButtons.appendChild(button);
        if(answer.correct){
            button.dataset.correct = answer.correct;

        }
        button.addEventListener("click",selectAnswer);
    })
}

function resetState(){
    nextButton.style.display= "none";
    while(answerButtons.firstChild){
        answerButtons.removeChild(answerButtons.firstChild);
    }
}

function selectAnswer(e) {
    const selectBtn = e.target;
    const isCorrect = selectBtn.dataset.correct === "true";
    if(isCorrect){
        selectBtn.classList.add("correct");
        score++;
    }else{
        selectBtn.classList.add("incorrect");
    }

    Array.from(answerButtons.children).forEach(button=>{
        if(button.dataset.correct === "true"){
            button.classList.add("correct");
        }
        button.disabled = true;
    })
    nextButton.style.display = "block";
}

function showScore(){
    resetState();
    questionElement.innerHTML = `You Scored ${score} out of ${questions.length}!`;
    nextButton.innerHTML = "Play Again";
    nextButton.style.display = "block";
}

function handleNextButton(){
    currentQuestionIndex++;
    if(currentQuestionIndex < questions.length){
        showQuestion();
    }else{
        showScore();
    }
}


nextButton.addEventListener("click",()=>{
    if(currentQuestionIndex < questions.length){
        handleNextButton();
    }else{
        startQuiz();
    }
})

startQuiz();