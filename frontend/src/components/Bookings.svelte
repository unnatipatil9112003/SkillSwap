<script>
  import { api } from "../api.js";

  let { token, user } = $props();

  let bookings = $state([]);
  let error = $state("");

  async function loadBookings() {
    try {
      bookings = await api("/bookings", { token });
    } catch (e) {
      error = e.message;
    }
  }

  async function respond(id, status) {
    error = "";
    try {
      await api(`/bookings/${id}`, { method: "PATCH", body: { status }, token });
      await loadBookings();
    } catch (e) {
      error = e.message;
    }
  }

  async function cancel(id) {
    if (!confirm("Cancel this session?")) return;
    error = "";
    try {
      await api(`/bookings/${id}/cancel`, { method: "PATCH", token });
      await loadBookings();
    } catch (e) {
      error = e.message;
    }
  }

  function formatTime(iso) {
    return new Date(iso).toLocaleString("en-IN", {
      dateStyle: "medium",
      timeStyle: "short",
    });
  }

  loadBookings();
</script>

<div class="stack">
  <div>
    <h2>Sessions</h2>
    <p class="muted">Requests you sent and received.</p>
  </div>

  {#if error}
    <div class="alert alert-error">{error}</div>
  {/if}

  {#each bookings as b (b.id)}
    <article class="card booking">
      <div>
        <p>
          {#if b.requester.id === user.id}
            You asked <b>{b.receiver.name}</b> to teach <b>{b.skill_name}</b>
          {:else}
            <b>{b.requester.name}</b> asked you to teach <b>{b.skill_name}</b>
          {/if}
        </p>
        <p class="muted">{formatTime(b.scheduled_at)}</p>
      </div>

      <div class="actions">
        <span class="badge badge-{b.status}">{b.status}</span>
        {#if b.receiver.id === user.id && b.status === "pending"}
          <button class="btn btn-success btn-sm" onclick={() => respond(b.id, "accepted")}>
            Accept
          </button>
          <button class="btn btn-secondary btn-sm" onclick={() => respond(b.id, "rejected")}>
            Reject
          </button>
        {/if}
        {#if b.requester.id === user.id && (b.status === "pending" || b.status === "accepted")}
          <button class="btn btn-ghost-danger btn-sm" onclick={() => cancel(b.id)}>
            Cancel
          </button>
        {/if}
      </div>
    </article>
  {:else}
    <div class="card empty-state">No sessions yet.</div>
  {/each}
</div>

<style>
  .booking {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
  }
  .actions {
    display: flex;
    align-items: center;
    gap: 8px;
  }
</style>