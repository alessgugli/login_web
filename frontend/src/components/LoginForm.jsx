import "./LoginForm.css"
``
function LoginForm() {

    function handleLogin() {
        let username = document.getElementById("username").value;
        let password = document.getElementById("password").value;
        alert(`Username: ${username}, Password: ${password}`);
    }

    return (
        <div className="login-form">
            <h2>Login</h2>
            <input type="text" placeholder="Username" id="username" />
            <input type="password" placeholder="Password" id="password" />
            <button onClick={handleLogin}>Login</button>
        </div>   
    )
}

export default LoginForm