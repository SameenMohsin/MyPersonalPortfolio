# Sameen Mohsin | Portfolio Website

A responsive personal portfolio for Sameen Mohsin, BS Computer Science student at Mohammad Ali Jinnah University (MAJU), Karachi. Built for the Operating Systems Open-Ended Lab (OEL): a static website that is containerised with Docker/Nginx and deployed with GitHub Pages.

## Technologies
HTML5, CSS3, vanilla JavaScript (no frameworks, no build step), Three.js r128 (loaded from cdnjs for the hero visual), Docker, Nginx (alpine), Git and GitHub Pages.

The hero 3D structure loads only on screens 760px and wider with WebGL. On phones, without WebGL, or offline, the page automatically shows a lightweight animated SVG instead. Nothing else depends on the network apart from Google Fonts.

## Folder structure
```
SameenPortfolio/
├── index.html        Page structure and sections
├── style.css         Design system and responsive layout
├── script.js         Skills and project data, hero animation, navigation
├── Dockerfile        nginx:alpine image for the site
├── .dockerignore     Keeps repo/doc files out of the image
├── .nojekyll         Tells GitHub Pages to serve files as they are
├── README.md
└── assets/
    ├── images/       Portrait
    ├── projects/     Original illustrative SVG mockups (+ generator script)
    └── icons/        Favicon
```

## Edit your content
- Email: replace `sameenmohsin09@gmail.com` in `index.html` (2 places).
- Projects, skills and descriptions: edit the arrays at the top of `script.js`. To add a project, copy one object and add an SVG to `assets/projects/`.
- The project visuals are illustrative mockups, not screenshots of real apps, and each card says so. To show a real screenshot, add `screenshot: "assets/projects/file.png"` to that project in `script.js`; the card then labels it "Screenshot".

## Run locally
```bash
cd SameenPortfolio
python3 -m http.server 8000
```
Open http://localhost:8000 (or double-click `index.html`).

## Docker (Ubuntu)
Install Docker Engine from the official guide: https://docs.docker.com/engine/install/ubuntu/

```bash
docker build -t sameen-portfolio .
docker run -d --name portfolio -p 8080:80 sameen-portfolio
docker ps
```
Open http://localhost:8080

Stop and remove:
```bash
docker stop portfolio
docker rm portfolio
```

## Publish to GitHub from the Ubuntu terminal
Create an empty repository named `SameenPortfolio` on https://github.com/SameenMohsin first (no README, no licence).
```bash
cd SameenPortfolio
git init
git branch -M main
git add .
git commit -m "Add portfolio website with Dockerfile"
git remote add origin https://github.com/SameenMohsin/SameenPortfolio.git
git push -u origin main
```
GitHub asks for your username and a Personal Access Token as the password. Never store tokens or passwords in the repository.

## GitHub Pages deployment
1. Open the repository on GitHub, then Settings, then Pages.
2. Under Build and deployment, set Source to "Deploy from a branch".
3. Choose branch `main` and folder `/ (root)`, then Save.
4. Wait one to two minutes. The site appears at (https://sameenmohsin.github.io/MyPersonalPortfolio/)
5. Test navigation links, project links and the mobile layout.

Docker deployment and GitHub Pages deployment are independent; both use the same files.
