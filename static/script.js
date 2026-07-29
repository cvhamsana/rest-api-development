// ===============================
// LOGIN
// ===============================
function login() {

    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch("/login", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            username: username,
            password: password
        })
    })
    .then(response => response.json())
    .then(data => {

        if (data.access_token) {

            localStorage.setItem("access_token", data.access_token);

            window.location.href = "/dashboard";

        } else {

            document.getElementById("message").innerHTML =
                data.error || "Login Failed";

        }

    })
    .catch(error => {
        console.log(error);
    });

}

// ===============================
// LOAD STUDENTS
// ===============================
function loadStudents() {

    if (!document.getElementById("studentTable")) return;

    fetch("/students")
        .then(response => response.json())
        .then(data => {

            let table = document.getElementById("studentTable");
            table.innerHTML = "";

            data.forEach(student => {

                table.innerHTML += `
                <tr>
                    <td>${student.id}</td>
                    <td>${student.name}</td>
                    <td>${student.age}</td>
                    <td>${student.course}</td>
                    <td>${student.email}</td>
                    <td>
                        <button onclick="deleteStudent(${student.id})">
                            Delete
                        </button>
                    </td>
                </tr>
                `;

            });

        });

}

// ===============================
// ADD STUDENT
// ===============================
function addStudent() {

    const token = localStorage.getItem("access_token");

    fetch("/students", {

        method: "POST",

        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + token
        },

        body: JSON.stringify({

            name: document.getElementById("name").value,
            age: parseInt(document.getElementById("age").value),
            course: document.getElementById("course").value,
            email: document.getElementById("email").value

        })

    })

    .then(response => response.json())
    .then(data => {

        alert(data.message || data.error);

        loadStudents();

    });

}

// ===============================
// DELETE STUDENT
// ===============================
function deleteStudent(id) {

    const token = localStorage.getItem("access_token");

    fetch("/students/" + id, {

        method: "DELETE",

        headers: {
            "Authorization": "Bearer " + token
        }

    })

    .then(response => response.json())
    .then(data => {

        alert(data.message);

        loadStudents();

    });

}

// Load students on dashboard
window.onload = function () {

    if (document.getElementById("studentTable")) {

        loadStudents();

    }

};