# System Design: Mass Bunk Coordinator & Attendance Optimizer

## 1. Executive Summary
This project aims to build a "Mass Bunk" coordination platform that also serves as an individual attendance tracker. The tool is framed as an "Attendance Management & Optimization Utility" to ensure compliance with college regulations while helping students manage their schedules effectively.

## 2. Competitive Analysis (Research Phase)
Based on an analysis of top-rated tools like **BunkWise**, **BunkMate**, and **College Attendance Tracker**:

| Feature | BunkWise | BunkMate | Proposed Solution |
| :--- | :--- | :--- | :--- |
| **Primary Goal** | Individual Tracking | Individual Tracking | **Group Coordination** & Individual Tracking |
| **Privacy** | Local Storage | Open Source / Local | **Anonymous Voting** (No PII stored) |
| **Logic** | Standard %, Safe Bunks | Safe Bunks | **Custom Formula** (Safety Margin) |
| **Group Sync** | No | Timetable Sharing | **Real-time Voting Rooms** |

**Gap Identified:** Existing tools focus on *individual* stats. There is no streamlined way for a Class Representative (CR) to coordinate a "mass bunk" (collective leave) based on the aggregate safety margin of the entire class.

## 3. Core Logic: The "Safe Bunk" Algorithm

The system uses a pessimistic calculation to determine the "Safe Margin" ($S$) for upcoming classes.

**Formula:**
$$S = \left\lfloor \frac{A \cdot 100}{T} \right\rfloor - C$$

**Where:**
*   $S$ = Safe Bunks (Number of future consecutive classes that can be missed)
*   $A$ = Classes Attended
*   $T$ = Target Attendance Percentage (e.g., 75)
*   $C$ = Total Classes Held

**Example:**
*   Attended ($A$): 20
*   Total ($C$): 22
*   Target ($T$): 75%
*   $S = \lfloor \frac{20 \cdot 100}{75} \rfloor - 22 = \lfloor 26.66 \rfloor - 22 = 26 - 22 = 4$
*   Result: The student can safely miss 4 more classes.

## 4. Database Schema (PostgreSQL/Supabase ready)

The system requires real-time coordination. We will use a lightweight schema centered around "Rooms".

### Table: `rooms`
| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | UUID | Primary Key |
| `code` | VARCHAR(6) | Unique join code (e.g., "CSE-24") |
| `name` | VARCHAR | Room Name (e.g., "Section A") |
| `created_at` | TIMESTAMP | Creation time |

### Table: `votes`
| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | UUID | Primary Key |
| `room_id` | UUID | FK to `rooms` |
| `date` | DATE | The proposed bunk date |
| `vote` | ENUM | 'YES', 'NO' |
| `anonymous_id` | VARCHAR | Hashed session ID (ensures 1 vote per user without login) |

### Table: `users` (Optional - Minimal Profile)
*   No strict user table required for MVP; users are identified by session tokens to maximize privacy.

## 5. Technical Stack
*   **Frontend:** Next.js (React)
*   **Styling:** Tailwind CSS (Mobile First)
*   **Backend Logic:** Server Actions / API Routes
*   **Validator:** Python (PDF extraction for timetable verification)

## 6. Security & Ethics
*   Technical measures to prevent spam voting (fingerprinting/cookies).
*   Disclaimer: "This tool is for schedule optimization. Attendance policies are strict."
