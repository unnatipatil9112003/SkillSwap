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

<section class="card">
  <h2>My Skills</h2>

  <form onsubmit={addSkill}>
    <input
      type="text"
      placeholder="Skill name, e.g. Excel"
      bind:value={skillName}
      required
    />
    <select bind:value={type}>
      <option value="teach">I can teach</option>
      <option value="learn">I want to learn</option>
    </select>
    <button type="submit">Add</button>
  </form>

  {#if error}
    <p class="error">{error}</p>
  {/if}

  <div class="columns">
    <div>
      <h3>I can teach</h3>
      {#each teachSkills as s (s.id)}
        <div class="chip">
          {s.skill.name}
          <button class="x" onclick={() => removeSkill(s.id)}>×</button>
        </div>
      {:else}
        <p class="empty">Nothing added yet</p>
      {/each}
    </div>

    <div>
      <h3>I want to learn</h3>
      {#each learnSkills as s (s.id)}
        <div class="chip">
          {s.skill.name}
          <button class="x" onclick={() => removeSkill(s.id)}>×</button>
        </div>
      {:else}
        <p class="empty">Nothing added yet</p>
      {/each}
    </div>
  </div>
</section>

<style>
  .card {
    background: white;
    padding: 24px;
    border-radius: 12px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.08);
    margin-top: 16px;
  }
  form {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  input,
  select {
    padding: 10px;
    border: 1px solid #ccc;
    border-radius: 8px;
    font-size: 15px;
  }
  input {
    flex: 1;
    min-width: 140px;
  }
  button {
    padding: 10px 16px;
    border: none;
    border-radius: 8px;
    background: #4f46e5;
    color: white;
    cursor: pointer;
  }
  .columns {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-top: 16px;
  }
  h3 {
    font-size: 15px;
    margin: 0 0 8px;
  }
  .chip {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #eef2ff;
    padding: 6px 10px;
    border-radius: 20px;
    margin-bottom: 6px;
  }
  .x {
    background: none;
    color: #dc2626;
    padding: 0 4px;
    font-size: 18px;
  }
  .empty {
    color: #888;
    font-size: 14px;
    margin: 0;
  }
  .error {
    color: #dc2626;
  }
</style>