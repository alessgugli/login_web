import "./LoginForm.css"
import loginUser from "../services/api.js"

function LoginForm() {

    async function handleLogin() {
        let username = document.getElementById("username").value;
        let password = document.getElementById("password").value;
        try{
            const data = await loginUser(username, password);
            alert(data.message);
        }
        catch(error){
            alert("Login failed: " + error.response.data.detail);
        }
    }

    return (
        <div className="login-form">
            <h2>Login</h2>
            <input type="text" placeholder="Username" id="username" />
            <input type="text" placeholder="Password" id="password" />
            <button onClick={handleLogin}>Login</button>
        </div>   
    )
}

export default LoginForm