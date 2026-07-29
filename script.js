// ===============================
// LOADER
// ===============================

window.addEventListener("load", function () {

    const loader = document.querySelector(".loader");

    if (loader) {
        loader.style.display = "none";
    }

});

// ===============================
// SCROLL TO TOP BUTTON
// ===============================

const topBtn = document.getElementById("topBtn");

window.onscroll = function () {

    if (!topBtn) return;

    if (document.body.scrollTop > 300 || document.documentElement.scrollTop > 300) {
        topBtn.style.display = "block";
    } else {
        topBtn.style.display = "none";
    }

};

function scrollToTop() {

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });

}

// ===============================
// BMI CALCULATOR
// ===============================

function calculateBMI() {

    let height = document.getElementById("height").value;
    let weight = document.getElementById("weight").value;

    if (height === "" || weight === "") {

        alert("Please enter height and weight.");

        return;
    }

    height = height / 100;

    let bmi = weight / (height * height);

    bmi = bmi.toFixed(1);

    let result = "";

    if (bmi < 18.5) {

        result = "Underweight";

    } else if (bmi < 25) {

        result = "Normal Weight";

    } else if (bmi < 30) {

        result = "Overweight";

    } else {

        result = "Obese";

    }

    document.getElementById("result").innerHTML =
        "Your BMI is <strong>" + bmi + "</strong><br>Status: <strong>" + result + "</strong>";

}

// ===============================
// COUNTER ANIMATION
// ===============================

const counters = document.querySelectorAll(".counter");

counters.forEach(counter => {

    counter.innerText = "0";

    const updateCounter = () => {

        const target = +counter.getAttribute("data-target");

        const current = +counter.innerText;

        const increment = target / 100;

        if (current < target) {

            counter.innerText = Math.ceil(current + increment);

            setTimeout(updateCounter, 20);

        } else {

            counter.innerText = target;

        }

    };

    updateCounter();

});

// ===============================
// SMOOTH SCROLL
// ===============================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function (e) {

        e.preventDefault();

        document.querySelector(this.getAttribute("href")).scrollIntoView({

            behavior: "smooth"

        });

    });

});

// ===============================
// ACTIVE NAVIGATION
// ===============================

const links = document.querySelectorAll("nav ul li a");

links.forEach(link => {

    link.addEventListener("click", function () {

        links.forEach(item => item.classList.remove("active"));

        this.classList.add("active");

    });

});