/*=============== PROJECTS / SKILLS TABS ===============*/
const buttons = document.querySelectorAll('.tab-btn');
const projectsContainer = document.querySelector('.projects-container');
const skillsContainer = document.querySelector('.skills-container');

buttons.forEach(button => {
  button.addEventListener('click', () => {
    buttons.forEach(btn => btn.classList.remove('active'));
    button.classList.add('active');

    const showingProjects = button.textContent.trim() === 'Projects';
    projectsContainer.hidden = !showingProjects;
    skillsContainer.hidden = showingProjects;
  });
});

/*=============== DARK LIGHT THEME ===============*/
const themeToggle = document.querySelector('.theme__toggle');

// Check for saved theme preference or default to light
const currentTheme = localStorage.getItem('theme') || 'light';
document.documentElement.setAttribute('data-theme', currentTheme);
if (currentTheme === 'dark') {
  document.body.classList.add('dark-theme');
}

// Listen for theme toggle
if (themeToggle) {
  themeToggle.addEventListener('click', () => {
    const isDark = document.body.classList.toggle('dark-theme');
    const theme = isDark ? 'dark' : 'light';
    localStorage.setItem('theme', theme);
    document.documentElement.setAttribute('data-theme', theme);
  });
}

/*=============== SCROLL REVEAL ANIMATION ===============*/
// Add scroll animations if ScrollReveal library is loaded
if (typeof ScrollReveal !== 'undefined') {
  const sr = ScrollReveal({
    origin: 'top',
    distance: '60px',
    duration: 2500,
    delay: 400
  });

  sr.reveal('.profile__data', { delay: 200 });
  sr.reveal('.profile__info', { delay: 400 });
  sr.reveal('.profile__buttons', { delay: 600 });
  sr.reveal('.filters', { delay: 300 });
  sr.reveal('.project__card', { interval: 100 });
}
