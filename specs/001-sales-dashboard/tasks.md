# Tasks: E-Commerce Sales Analytics Dashboard

**Input**: Design documents from `/specs/001-sales-dashboard/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: No automated tests in Phase 1 (manual browser testing only per plan.md)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: Files at repository root (app.py, pyproject.toml, etc.)
- **Data**: data/sales-data.csv (existing)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization with uv, dependencies, and basic Streamlit structure

- [x] T001 Create pyproject.toml with project metadata and dependencies (streamlit, pandas, plotly) in pyproject.toml
- [x] T002 Generate requirements.txt for Streamlit Community Cloud deployment in requirements.txt
- [x] T003 [P] Create .gitignore to exclude .venv/, __pycache__/, .streamlit/ in .gitignore
- [x] T004 [P] Create README.md with project overview and setup instructions in README.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data loading and Streamlit app structure that ALL user stories depend on

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create app.py with Streamlit page config, title, and basic layout structure in app.py
- [x] T006 Implement load_data() function with @st.cache_data decorator and error handling in app.py
- [x] T007 Add data validation to check required columns exist (date, order_id, category, region, total_amount) in app.py

**Checkpoint**: Foundation ready - data loads successfully, basic page displays, user story implementation can begin

---

## Phase 3: User Story 1 - View KPIs at a Glance (Priority: P1)

**Goal**: Display Total Sales and Total Orders as prominent KPI cards at the top of the dashboard

**Independent Test**: Load dashboard in browser, verify Total Sales shows ~$650,000 formatted as currency, Total Orders shows 482 with thousand separators

### Implementation for User Story 1

- [x] T008 [US1] Implement calculate_total_sales(df) function returning sum of total_amount in app.py
- [x] T009 [US1] Implement calculate_total_orders(df) function returning count of unique order_ids in app.py
- [x] T010 [US1] Add KPI display section using st.columns() and st.metric() with formatted values in app.py
- [x] T011 [US1] Format Total Sales as currency with dollar sign and thousand separators (e.g., $650,000) in app.py
- [x] T012 [US1] Format Total Orders with thousand separators in app.py

**Checkpoint**: User Story 1 complete - KPIs visible at top of dashboard, correctly formatted

---

## Phase 4: User Story 2 - Analyze Sales Trends Over Time (Priority: P2)

**Goal**: Display a line chart showing monthly sales trend over 12 months

**Independent Test**: Load dashboard in browser, verify line chart shows 12 data points (one per month), hover tooltip displays exact values

### Implementation for User Story 2

- [x] T013 [US2] Implement calculate_monthly_sales(df) function grouping by month and summing total_amount in app.py
- [x] T014 [US2] Create sales trend line chart using plotly.express.line() in app.py
- [x] T015 [US2] Add chart title "Sales Trend Over Time" and axis labels (Month, Sales Amount) in app.py
- [x] T016 [US2] Configure interactive tooltips to show exact sales value on hover in app.py
- [x] T017 [US2] Display trend chart below KPIs using st.plotly_chart() with use_container_width=True in app.py

**Checkpoint**: User Story 2 complete - line chart displays monthly trend with tooltips

---

## Phase 5: User Story 3 - Compare Sales by Category (Priority: P3)

**Goal**: Display a bar chart showing sales by product category, sorted highest to lowest

**Independent Test**: Load dashboard in browser, verify bar chart shows all 5 categories sorted by value, hover tooltip displays exact amounts

### Implementation for User Story 3

- [x] T018 [US3] Implement calculate_category_sales(df) function grouping by category and summing total_amount in app.py
- [x] T019 [US3] Create category bar chart using plotly.express.bar() with horizontal orientation in app.py
- [x] T020 [US3] Sort bars by sales value descending (highest at top) in app.py
- [x] T021 [US3] Add chart title "Sales by Category" and configure tooltips in app.py

**Checkpoint**: User Story 3 complete - category breakdown chart displays correctly

---

## Phase 6: User Story 4 - Compare Sales by Region (Priority: P4)

**Goal**: Display a bar chart showing sales by geographic region, sorted highest to lowest

**Independent Test**: Load dashboard in browser, verify bar chart shows all 4 regions sorted by value, hover tooltip displays exact amounts

### Implementation for User Story 4

- [x] T022 [US4] Implement calculate_region_sales(df) function grouping by region and summing total_amount in app.py
- [x] T023 [US4] Create region bar chart using plotly.express.bar() with horizontal orientation in app.py
- [x] T024 [US4] Sort bars by sales value descending (highest at top) in app.py
- [x] T025 [US4] Add chart title "Sales by Region" and configure tooltips in app.py
- [x] T026 [US4] Arrange category and region charts side-by-side using st.columns() in app.py

**Checkpoint**: User Story 4 complete - region breakdown chart displays next to category chart

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final refinements for professional appearance and deployment readiness

- [ ] T027 Apply consistent Plotly theme (plotly_white) across all charts in app.py
- [ ] T028 Add professional color scheme for charts (accessible, business-appropriate) in app.py
- [ ] T029 Verify dashboard layout follows visual hierarchy: KPIs → Trend → Breakdowns in app.py
- [ ] T030 Test dashboard loads within 5 seconds with sample data
- [ ] T031 Validate quickstart.md instructions work end-to-end in specs/001-sales-dashboard/quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can proceed in priority order (P1 → P2 → P3 → P4)
  - Or in parallel if multiple developers available
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Independent of US1
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Independent of US1/US2
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Independent of US1/US2/US3 (but T026 depends on US3 for layout)

### Within Each User Story

Since all implementation is in app.py, tasks within each story should be done sequentially:
1. Calculation function first
2. Chart creation second
3. Styling and integration last

### Parallel Opportunities

- T003 and T004 can run in parallel (different files)
- After Phase 2, all four user stories CAN be developed in parallel by different developers (but recommend sequential for single developer to avoid merge conflicts in app.py)

---

## Parallel Example: Setup Phase

```bash
# Launch these tasks in parallel (different files):
Task: "Create .gitignore to exclude .venv/, __pycache__/, .streamlit/ in .gitignore"
Task: "Create README.md with project overview and setup instructions in README.md"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T004)
2. Complete Phase 2: Foundational (T005-T007)
3. Complete Phase 3: User Story 1 (T008-T012)
4. **STOP and VALIDATE**: Run `streamlit run app.py` and verify KPIs display
5. Deploy to Streamlit Community Cloud if ready for stakeholder preview

