# dussehra_website_generator.py
# This Python script generates a simple website for Dussehra.
# It creates two HTML files: index.html (archery game page) and dussehra.html (info page).
# Run this script to generate the files in the current directory.
# The game is a basic JavaScript-based archery simulation using HTML5 Canvas.
# Images are loaded from free online sources (e.g., Wikimedia Commons for Dussehra images).
# No external libraries needed; pure Python for file generation.

import os

def generate_game_html():
    """Generate the index.html file with the archery game."""
    html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dussehra Archery Game - Ram vs Ravan</title>
    <style>
        body { margin: 0; padding: 0; background-color: #f0f8ff; font-family: Arial, sans-serif; text-align: center; }
        canvas { border: 2px solid #8B4513; background-color: #90EE90; display: block; margin: 20px auto; }
        h1 { color: #FF4500; }
        p { font-size: 18px; }
        button { padding: 10px 20px; font-size: 16px; background-color: #FF6347; color: white; border: none; cursor: pointer; }
        button:hover { background-color: #FF4500; }
    </style>
</head>
<body>
    <h1>Dussehra Archery Game</h1>
    <p>Help Lord Ram shoot the arrow at Demon King Ravan! Click on the canvas to aim and shoot.</p>
    <canvas id="gameCanvas" width="800" height="400"></canvas>
    <p id="status">Click to shoot the arrow!</p>
    <script>
        const canvas = document.getElementById('gameCanvas');
        const ctx = canvas.getContext('2d');
        const status = document.getElementById('status');

        // Game variables
        let arrow = { x: 50, y: 200, vx: 0, vy: 0, launched: false };
        let ravan = { x: 650, y: 150, width: 100, height: 150, hit: false };
        let bow = { x: 50, y: 200 };

        // Draw bow
        function drawBow() {
            ctx.strokeStyle = '#8B4513';
            ctx.lineWidth = 5;
            ctx.beginPath();
            ctx.arc(bow.x, bow.y, 30, Math.PI / 2, -Math.PI / 2);
            ctx.stroke();
            // String
            ctx.beginPath();
            ctx.moveTo(bow.x - 30, bow.y);
            ctx.lineTo(bow.x + 30, bow.y);
            ctx.stroke();
        }

        // Draw arrow
        function drawArrow() {
            if (!arrow.launched) {
                ctx.fillStyle = '#FFD700';
                ctx.fillRect(arrow.x - 5, arrow.y - 1, 40, 2); // Arrow on bow
            } else {
                ctx.fillStyle = '#FFD700';
                ctx.fillRect(arrow.x, arrow.y, 20, 2); // Flying arrow
                ctx.fillStyle = '#FF0000';
                ctx.fillRect(arrow.x + 20, arrow.y - 3, 5, 6); // Arrowhead
            }
        }

        // Draw Ravan (simple representation)
        function drawRavan() {
            if (!ravan.hit) {
                // Body
                ctx.fillStyle = '#8B0000';
                ctx.fillRect(ravan.x, ravan.y + 50, 80, 100);
                // Head
                ctx.fillStyle = '#FF0000';
                ctx.beginPath();
                ctx.arc(ravan.x + 40, ravan.y + 20, 30, 0, 2 * Math.PI);
                ctx.fill();
                // Crown
                ctx.fillStyle = '#FFD700';
                ctx.beginPath();
                ctx.moveTo(ravan.x + 10, ravan.y);
                ctx.lineTo(ravan.x + 40, ravan.y - 30);
                ctx.lineTo(ravan.x + 70, ravan.y);
                ctx.fill();
                // Eyes
                ctx.fillStyle = '#000';
                ctx.beginPath();
                ctx.arc(ravan.x + 25, ravan.y + 20, 3, 0, 2 * Math.PI);
                ctx.arc(ravan.x + 55, ravan.y + 20, 3, 0, 2 * Math.PI);
                ctx.fill();
            } else {
                // Hit effect
                ctx.fillStyle = '#FF0000';
                ctx.font = 'bold 20px Arial';
                ctx.fillText('Ravan Defeated!', ravan.x, ravan.y);
            }
        }

        // Update arrow physics (simple projectile)
        function updateArrow() {
            if (arrow.launched) {
                arrow.x += arrow.vx;
                arrow.y += arrow.vy;
                arrow.vy += 0.2; // Gravity

                // Check collision with Ravan
                if (arrow.x > ravan.x && arrow.x < ravan.x + ravan.width &&
                    arrow.y > ravan.y && arrow.y < ravan.y + ravan.height) {
                    ravan.hit = true;
                    status.textContent = 'Victory! Lord Ram defeats Ravan. Redirecting to Dussehra wishes...';
                    setTimeout(() => {
                        window.location.href = 'dussehra.html';
                    }, 2000);
                }

                // Boundary check
                if (arrow.x > canvas.width || arrow.y > canvas.height) {
                    resetGame();
                }
            }
        }

        // Reset game
        function resetGame() {
            arrow = { x: 50, y: 200, vx: 0, vy: 0, launched: false };
            ravan.hit = false;
            status.textContent = 'Missed! Click to try again.';
        }

        // Shoot arrow on click
        canvas.addEventListener('click', (e) => {
            if (!arrow.launched && !ravan.hit) {
                const rect = canvas.getBoundingClientRect();
                const mouseX = e.clientX - rect.left;
                const mouseY = e.clientY - rect.top;

                // Calculate velocity based on aim (simple: towards click)
                arrow.vx = (mouseX - arrow.x) / 10;
                arrow.vy = (mouseY - arrow.y) / 10;
                arrow.launched = true;
                status.textContent = 'Arrow launched!';
            }
        });

        // Game loop
        function gameLoop() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            drawBow();
            drawArrow();
            drawRavan();
            updateArrow();
            requestAnimationFrame(gameLoop);
        }

        gameLoop();
    </script>
</body>
</html>
    """
    with open('index.html', 'w') as f:
        f.write(html_content.strip())

def generate_info_html():
    """Generate the dussehra.html file with wishes, images, and explanation."""
    html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Happy Dussehra!</title>
    <style>
        body { margin: 0; padding: 20px; background-color: #FFF8DC; font-family: Arial, sans-serif; text-align: center; }
        h1 { color: #FF4500; font-size: 48px; }
        h2 { color: #8B4513; }
        p { font-size: 18px; line-height: 1.6; max-width: 800px; margin: 20px auto; }
        img { width: 300px; height: auto; margin: 10px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
        .images { display: flex; justify-content: center; flex-wrap: wrap; }
        .ai-section { background-color: #F0F8FF; padding: 20px; border-radius: 10px; margin: 20px auto; max-width: 800px; }
    </style>
</head>
<body>
    <h1>Happy Dussehra! 🌟</h1>
    <p>May the victory of good over evil inspire you this Dussehra. Celebrate the triumph of Lord Rama over Demon King Ravana!</p>

    <div class="images">
        <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/5/5e/Ramayana_-_Rama_fires_arrow_at_Ravana.jpg/800px-Ramayana_-_Rama_fires_arrow_at_Ravana.jpg" alt="Rama shooting arrow at Ravana">
        <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/Dussehra_celebration_in_Mysore.jpg/800px-Dussehra_celebration_in_Mysore.jpg" alt="Dussehra celebration in Mysore">
        <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/9/9f/Ravana_effigy_burning_during_Dussehra.jpg/800px-Ravana_effigy_burning_during_Dussehra.jpg" alt="Burning of Ravana effigy">
    </div>

    <h2>Why Do We Celebrate Dussehra?</h2>
    <p>Dussehra, also known as Vijayadashami, is one of the most important Hindu festivals celebrated in India and other parts of the world. It marks the culmination of the nine-day Navratri festival and symbolizes the eternal triumph of righteousness (Dharma) over evil (Adharma).</p>
    <p>The festival commemorates Lord Rama's victory over the demon king Ravana, as depicted in the epic Ramayana. After a fierce battle, Rama, with the help of his devoted wife Sita, loyal brother Lakshmana, and the devoted monkey army led by Hanuman, defeats Ravana on the tenth day. This day represents the power of truth, devotion, and courage to overcome injustice and tyranny.</p>
    <p>During Dussehra, people perform Ramlila (dramatized enactments of the Ramayana), burn effigies of Ravana, and exchange greetings. It is a time for family gatherings, feasting, and reflecting on moral values. In some regions, it also honors Goddess Durga's victory over the buffalo demon Mahishasura.</p>
    <p>Dussehra inspires us to eliminate the 'Ravana' within ourselves—our inner demons like ego, anger, and greed—and embrace virtues like honesty and compassion.</p>

    <div class="ai-section">
        <h2>AI-Generated Insight: An Image and Words of Inspiration</h2>
        <p>As an AI, I can describe a vivid, AI-inspired image for Dussehra: Imagine a radiant digital artwork where Lord Rama stands tall on a battlefield at sunset, bow drawn with a glowing arrow aimed at a towering Ravana silhouette against fiery skies. Golden lotuses bloom around Rama, symbolizing purity, while dark clouds part to reveal a rainbow of hope. In the foreground, diverse people from modern times watch in awe, blending ancient myth with contemporary life.</p>
        <p>Words of wisdom: "In the arrow of truth lies the victory of light over darkness. May Dussehra ignite your inner strength to conquer challenges and spread joy."</p>
    </div>

    <p style="font-style: italic; color: #666;">Generated with ❤️ for Dussehra celebrations!</p>
</body>
</html>
    """
    with open('dussehra.html', 'w') as f:
        f.write(html_content.strip())

def main():
    """Main function to generate the website files."""
    generate_game_html()
    generate_info_html()
    print("Website files generated successfully!")
    print("- index.html: Open this in your browser to start the archery game.")
    print("- After defeating Ravan in the game, it will redirect to dussehra.html.")
    print("Note: Images are loaded from Wikimedia Commons (public domain). Ensure internet access for images.")
    print("The game is a simple simulation; click on the canvas to aim and shoot the arrow towards Ravan.")

if __name__ == "__main__":
    main()
