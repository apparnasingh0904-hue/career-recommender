// site.js — micro interactions
document.addEventListener('DOMContentLoaded', function(){
// gentle floating animation for avatar (if present)
  const avatar = document.querySelector('.avatar');
  if(avatar){
    avatar.animate([
      { transform: 'translateY(0)' },
      { transform: 'translateY(-6px)' },
      { transform: 'translateY(0)' }
    ], { duration: 2200, iterations: Infinity, easing: 'ease-in-out' });
  }

  
});

