#!/usr/bin/env python3
import re

# Read the CSS file
with open('assets/css/styles.css', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the position where we need to remove the duplicate sections
# We want to keep everything up to and including the SCROLL BAR section,
# then replace everything after with the breakpoints

pattern = r"::-webkit-scrollbar-thumb:hover\s*\{\s*background-color:\s*var\(--first-color-alt\);\s*\}.*"

breakpoints = '''
/*=============== BREAKPOINTS ===============*/
/* For small devices */
@media screen and (max-width: 320px) {
  .profile__info {
    gap: 1.5rem;
  }

  .filters {
    gap: 1rem;
  }

  .button {
    padding: 0.75rem 1rem;
    font-size: var(--small-font-size);
  }
}

/* For medium devices */
@media screen and (max-width: 576px) {
  .profile__container {
    gap: 1.5rem;
  }

  .profile__border-inner {
    width: 110px;
    height: 110px;
  }

  .profile__perfil {
    width: 90px;
    height: 90px;
  }

  .profile__info {
    gap: 2rem;
  }

  .theme__toggle {
    top: 1rem;
    right: 1rem;
  }
}

/* For large devices */
@media screen and (min-width: 968px) {
  .profile__container {
    gap: 3rem;
  }

  .profile__border-inner {
    width: 150px;
    height: 150px;
  }

  .profile__perfil {
    width: 130px;
    height: 130px;
  }

  .profile__info {
    gap: 4rem;
  }

  .projects__content {
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  }

  .theme__toggle {
    font-size: 1.75rem;
  }
}'''

# Replace everything after the scrollbar-thumb:hover section
new_content = re.sub(pattern, 
                     lambda m: m.group(0).split('\n')[0] + '\n}' + breakpoints,
                     content, 
                     flags=re.DOTALL)

# Write back the CSS file
with open('assets/css/styles.css', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("CSS file has been updated successfully!")
