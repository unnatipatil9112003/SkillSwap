# SkillSwap
Students teach a skill and learn a skill from each other.
Tech: FastAPI, PostgreSQL, Svelte

## Live Demo
- **App:** https://skill-swap-ten-opal.vercel.app
- **API docs:** https://skillswap-api-p9gm.onrender.com/docs

The backend runs on a free server that sleeps when idle, so the first load can take about a minute.
Create your own account on the signup screen to try it.

## Project Structure
```
skillswap/
├── backend/
│   ├── main.py          # API endpoints
│   ├── models.py        # Database tables
│   ├── schemas.py       # Data validation## Project Structure
```
skillswap/
├── backend/
│   ├── main.py          # API endpoints
│   ├── models.py        # Database tables
│   ├── schemas.py       # Data validation
│   ├── security.py      # Password hashing and JWT
│   ├── auth.py          # Login check for protected routes
│   └── database.py      # Database connection
├── frontend/
│   └── src/
│       ├── App.svelte           # Layout, navigation and login
│       ├── api.js               # Helper to call the backend
│       └── components/          # Skills, Matches, Bookings
└── render.yaml          # Deployment settings
```

## API Endpoints
| Method | Endpoint | What it does |
|---|---|---|
| POST | `/signup` | Create an account |
| POST | `/login` | Log in and get a token |
| GET | `/me` | Get the logged-in user |
| GET | `/skills` | List all skills |
| POST | `/my-skills` | Add a skill to teach or learn |
| GET | `/my-skills` | List my skills |
| DELETE | `/my-skills/{id}` | Remove one of my skills |
| GET | `/matches` | Find students with matching skills |
| POST | `/bookings` | Request a session |
| GET | `/bookings` | List my sessions |
| PATCH | `/bookings/{id}` | Accept or reject a request |
│   ├── security.py      # Password hashing and JWT
│   ├── auth.py          # Login check for protected routes
│   └── database.py      # Database connection
├── frontend/
│   └── src/
│       ├── App.svelte           # Layout, navigation and login
│       ├── api.js               # Helper to call the backend
│       └── components/          # Skills, Matches, Bookings
└── render.yaml          # Deployment settings
```

## API Endpoints
| Method | Endpoint | What it does |
|---|---|---|
| POST | `/signup` | Create an account |
| POST | `/login` | Log in and get a token |
| GET | `/me` | Get the logged-in user |
| GET | `/skills` | List all skills |
| POST | `/my-skills` | Add a skill to teach or learn |
| GET | `/my-skills` | List my skills |
| DELETE | `/my-skills/{id}` | Remove one of my skills |
| GET | `/matches` | Find students with matching skills |
| POST | `/bookings` | Request a session |
| GET | `/bookings` | List my sessions |
| PATCH | `/bookings/{id}` | Accept or reject a request |



## Future Improvements
- Block booking dates in the past
- Let users cancel a session they requested
- Check that a person really teaches the skill being requested
- Add profile editing and a "forgot password" flow
- Add automated tests for the API