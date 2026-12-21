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

  function formatTime(iso) {
    return new Date(iso).toLocaleString("en-IN", {
      dateStyle: "medium",
      timeStyle: "short",
    });
  }

  loadBookings();
</script>

<section class="card">
  <h2>My Sessions</h2>

  {#if error}
    <p class="error">{error}</p>
  {/if}

  {#each bookings as b (b.id)}
    <div class="booking">
      <div>
        {#if b.requester.id === user.id}
          You asked <b>{b.receiver.name}</b> to teach <b>{b.skill_name}</b>
        {:else}
          <b>{b.requester.name}</b> asked you to teach <b>{b.skill_name}</b>
        {/if}
        <div class="time">{formatTime(b.scheduled_at)}</div>
      </div>

      <div class="right">
        <span class="status {b.status}">{b.status}</span>
        {#if b.receiver.id === user.id && b.status === "pending"}
          <button class="yes" onclick={() => respond(b.id, "accepted")}>Accept</button>
          <button class="no" onclick={() => respond(b.id, "rejected")}>Reject</button>
        {/if}
      </div>
    </div>
  {:else}
    <p class="empty">No sessions yet.</p>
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
  h2 {
    margin: 0 0 8px;
  }
  .booking {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
    border: 1px solid #e5e7eb;
    border-radius: 10px;
    padding: 12px;
    margin-top: 10px;
  }
  .time {
    color: #666;
    font-size: 14px;
    margin-top: 2px;
  }
  .right {
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .status {
    font-size: 12px;
    padding: 3px 10px;
    border-radius: 12px;
    text-transform: capitalize;
  }
  .pending {
    background: #fef3c7;
    color: #92400e;
  }
  .accepted {
    background: #dcfce7;
    color: #166534;
  }
  .rejected {
    background: #fee2e2;
    color: #991b1b;
  }
  button {
    padding: 6px 12px;
    border: none;
    border-radius: 8px;
    color: white;
    cursor: pointer;
  }
  .yes {
    background: #16a34a;
  }
  .no {
    background: #dc2626;
  }
  .error {
    color: #dc2626;
  }
  .empty {
    color: #888;
    font-size: 14px;
  }
</style>