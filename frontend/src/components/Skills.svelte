<script>
  import { api } from "../api.js";

  let { token } = $props();

  let skills = $state([]);
  let skillName = $state("");
  let type = $state("teach");
  let error = $state("");

  let teachSkills = $derived(skills.filter((s) => s.type === "teach"));
  let learnSkills = $derived(skills.filter((s) => s.type === "learn"));

  async function loadSkills() {
    try {
      skills = await api("/my-skills", { token });
    } catch (e) {
      error = e.message;
    }
  }

  async function addSkill(event) {
    event.preventDefault();
    error = "";
    try {
      await api("/my-skills", {
        method: "POST",
        body: { skill_name: skillName, type },
        token,
      });
      skillName = "";
      await loadSkills();
    } catch (e) {
      error = e.message;
    }
  }

  async function removeSkill(id) {
    try {
      await api(`/my-skills/${id}`, { method: "DELETE", token });
      await loadSkills();
    } catch (e) {
      error = e.message;
    }
  }

  loadSkills();
</script>

<div class="stack">
  <div>
    <h2>My Skills</h2>
    <p class="muted">Add what you can teach and what you want to learn.</p>
  </div>

  <form class="card add-form" onsubmit={addSkill}>
    <input
      class="input"
      type="text"
      placeholder="Skill name, e.g. Excel"
      bind:value={skillName}
      required
    />
    <select class="input type-select" bind:value={type}>
      <option value="teach">I can teach</option>
      <option value="learn">I want to learn</option>
    </select>
    <button class="btn" type="submit">Add skill</button>
  </form>

  {#if error}
    <div class="alert alert-error">{error}</div>
  {/if}

  <div class="columns">
    <section class="card">
      <div class="card-head">
        <h3>I can teach</h3>
        <span class="badge badge-primary">{teachSkills.length}</span>
      </div>
      <ul class="list">
        {#each teachSkills as s (s.id)}
          <li>
            <span>{s.skill.name}</span>
            <button class="btn btn-ghost-danger btn-sm" onclick={() => removeSkill(s.id)}>
              Remove
            </button>
          </li>
        {:else}
          <li class="empty">No skills added yet</li>
        {/each}
      </ul>
    </section>

    <section class="card">
      <div class="card-head">
        <h3>I want to learn</h3>
        <span class="badge badge-primary">{learnSkills.length}</span>
      </div>
      <ul class="list">
        {#each learnSkills as s (s.id)}
          <li>
            <span>{s.skill.name}</span>
            <button class="btn btn-ghost-danger btn-sm" onclick={() => removeSkill(s.id)}>
              Remove
            </button>
          </li>
        {:else}
          <li class="empty">No skills added yet</li>
        {/each}
      </ul>
    </section>
  </div>
</div>

<style>
  .add-form {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    padding: 16px;
  }
  .add-form .input:first-child {
    flex: 1;
    min-width: 180px;
  }
  .type-select {
    width: auto;
  }
  .columns {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
  }
  .card-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
  }
  .list {
    list-style: none;
    margin: 0;
    padding: 0;
  }
  .list li {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 0;
    border-top: 1px solid var(--border);
  }
  .list li:first-child {
    border-top: none;
  }
  .empty {
    color: var(--muted);
    font-size: 14px;
  }
  @media (max-width: 640px) {
    .columns {
      grid-template-columns: 1fr;
    }
  }
</style>