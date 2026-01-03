// Ice cream cone using p5.js
// Drop this file next to index.html and open index.html in a browser.

// Draw once
function setup() {
  // put the canvas inside the container so it scales nicely
  const container = document.getElementById('sketch-container');
  const w = container.clientWidth;
  const h = container.clientHeight;
  const canvas = createCanvas(w, h);
  canvas.parent(container);
  noLoop();
  angleMode(DEGREES);
  noStroke();
}

function draw() {
  background(248, 249, 251);

  // coordinates convenience
  const cx = width / 2;
  const groundY = height * 0.78;

  // shadow under cone
  fill(0, 0, 0, 25);
  ellipse(cx, groundY + 10, width * 0.5, height * 0.08);

  // draw cone (two-layered for depth)
  drawCone(cx, groundY - 30, width * 0.45, height * 0.36);

  // scoops: bottom (vanilla), middle (strawberry), top (mint)
  const scoopY = groundY - height * 0.34;
  drawScoop(cx, scoopY + 10, width * 0.32, height * 0.18, color(255, 244, 204)); // vanilla
  drawScoop(cx - width * 0.02, scoopY - height * 0.04, width * 0.34, height * 0.19, color(255, 180, 196)); // strawberry
  drawScoop(cx + width * 0.03, scoopY - height * 0.12, width * 0.30, height * 0.18, color(187, 240, 196)); // mint

  // cherry on top
  drawCherry(cx + width * 0.06, scoopY - height * 0.22, width * 0.06);

  // sprinkles on strawberry scoop
  drawSprinkles(cx - width * 0.06, scoopY - height * 0.04, width * 0.28, height * 0.14);

  // light glint on top scoop
  drawGlint(cx + width * 0.11, scoopY - height * 0.14, width * 0.06);

  // small caption
  fill(120);
  textAlign(CENTER);
  textSize(min(width, height) * 0.035);
  text("A tasty p5.js ice cream cone", width / 2, height - 12);
}

function drawCone(cx, baseY, coneWidth, coneHeight) {
  push();
  translate(cx, baseY);

  // cone body (with gradient-like effect using multiple shapes)
  for (let i = 0; i < 8; i++) {
    const t = i / 7;
    const w = lerp(coneWidth * 0.9, coneWidth * 0.5, t);
    const h = lerp(0, coneHeight * 1.05, t);
    fill(lerpColor(color(222, 160, 85), color(189, 120, 55), t));
    beginShape();
    vertex(-w / 2, -h);
    vertex(w / 2, -h);
    vertex(coneWidth * 0.08, coneHeight * 0.98);
    vertex(-coneWidth * 0.08, coneHeight * 0.98);
    endShape(CLOSE);
  }

  // waffle lines (diagonal hatch)
  stroke(170, 110, 50, 180);
  strokeWeight(2);
  for (let i = -coneWidth * 0.35; i < coneWidth * 0.35; i += coneWidth * 0.07) {
    line(i, -coneHeight * 0.05, coneWidth * 0.2, coneHeight * 0.95);
    line(i + coneWidth * 0.2, -coneHeight * 0.05, coneWidth * 0.1, coneHeight * 0.95);
  }

  // outline
  noFill();
  stroke(120, 70, 30, 160);
  strokeWeight(2.5);
  beginShape();
  vertex(-coneWidth * 0.46, -coneHeight * 0.06);
  vertex(0, coneHeight * 1.05);
  vertex(coneWidth * 0.46, -coneHeight * 0.06);
  endShape();

  noStroke();
  pop();
}

function drawScoop(x, y, w, h, col) {
  push();
  translate(x, y);

  // main scoop shape (ellipse + layered blobs for organic edge)
  fill(col);
  ellipse(0, 0, w, h * 1.05);

  // irregular top bulges
  fill(lerpColor(col, color(255, 255, 255), 0.08));
  ellipse(-w * 0.28, -h * 0.18, w * 0.42, h * 0.5);
  ellipse(w * 0.18, -h * 0.20, w * 0.46, h * 0.54);
  ellipse(-w * 0.02, -h * 0.32, w * 0.5, h * 0.44);

  // shading (soft shadow on lower-left)
  noStroke();
  drawingContext.shadowBlur = 12;
  drawingContext.shadowColor = 'rgba(0,0,0,0.12)';
  fill(0, 0, 0, 12);
  ellipse(w * 0.02, h * 0.06, w * 0.9, h * 0.5);
  drawingContext.shadowBlur = 0;

  // subtle rim highlight
  fill(255, 255, 255, 60);
  ellipse(-w * 0.18, -h * 0.06, w * 0.28, h * 0.16);

  pop();
}

function drawCherry(x, y, size) {
  push();
  translate(x, y);
  // stem
  stroke(90, 60, 30);
  strokeWeight(3);
  noFill();
  arc(-size * 0.1, -size * 0.9, size * 0.7, size * 1.2, 200, 290);

  // cherry
  noStroke();
  fill(225, 40, 70);
  ellipse(0, 0, size * 1.2, size * 1.1);

  // highlight
  fill(255, 200);
  ellipse(-size * 0.25, -size * 0.15, size * 0.28, size * 0.18);

  pop();
}

function drawSprinkles(cx, cy, w, h) {
  const colors = [
    '#ffdd57', '#ff6b6b', '#6bc1ff', '#9b59b6', '#66cc66', '#ff9f40'
  ];
  for (let i = 0; i < 18; i++) {
    const ang = random(-40, 220);
    const r = random(0.12, 0.45);
    const x = cx + random(-w * 0.45, w * 0.45);
    const y = cy + random(-h * 0.35, h * 0.35);
    push();
    translate(x, y);
    rotate(ang);
    fill(random(colors));
    rectMode(CENTER);
    rect(0, 0, w * 0.038 * r, h * 0.01 * (1 + r), 2);
    pop();
  }
}

function drawGlint(x, y, size) {
  push();
  translate(x, y);
  noStroke();
  fill(255, 255, 255, 200);
  ellipse(0, 0, size * 0.5, size * 0.3);
  fill(255, 255, 255, 120);
  ellipse(size * 0.18, size * 0.06, size * 0.18, size * 0.12);
  pop();
}

// make the canvas responsive on window resize
function windowResized() {
  const container = document.getElementById('sketch-container');
  const w = container.clientWidth;
  const h = container.clientHeight;
  resizeCanvas(w, h);
  redraw();
}