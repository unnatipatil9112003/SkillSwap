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
      message = `Request sent to ${match.user.name}!`;
      when[id] = "";
      onbooked?.();
    } catch (e) {
      error = e.message;
    }
  }

  loadMatches();
</script>

<section class="card">
  <div class="top">
    <h2>Your Matches</h2>
    <button class="small" onclick={loadMatches}>Refresh</button>
  </div>

  {#if error}
    <p class="error">{error}</p>
  {/if}
  {#if message}
    <p class="success">{message}</p>
  {/if}

  {#each matches as m (m.user.id)}
    <div class="match">
      <h3>
        {m.user.name}
        {#if m.perfect_match}
          <span class="badge">Perfect match ⭐</span>
        {/if}
      </h3>

      {#if m.they_can_teach_you.length}
        <p>They can teach you: <b>{m.they_can_teach_you.join(", ")}</b></p>
      {/if}
      {#if m.you_can_teach_them.length}
        <p>You can teach them: <b>{m.you_can_teach_them.join(", ")}</b></p>
      {/if}

      {#if m.they_can_teach_you.length}
        <div class="book">
          <select bind:value={selectedSkill[m.user.id]}>
            {#each m.they_can_teach_you as skill}
              <option value={skill}>{skill}</option>
            {/each}
          </select>
          <input type="datetime-local" bind:value={when[m.user.id]} />
          <button onclick={() => book(m)}>Request session</button>
        </div>
      {:else}
        <p class="hint">They want to learn from you. They can send you a request.</p>
      {/if}
    </div>
  {:else}
    <p class="empty">No matches yet. Add more skills to find partners.</p>
  {/each}
</section>

<style>
  .card {
    background: white;
    padding: 24px;
    border-radius: 12px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.08);
    margin-top: 16px;
  }
  .top {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  h2 {
    margin: 0;
  }
  h3 {
    margin: 0 0 6px;
  }
  p {
    margin: 4px 0;
  }
  .match {
    border: 1px solid #e5e7eb;
    border-radius: 10px;
    padding: 14px;
    margin-top: 12px;
  }
  .badge {
    background: #fef3c7;
    color: #92400e;
    font-size: 12px;
    padding: 2px 8px;
    border-radius: 12px;
    margin-left: 6px;
  }
  .book {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin-top: 10px;
  }
  select,
  input {
    padding: 8px;
    border: 1px solid #ccc;
    border-radius: 8px;
  }
  button {
    padding: 8px 14px;
    border: none;
    border-radius: 8px;
    background: #4f46e5;
    color: white;
    cursor: pointer;
  }
  .small {
    padding: 6px 12px;
    font-size: 13px;
  }
  .error {
    color: #dc2626;
  }
  .success {
    color: #16a34a;
  }
  .hint,
  .empty {
    color: #888;
    font-size: 14px;
  }
</style>