<script>
  import { api } from "../api.js";

  let { token, onbooked } = $props();

  let matches = $state([]);
  let selectedSkill = $state({});
  let when = $state({});
  let error = $state("");
  let message = $state("");

  async function loadMatches() {
    try {
      matches = await api("/matches", { token });
    } catch (e) {
      error = e.message;
    }
  }

  async function book(match) {
    error = "";
    message = "";
    const id = match.user.id;
    const skill = selectedSkill[id] || match.they_can_teach_you[0];

    if (!when[id]) {
      error = "Please choose a date and time";
      return;
    }

    try {
      await api("/bookings", {
        method: "POST",
        body: { receiver_id: id, skill_name: skill, scheduled_at: when[id] },
        token,
      });
      message = `Request sent to ${match.user.name}`;
      when[id] = "";
      onbooked?.();
    } catch (e) {
      error = e.message;
    }
  }

  loadMatches();
</script>

<div class="stack">
  <div class="head">
    <div>
      <h2>Your Matches</h2>
      <p class="muted">Students whose skills fit yours.</p>
    </div>
    <button class="btn btn-secondary btn-sm" onclick={loadMatches}>Refresh</button>
  </div>

  {#if error}
    <div class="alert alert-error">{error}</div>
  {/if}
  {#if message}
    <div class="alert alert-success">{message}</div>
  {/if}

  {#each matches as m (m.user.id)}
    <article class="card match">
      <div class="who">
        <div class="avatar">{m.user.name.charAt(0).toUpperCase()}</div>
        <h3>{m.user.name}</h3>
        {#if m.perfect_match}
          <span class="badge badge-primary">Mutual match</span>
        {/if}
      </div>

      <div class="details">
        {#if m.they_can_teach_you.length}
          <p>
            <span class="label">Can teach you</span>
            <b>{m.they_can_teach_you.join(", ")}</b>
          </p>
        {/if}
        {#if m.you_can_teach_them.length}
          <p>
            <span class="label">You can teach</span>
            <b>{m.you_can_teach_them.join(", ")}</b>
          </p>
        {/if}
      </div>

      {#if m.they_can_teach_you.length}
        <div class="book">
          <select class="input" bind:value={selectedSkill[m.user.id]}>
            {#each m.they_can_teach_you as skill}
              <option value={skill}>{skill}</option>
            {/each}
          </select>
          <input class="input" type="datetime-local" bind:value={when[m.user.id]} />
          <button class="btn" onclick={() => book(m)}>Request session</button>
        </div>
      {:else}
        <p class="muted">They want to learn from you. They can send you a request.</p>
      {/if}
    </article>
  {:else}
    <div class="card empty-state">
      No matches yet. Add more skills to find learning partners.
    </div>
  {/each}
</div>

<style>
  .head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
  }
  .match {
    display: flex;
    flex-direction: column;
    gap: 12px;
  }
  .who {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .who .badge {
    margin-left: auto;
  }
  .avatar {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background: var(--primary-soft);
    color: var(--primary-dark);
    display: grid;
    place-items: center;
    font-weight: 600;
  }
  .details p {
    margin-top: 6px;
  }
  .label {
    display: inline-block;
    min-width: 110px;
    color: var(--muted);
    font-size: 13px;
  }
  .book {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    padding-top: 16px;
    border-top: 1px solid var(--border);
  }
  .book .input {
    width: auto;
  }
</style>