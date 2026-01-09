# Virtual Companion — Phase 0 Requirements (MVP)

Repo: virtual-companion

Core philosophy: You can talk, more talk, keep talking until you feel Happy. 


## Functional Requirements (FR)

### FR-001 — User Authentication (JWT)
**Description:** The system shall allow users to sign up and log in securely, issuing a JWT for authenticated requests.

**Acceptance Criteria:**
- User can create an account with email + password.
- User can log in with valid credentials.
- On successful login, a JWT access token is returned.
- Protected endpoints reject requests without a valid token.


### FR-002 — Companion Session (Text Chat)
**Description:** The system shall allow an authenticated user to start and continue a text-based conversation session with the companion.

**Acceptance Criteria:**
- User can start a new chat session.
- User can send a message and receive a companion reply.
- Messages are returned in order (user → assistant).
- Session has a unique identifier.


### FR-003 — Conversation History Storage
**Description:** The system shall store chat messages per user and per session.

**Acceptance Criteria:**
- Each message is stored with: user_id, session_id, role (user/assistant), content, timestamp.
- User can fetch past sessions (list).
- User can fetch messages for a selected session.


### FR-004 — Safety Guardrails (MVP)
**Description:** The system shall enforce safety rules in conversation behavior.

**Acceptance Criteria:**
- Companion discourages isolation dependence.
- Companion refuses disallowed content.
- Companion provides crisis-safe responses when needed.
- Safety behavior is applied consistently.


### FR-005 — Companion Persona Configuration (Simple)
**Description:** The system shall support a basic, consistent companion persona via prompt configuration.

**Acceptance Criteria:**
- Persona rules exist in a single configurable location.
- Companion tone and boundaries remain consistent.
- No voice cloning or impersonation.


## Non-Functional Requirements (NFR)

### NFR-001 — Security
- Passwords stored hashed.
- Secrets via environment variables only.
- JWT-based access control.

### NFR-002 — Performance
- Chat responses return within reasonable time for MVP.

### NFR-003 — Reliability
- Messages are not lost after successful API response.

### NFR-004 — Maintainability
- Clear modular structure.
- Local setup documented.

### NFR-005 — Privacy
- Users access only their own data.
