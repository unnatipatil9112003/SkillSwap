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
  let tab = $state("skills");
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
      tab = "skills";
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

  function goToSessions() {
    bookingVersion++;
    tab = "sessions";
  }

  if (token) loadUser();
</script>

{#if user}
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand">SkillSwap</div>
      <nav>
        <button class:active={tab === "skills"} onclick={() => (tab = "skills")}>
          My Skills
        </button>
        <button class:active={tab === "matches"} onclick={() => (tab = "matches")}>
          Matches
        </button>
        <button class:active={tab === "sessions"} onclick={() => (tab = "sessions")}>
          Sessions
        </button>
      </nav>
      <div class="user">
        <span>{user.name}</span>
        <button class="btn btn-secondary btn-sm" onclick={logout}>Logout</button>
      </div>
    </div>
  </header>

  <main class="container">
    {#if tab === "skills"}
      <Skills {token} />
    {:else if tab === "matches"}
      <Matches {token} onbooked={goToSessions} />
    {:else}
      {#key bookingVersion}
        <Bookings {token} {user} />
      {/key}
    {/if}
  </main>
{:else if token}
  <main class="container">
    <p class="muted">Loading...</p>
  </main>
{:else}
  <div class="auth">
    <section class="auth-brand">
      <div class="brand">SkillSwap</div>
      <h1>Learn a skill. Teach a skill.</h1>
      <p>
        A peer-to-peer skill exchange for students. Share what you know and learn
        something new in return.
      </p>
      <ul>
        <li>List the skills you can teach and want to learn</li>
        <li>Get matched with students whose skills fit yours</li>
        <li>Book sessions at a time that works for both of you</li>
      </ul>
    </section>

    <section class="auth-form">
      <form class="card auth-card" onsubmit={submit}>
        <div>
          <h2>{mode === "login" ? "Sign in to your account" : "Create your account"}</h2>
          <p class="muted">
            {mode === "login" ? "Welcome back." : "It only takes a minute."}
          </p>
        </div>

        {#if mode === "signup"}
          <label class="field">
            Full name
            <input class="input" type="text" bind:value={name} required />
          </label>
        {/if}

        <label class="field">
          Email
          <input class="input" type="email" bind:value={email} required />
        </label>

        <label class="field">
          Password
          <input class="input" type="password" bind:value={password} required />
        </label>

        {#if error}
          <div class="alert alert-error">{error}</div>
        {/if}

        <button class="btn btn-block" type="submit">
          {mode === "login" ? "Sign in" : "Create account"}
        </button>

        <p class="muted switch">
          {#if mode === "login"}
            New to SkillSwap?
            <button type="button" class="link" onclick={() => (mode = "signup")}>
              Create an account
            </button>
          {:else}
            Already have an account?
            <button type="button" class="link" onclick={() => (mode = "login")}>
              Sign in
            </button>
          {/if}
        </p>
      </form>
    </section>
  </div>
{/if}

<style>
  .topbar {
    background: var(--navy);
    color: #fff;
  }
  .topbar-inner {
    max-width: 880px;
    margin: 0 auto;
    padding: 0 20px;
    height: 60px;
    display: flex;
    align-items: center;
    gap: 24px;
  }
  .brand {
    font-weight: 700;
    font-size: 18px;
    letter-spacing: -0.01em;
  }
  nav {
    display: flex;
    gap: 4px;
    flex: 1;
  }
  nav button {
    background: none;
    border: none;
    color: #cbd5e1;
    font: inherit;
    font-weight: 500;
    padding: 8px 14px;
    border-radius: 8px;
    cursor: pointer;
  }
  nav button:hover {
    color: #fff;
    background: rgba(255, 255, 255, 0.08);
  }
  nav button.active {
    color: #fff;
    background: rgba(255, 255, 255, 0.14);
  }
  .user {
    display: flex;
    align-items: center;
    gap: 12px;
    font-size: 14px;
    color: #cbd5e1;
  }

  .auth {
    min-height: 100vh;
    display: grid;
    grid-template-columns: 1fr 1fr;
  }
  .auth-brand {
    background: var(--navy);
    color: #fff;
    padding: 64px 56px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 20px;
  }
  .auth-brand h1 {
    font-size: 32px;
    font-weight: 700;
    letter-spacing: -0.02em;
    line-height: 1.2;
  }
  .auth-brand p {
    color: #cbd5e1;
    max-width: 420px;
  }
  .auth-brand ul {
    margin: 0;
    padding-left: 18px;
    color: #cbd5e1;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .auth-form {
    display: grid;
    place-items: center;
    padding: 32px 20px;
  }
  .auth-card {
    width: 100%;
    max-width: 400px;
    display: flex;
    flex-direction: column;
    gap: 16px;
    padding: 28px;
  }
  .switch {
    text-align: center;
  }
    .auth-brand {
    position: relative;
    overflow: hidden;
  }
  .auth-brand::after {
    content: "";
    position: absolute;
    right: -90px;
    bottom: -90px;
    width: 340px;
    height: 340px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.08);
    pointer-events: none;
  }

  @media (max-width: 800px) {
    .auth {
      grid-template-columns: 1fr;
    }
    .auth-brand {
      padding: 32px 24px;
    }
  }
  @media (max-width: 640px) {
    .topbar-inner {
      height: auto;
      flex-wrap: wrap;
      padding: 10px 20px;
      gap: 8px;
    }
    nav {
      order: 3;
      flex-basis: 100%;
    }
    .user {
      margin-left: auto;
    }
    .user span {
      display: none;
    }
  }
</style>