### Incremental Delivery

1. Complete Setup + Foundational → Basic app structure ready
2. Add User Story 1 (KPIs) → Test → Deploy (MVP!)
3. Add User Story 2 (Trend) → Test → Deploy
4. Add User Story 3 (Category) → Test → Deploy
5. Add User Story 4 (Region) → Test → Deploy
6. Polish phase → Final deployment

### Recommended Order for Single Developer

Execute tasks sequentially: T001 → T002 → T003 → ... → T031

Commit after each phase or logical group:
- After T004: "ECOM-X: add project setup files"
- After T007: "ECOM-X: add data loading foundation"
- After T012: "ECOM-X: add KPI display (US1)"
- After T017: "ECOM-X: add trend chart (US2)"
- After T021: "ECOM-X: add category chart (US3)"
- After T026: "ECOM-X: add region chart (US4)"
- After T031: "ECOM-X: polish and finalize dashboard"

---

## Notes

- All implementation tasks target app.py (single-file Streamlit app per plan.md)
- No automated tests included (Phase 1 uses manual browser testing)
- [P] marker only on setup tasks (T003, T004) since app.py tasks must be sequential
- Each user story can be demonstrated independently after its phase completes
- Commit with Jira issue keys per constitution (e.g., "ECOM-1: add sales dashboard")
