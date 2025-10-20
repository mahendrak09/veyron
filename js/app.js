// Veyron Application JavaScript

document.addEventListener('DOMContentLoaded', function() {
    console.log('Veyron project loaded successfully!');
    
    // Add animation to feature cards
    const featureCards = document.querySelectorAll('.feature-card');
    
    featureCards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        
        setTimeout(() => {
            card.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, 100 * (index + 1));
    });
    
    // Add click event to feature cards
    featureCards.forEach(card => {
        card.addEventListener('click', function() {
            this.style.background = 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)';
            this.style.color = 'white';
            
            const h3 = this.querySelector('h3');
            const p = this.querySelector('p');
            if (h3) h3.style.color = 'white';
            if (p) p.style.color = 'white';
            
            setTimeout(() => {
                this.style.background = 'linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%)';
                this.style.color = '#333';
                if (h3) h3.style.color = '#667eea';
                if (p) p.style.color = '#555';
            }, 1000);
        });
    });
});
