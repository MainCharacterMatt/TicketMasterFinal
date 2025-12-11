if(localStorage.getItem('darkMode') === 'enabled'){
    document.body.classList.add('dark-mode');
}

function toggleDarkMode(){
    document.body.classList.toggle('dark-mode');
    if(document.body.classList.contains('dark-mode')){
        localStorage.setItem('darkMode', 'enabled');
    }else{
        localStorage.setItem('darkMode', 'disabled');
    }
}

document.addEventListener('DOMContentLoaded', function (){
    const button = document.getElementById('darkModeToggle');
    if(button){
        button.addEventListener('click', toggleDarkMode);
    }
});