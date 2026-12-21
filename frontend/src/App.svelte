<script>
  import { api } from "./api.js";
  import Skills from "./components/Skills.svelte";
  import Matches from "./components/Matches.svelte";
  import Bookings from "./components/Bookings.svelte";

  let token = $state(localStorage.getItem("token") || "");
  let user = $state(null);
  let mode = $state("login");
  let name = $state("");
  let email = $state("");
  let password = $state("");
  let error = $state("");
  let bookingVersion = $state(0);

  async function loadUser() {
    try {
      user = await api("/me", { token });
    } catch (e) {
      logout();
    }
  }

  async function submit(event) {
    event.preventDefault();
    error = "";
    try {
      if (mode === "signup") {
        await api("/signup", { method: "POST", body: { name, email, password } });
      }
      const data = await api("/login", { method: "POST", body: { email, password } });
      token = data.access_token;
      localStorage.setItem("token", token);
      await loadUser();
    } catch (e) {
      error = e.message;
    }
  }

  function logout() {
    token = "";
    user = null;
    localStorage.removeItem("token");
  }

  if (token) loadUser();
</script>

<main>
  <h1>SkillSwap</h1>

  {#if user}
    <div class="card">
      <h2>Hello, {user.name}! 👋</h2>
      <p>{user.email}</p>
      <button onclick={logout}>Logout</button>
    </div>
    <Skills {token} />
    <Matches {token} onbooked={() => bookingVersion++} />
    {#key bookingVersion}
      <Bookings {token} {user} />
    {/key}
  {:else}
    <form class="card" onsubmit={submit}>
      <h2>{mode === "login" ? "Login" : "Create account"}</h2>

      {#if mode === "signup"}
        <input type="text" placeholder="Your name" bind:value={name} required />
      {/if}
      <input type="email" placeholder="Email" bind:value={email} required />
      <input type="password" placeholder="Password" bind:value={password} required />

      {#if error}
        <p class="error">{error}</p>
      {/if}

      <button type="submit">{mode === "login" ? "Login" : "Sign up"}</button>

      <p class="switch">
        {#if mode === "login"}
          New here?
          <a href="#signup" onclick={() => (mode = "signup")}>Create account</a>
        {:else}
          Already have an account?
          <a href="#login" onclick={() => (mode = "login")}>Login</a>
        {/if}
      </p>
    </form>
  {/if}
</main>

<style>
  main {
    max-width: 560px;
    margin: 40px auto;
    padding: 0 16px;
  }
  h1 {
    text-align: center;
    color: #4f46e5;
  }
  .card {
    background: white;
    padding: 24px;
    border-radius: 12px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.08);
    display: flex;
    flex-direction: column;
    gap: 12px;
  }
  input {
    padding: 10px;
    border: 1px solid #ccc;
    border-radius: 8px;
    font-size: 15px;
  }
  button {
    padding: 10px;
    border: none;
    border-radius: 8px;
    background: #4f46e5;
    color: white;
    font-size: 15px;
    cursor: pointer;
  }
  .error {
    color: #dc2626;
    margin: 0;
  }
  .switch {
    margin: 0;
    font-size: 14px;
    text-align: center;
  }
</style>