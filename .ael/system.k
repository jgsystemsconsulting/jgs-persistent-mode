import ael
import ael.impl
import ael.ref

# --- Intent: Requirements ---

ael.Requirement("multi_agent_install") {
    title = "Multi-agent skill and agent installation"
    statement = "The installer copies the 11-skill pack and optional 8 subagents (7 stage subagents plus pm-evolve) into supported native and transform agent hosts, and uninstalls only files owned by this pack."
}

ael.Requirement("v_model_traceability") {
    title = "V-model traceability and assertion oracles"
    statement = "The workflow links AC-n acceptance criteria to REQ-n requirements, declares Stage 3 Assertion Oracles and V-levels upfront, mandates Integration or Acceptance checks across boundaries, and audits bidirectional traceability at Stage 6."
}

ael.Requirement("cross_stage_rules") {
    title = "Cross-stage loop safety rules"
    statement = "The workflow enforces fail-first witness checks, finding triage (accept, reject, or defer) with proof, progress-based stalling after three rounds without improvement, read-only status reporting, resume reconciliation, an unconditional Operator Journey Debrief in the Completion Report (with fixed-budget retro.md entries, strictly read-only Try-3 probes re-validated on confirmation, and [STAGE 7 BYPASSED - PROVISIONAL] fallback), single final zero-edit confirmation for improve=N with unconfirmed_circles tracking and BLOCKED/red vs Accept known issues/yellow early-stop gating, and depth-1 real-directory root-anchored <root>/coverage/ and <root>/htmlcov/ F-full exclusions banning mid-run agent self-exemption."
}

ael.Requirement("lifecycle_master_docs") {
    title = "Default-on hybrid lifecycle master documents and VCRM"
    statement = "The workflow maintains default-on committed docs under docs/lifecycle/ (opt-out via no-lifecycle or docs/lifecycle/.disabled; zero-file exemption on fresh repos via lifecycle: no change) pairing five compact top-level master docs (prd.md, research.md, architecture.md, conditional ux.md, test-procedure.md with Master VCRM) with 1-elicit/ to 7-retro/ stage trees, 14 permanent L- namespaces, bounded pre-Plan read caps audited at Stage 6, link-only separation from docs/project/, and byte-equal gate-copy close-out publish for test-procedure.md VCRM columns 5 to 7 with zero F-full exclusions."
}

ael.Requirement("wave_parallel_execute") {
    title = "Wave-based parallel Stage 4 execution with single-worker fallback"
    statement = "In subagent mode on dispatch-capable hosts with >= 2 planned tasks, Stage 4 runs Path (a) deterministic waves: validating plan.md Files: allowlists (banning docs/lifecycle/, .persistent-mode/, and ancestor prefixes) and acyclic Depends on: edges, packing disjoint-file tasks up to max-parallel=N (1..6, default 3) into parallel waves of fresh dispatch-free pm-execute workers, enforcing the 3-step pre-wave ordering (parent flushes execution.md and state.md first, captures pre-wave snapshot second, dispatches wave workers third), guarding each wave with pre/post path and per-path content-digest checks (stray_edit and wave_collision), draining siblings on abort with priority elicit_gap > research_gap > plan_flaw, checkpointing execute_dispatch and execute_completed_tasks in state.md, and appending a final sequential Wave L lifecycle wave when enabled (recording flat depth-1 supersessions in execution.md, requiring human authorization for elicit.md narrowing, and tolerating expected active-to-superseded links in untouched 6-review/ and 7-retro/ close-out files pending terminal publish). Single-task, lifecycle-only, inline, and non-dispatch runs automatically fall back to Path (b) single-worker sequential execution."
}

ael.Requirement("bmad_interoperability") {
    title = "BMAD repository interoperability and planning-artifact write boundary"
    statement = "Phase 0 detects BMAD-governed repositories (_bmad/ and _bmad-output/planning-artifacts/, unless no-bmad is passed), sets bmad_mode: enabled, disables shadow docs/lifecycle/ by default unless with-lifecycle is passed, forbids _bmad-output/planning-artifacts/ (and ancestor prefixes) in Stage 4 code worker Files: allowlists, pauses pre-Stage-4 on non-none bmad_prereq, audits BMAD boundaries in Stages 5-6, and emits a BMAD Closeout Handoff in Stage 7."
}

ael.Requirement("capability_evolution") {
    title = "Opt-in multi-lens capability evolution audit and human-gated recursive execution"
    statement = "The opt-in persistent-evolve sibling skill performs a multi-lens capability improvement audit: building a CAP-n capability inventory, running 5 read-only parallel lenses (outcome, depth, leverage, experience, enabler) plus an adversarial challenger and opt-in bounded --with-market research (OFF by default), ranking proposals with the [ENHANCE]/[CONNECT]/[NEW] elevate-first rubric across 4 priority tiers, writing a planning report and persistent backlog under .persistent-mode/evolve/ (plus guarded --out), enforcing a hard human approval gate before batch-approved recursive inner persistent-mode execution and re-audit, wiring a thin <= 5-line pre-Phase-0 dispatch hook in persistent-mode/SKILL.md, and respecting read-only docs/lifecycle/ caps and BMAD write-boundary and bmad_prereq interoperability."
}

ael.Requirement("stage_craft_references") {
    title = "Stage-owned engineering craft references and companion skill hooks"
    statement = "The 8 stage and audit skills ship 13 compact (<= 85-line) bundled engineering craft references under skills/<stage>/references/*.md (zero files under skills/persistent-mode/references/) paired with uniform Craft References and Companion Skills hooks and 8 pm-* agent mirrors enforcing a 3-step resolution order (data-only repo AGENTS.md binding allowlisted by ^[a-z][a-z0-9-]{1,48}$ -> installed jgs-se-skills se-* canonical skill -> bundled references/ fallback), conditional ux_surface loading, Wave L anti-flattening lossless transcription, Stage 6 split-severity (MAJOR/MINOR) craft QA scoped to new or modified entries, an optional read-only 0/2/1 companion validator script contract, and plain code-span pre-publication naming of jgsystemsconsulting/jgs-se-skills inside the fixed 10-skill / 8-agent pack surface."
}

ael.Requirement("guided_prompt_setup") {
    title = "Interactive read-only guided setup and prompt builder"
    statement = "The isolated 11th sibling skill persistent-setup (with zero bundled references/ and no pm-setup agent mirror) guides operators through run mode, profiles, custom flags, and an optional structured task brief via a strictly read-only pre-launch repository probe and explicit Launch now / Copy prompt only gate, wired from skills/persistent-mode/SKILL.md (kept <= 66,000 bytes LF and <= 76,800 bytes worst-case CRLF) via a thin pre-Phase-0 setup/empty-args dispatch hook plus Phase 0 bare-task option (3), enforcing automatic max-rounds headroom (minimum clean rounds improve + 2; recommended 5 when improve == 0 and improve + 4 when improve > 0; Iterative polish preset improve=2 max-rounds=6), safe token ordering, and persistent-evolve --out protected-boundary validation, and handing pre-seeded briefs directly into Stage 1 (persistent-elicit) without re-asking answered fields."
}

ael.Requirement("release_parity") {
    title = "Release hygiene and version parity"
    statement = "The release gate enforces exact 11-skill, 8-agent, and 13-reference sets, copyright and SPDX headers, secret and local-path hygiene, zero U+2014 in skills and references, and identical semver across RELEASE-INFO.txt, manifests, CHANGELOG.md, CITATION.cff, README.md, and docs/index.html."
}

# --- Intent: Constraints ---

ael.Constraint("exact_pack_surface") {
    title = "Fixed 11-skill and 8-agent surface"
    statement = "The pack intentionally extends the v0.8.0 surface (which added persistent-evolve and pm-evolve) by one isolated interactive sibling skill (persistent-setup, with zero bundled references and no pm-setup agent) to keep persistent-mode lean; changes must keep the exact 11 skills, 8 subagents, and 13 bundled craft references without adding unapproved skills, agents, or separate traceability generator tools."
    category = "compatibility"
    scope = [ref.component("skills_pack"), ref.component("stage_agents"), ref.component("release_gate")]
}

ael.Constraint("ci_read_only") {
    title = "Read-only CI validation"
    statement = "The validate.yml GitHub Actions workflow runs with read-all permissions and must not execute checked-out repository code."
    category = "security"
    scope = [ref.component("release_gate")]
}

# --- Intent: Invariants ---

ael.Invariant("safe_filesystem_ops") {
    title = "Refuse links and foreign files"
    statement = "Install and uninstall never follow symlinks, junctions, or link ancestors, and never overwrite or delete files lacking the pack ownership marker."
    scope = [ref.component("installer")]
}

ael.Invariant("version_parity") {
    title = "Single semver across release targets"
    statement = "Every gate-checked manifest and documentation target matches the Version and Tag declared in RELEASE-INFO.txt."
    scope = [ref.component("version_sync"), ref.component("release_gate")]
}

# --- Reasoning: Decisions & Assumptions ---

ael.Decision("prose_in_place") {
    title = "Extend existing prose and tables in place"
    statement = "Traceability columns and cross-stage rules live as prose inside existing skills and agent mirrors; scripts/sync_version.py is the only added helper script."
    rationale = "Matches AD-1 and AD-6 from docs/project/architecture.md while avoiding extra runtime dependencies or new schemas."
    motivated_by = [ref.constraint("exact_pack_surface"), ref.requirement("v_model_traceability"), ref.requirement("cross_stage_rules")]
    governs = [ref.component("skills_pack"), ref.component("stage_agents"), ref.component("version_sync")]
    rejected_alternatives = {
        external_traceability_tool = "Adds a separate schema, generator, and maintenance surface beyond markdown tables."
        new_skill_or_agent = "Expands the published 10-skill / 8-agent surface beyond the approved v0.8.0 pack."
    }
}

ael.Decision("ac_ref_and_oracle") {
    title = "Pre-declared oracles and binary AC Ref values"
    statement = "AC Ref accepts only AC-n or Constraint, and Stage 3 declares the Assertion Oracle per REQ-n before Stage 4 implements tests."
    rationale = "Matches AD-2 and AD-3 from docs/project/architecture.md to prevent Stage 4 from authoring self-passing tests."
    motivated_by = [ref.requirement("v_model_traceability")]
    governs = [ref.component("skills_pack"), ref.component("stage_agents")]
    rejected_alternatives = {
        third_ac_ref_value = "Ambiguous AC Ref values weaken traceability audits."
    }
}

ael.Decision("version_sync_and_gate") {
    title = "Separate version stamping from read-only verification"
    statement = "scripts/sync_version.py stamps versions from RELEASE-INFO.txt across target files, and scripts/check_release.py independently verifies parity alongside validate.yml."
    rationale = "Matches AD-5 from docs/project/architecture.md so CI remains read-only and never mutates the checkout."
    motivated_by = [ref.requirement("release_parity"), ref.constraint("ci_read_only")]
    governs = [ref.component("version_sync"), ref.component("release_gate")]
    assumes = [ref.assumption("git_cli_available")]
    rejected_alternatives = {
        ci_auto_bump = "Violates the read-only CI constraint."
    }
}

ael.Decision("keep_release_tools_separate") {
    title = "Keep installer independent of maintainer scripts"
    statement = "install.py does not import or shell out to scripts/check_release.py or scripts/sync_version.py."
    rationale = "End users run install.py standalone with Python stdlib only; maintainer gates stay under scripts/."
    motivated_by = [ref.requirement("multi_agent_install")]
    governs = [ref.component("installer")]
    rejected_alternatives = {
        share_helper_module = "Adds coupling and packaging requirements for standalone installer execution."
    }
}

ael.Decision("preserve_agent_pins") {
    title = "Preserve custom agent frontmatter pins on upgrade"
    statement = "When --force overwrites a pack-owned agent file, frontmatter keys outside name, description, and tools are retained from the existing target."
    rationale = "Allows users to pin local fields such as model or mcp without losing them during pack updates."
    motivated_by = [ref.requirement("multi_agent_install")]
    governs = [ref.component("installer")]
    rejected_alternatives = {
        full_overwrite = "Silently discards user-configured agent pins on every update."
    }
}

ael.Decision("default_on_hybrid_lifecycle") {
    title = "Default-on hybrid master docs with gate-copy VCRM close-out"
    statement = "Supersedes v0.4.0 opt-in (AD-7/req-9) with default-on docs/lifecycle/ (explicit opt-out via no-lifecycle or docs/lifecycle/.disabled), five top-level master docs above 1-elicit/ to 7-retro/, conditional UX via ux_surface, and close-out updates restricted to test-procedure.md VCRM columns 5 to 7 under gate copies without adding F-full exclusions."
    rationale = "Matches AD-12 to AD-14: gives humans cohesive PRD/Research/Architecture/UX/Test docs while keeping agent reads bounded, preserving v0.4.0 stage trees, keeping docs/project/ untouched, and staying inside the fixed 9-skill and 7-agent surface."
    motivated_by = [ref.requirement("lifecycle_master_docs"), ref.constraint("exact_pack_surface")]
    governs = [ref.component("skills_pack"), ref.component("stage_agents")]
    rejected_alternatives = {
        silent_opt_in = "Left projects without reusable lifecycle docs unless users remembered to enable them."
        monolithic_docs_only = "Unbounded master files blow agent context budgets on larger repositories."
        dual_write_docs_project = "Couples portable MPL-2.0 pack to private Superpowers entry_pins.py contracts."
        fingerprint_exclusion = "Removing close-out paths from F-full weakens confirmation-pass tree integrity."
    }
}

ael.Decision("shared_tree_disjoint_waves") {
    title = "Parent-orchestrated disjoint-file waves on shared worktree with dispatch-free workers"
    statement = "Parallel Stage 4 execution runs on the shared worktree via parent-computed disjoint normalised Files: waves rather than git worktrees, keeping pm-execute strictly dispatch-free and isolating docs/lifecycle/ writes into a final sequential Wave L."
    rationale = "Matches AD-15 to AD-17: preserves Windows and non-git portability without worktree merge hazards, prevents concurrent L-* ID allocation races, keeps the exact 9-skill and 7-agent surface, and leaves 1-task, inline, and Tier 2 hosts on zero-overhead Path (b)."
    motivated_by = [ref.requirement("wave_parallel_execute"), ref.constraint("exact_pack_surface")]
    governs = [ref.component("skills_pack"), ref.component("stage_agents")]
    rejected_alternatives = {
        per_task_git_worktrees = "Adds git worktree cleanup hazards, baseline_dirty/multi-root sync complexity, and Windows path/lock friction."
        nested_execute_dispatch = "Requires granting subagent-dispatch tools to pm-execute, breaking single-level orchestration and host portability."
        concurrent_lifecycle_writes = "Races monotonic L-* ID allocation, stage index updates, and master-document links across sibling workers."
    }
}

ael.Decision("isolated_evolve_skill") {
    title = "Isolate persistent-evolve as a sibling skill with single pm-evolve mirror and hard human gate"
    statement = "Capability evolution lives in the isolated sibling skill persistent-evolve invoked via a thin <= 5-line pre-Phase-0 dispatch hook in persistent-mode/SKILL.md (keeping persistent-mode under 75 KiB), backed by a single pm-evolve agent mirror supporting Path (a)/(b) lens dispatch, a hard human approval gate before batch-approved recursive inner persistent-mode execution, and strictly read-only audit access over product files, docs/lifecycle/, and _bmad-output/planning-artifacts/."
    rationale = "Keeps the core persistent-mode orchestrator compact for routine runs, avoids multiplying agent mirror files across five lenses plus challenger, prevents autonomous scope creep or unsupervised repo edits, and preserves docs/lifecycle/ and BMAD planning-artifact write boundaries."
    motivated_by = [ref.requirement("capability_evolution"), ref.constraint("exact_pack_surface")]
    governs = [ref.component("skills_pack"), ref.component("stage_agents")]
    rejected_alternatives = {
        inline_in_persistent_mode = "Bloats persistent-mode/SKILL.md past its 75 KiB context budget for every normal non-evolve run."
        six_separate_lens_agents = "Proliferates agent mirror files and maintenance surface when one pm-evolve mirror handles Path (a)/(b) lens dispatch."
        unsupervised_recursive_loop = "Executes unapproved product changes autonomously without human selection, violating scope safety and BMAD write boundaries."
    }
}

ael.Decision("stage_owned_craft_and_companion_hooks") {
    title = "Stage-owned bundled craft references with tiered companion hooks and byte-identical installer"
    statement = "Engineering craft baselines live as 13 compact (<= 85-line) files under skills/<stage>/references/*.md owned by the 8 stage and audit skills, paired with 3-step companion skill hooks targeting optional sibling repo jgsystemsconsulting/jgs-se-skills (8 canonical se-* slots), leaving install.py, skills/persistent-mode/SKILL.md (< 75 KiB), and the exact 10-skill / 8-agent surface unchanged."
    rationale = "Reuses install.py native copytree and references_appendix() transforms with zero installer changes, keeps standalone stage skills self-contained across flat and nested host layouts, prevents host skill-catalog eviction, and closes the Stage 1-3 -> Wave L -> Stage 6 quality loop without hard external dependencies."
    motivated_by = [ref.requirement("stage_craft_references"), ref.constraint("exact_pack_surface")]
    governs = [ref.component("skills_pack"), ref.component("stage_agents"), ref.component("release_gate")]
    rejected_alternatives = {
        centralized_orchestrator_references = "Breaks standalone stage skills across flat/nested host layouts and inflates persistent-mode Gemini/Cursor transforms."
        new_top_level_doc_skills = "Expands the published 10-skill / 8-agent surface, crowds host skill budgets, and multiplies 7-host manifest maintenance."
        hard_external_skill_dependency = "Breaks public portability when users install jgs-persistent-mode without jgs-se-skills."
    }
}

ael.Decision("isolated_setup_skill") {
    title = "Isolate persistent-setup as an 11th sibling skill with no references or pm-setup agent"
    statement = "Guided prompt setup lives in the isolated sibling skill persistent-setup (zero references/ files, no pm-setup agent mirror) invoked directly or via a thin pre-Phase-0 setup/empty-args hook and bare-task option (3) in persistent-mode/SKILL.md, keeping persistent-mode strictly under 76,800 bytes and keeping the 8-agent and 13-reference surfaces unchanged."
    rationale = "Preserves persistent-mode context budget on normal runs, requires no subagent mirror because setup runs interactively in the parent host session, and enforces read-only pre-launch validation before Phase 0 creates any .persistent-mode/ state."
    motivated_by = [ref.requirement("guided_prompt_setup"), ref.constraint("exact_pack_surface")]
    governs = [ref.component("skills_pack"), ref.component("installer"), ref.component("release_gate")]
    rejected_alternatives = {
        inline_wizard_in_persistent_mode = "Inflates persistent-mode/SKILL.md toward or past the 76,800-byte context budget for every routine non-setup invocation."
        add_ninth_pm_setup_agent = "Expands the fixed 8-agent mirror surface unnecessarily because guided setup is an interactive parent-session wizard that never dispatches stage workers."
    }
}

ael.Assumption("git_cli_available") {
    title = "Git CLI and repository root context"
    statement = "scripts/check_release.py and scripts/sync_version.py run from the repository root, and check_release.py requires git on PATH to inspect tracked files, modes, commit messages, and tags."
    if_broken = "Running outside repo root fails file checks; missing git causes subprocess.run to fail."
}

# --- Architecture: Components ---

ael.Component("installer") {
    title = "Multi-agent installer"
    statement = "Standalone stdlib CLI that installs and uninstalls the 11 skills (native or TOML/MDC transform) and optional 8 subagents across supported agent hosts."
    uses = [
        ael.Use(ref.component("skills_pack")) {purpose = "Copies or transforms skill directories from skills/"},
        ael.Use(ref.component("stage_agents")) {purpose = "Copies optional pm-*.md subagents from agents/"},
    ]
    forbids = [
        ael.Forbid(ref.component("release_gate")) {per = [ref.decision("keep_release_tools_separate")]},
        ael.Forbid(ref.component("version_sync")) {per = [ref.decision("keep_release_tools_separate")]},
    ]
}

ael.Component("release_gate") {
    title = "Release gate"
    statement = "Read-only repository integrity script verifying skill/agent sets, git hygiene, headers, local paths, secrets, frontmatter, and version parity."
    uses = [
        ael.Use(ref.component("skills_pack")) {purpose = "Validates SKILL.md frontmatter, headings, and SKILLS.md index"},
        ael.Use(ref.component("stage_agents")) {purpose = "Validates agent frontmatter keys and bans forbidden tokens"},
    ]
    forbids = [
        ael.Forbid(ref.component("installer")) {reason = "Release gate inspects files without executing the installer."},
        ael.Forbid(ref.component("version_sync")) {per = [ref.decision("version_sync_and_gate")]},
    ]
}

ael.Component("version_sync") {
    title = "Version sync helper"
    statement = "Stamps the semver from RELEASE-INFO.txt across plugin manifests, CITATION.cff, README.md, and docs/index.html."
    forbids = [
        ael.Forbid(ref.component("installer")) {reason = "Version stamping only touches release metadata and docs."},
        ael.Forbid(ref.component("release_gate")) {per = [ref.decision("version_sync_and_gate")]},
    ]
}

ael.Component("skills_pack") {
    title = "Persistent-mode skills pack"
    statement = "The 11 markdown skills under skills/*/SKILL.md plus 13 stage-owned bundled craft references under skills/*/references/*.md defining the 7-stage elicit-to-retro loop, V-model traceability, cross-stage safety rules, default-on hybrid lifecycle master documents, wave-based parallel Stage 4 execution, BMAD repository interoperability, opt-in capability evolution via persistent-evolve, tiered companion craft hooks, and interactive read-only guided setup via persistent-setup."
    satisfies = [ref.requirement("v_model_traceability"), ref.requirement("cross_stage_rules"), ref.requirement("lifecycle_master_docs"), ref.requirement("wave_parallel_execute"), ref.requirement("bmad_interoperability"), ref.requirement("capability_evolution"), ref.requirement("stage_craft_references"), ref.requirement("guided_prompt_setup")]
}

ael.Component("stage_agents") {
    title = "Stage subagent mirrors"
    statement = "The 8 optional subagent definitions under agents/pm-*.md (7 stage subagents plus pm-evolve) mirroring the persistent-mode stages, companion craft hooks, and opt-in capability evolution for Claude Code and ZCode."
    satisfies = [ref.requirement("v_model_traceability"), ref.requirement("cross_stage_rules"), ref.requirement("lifecycle_master_docs"), ref.requirement("wave_parallel_execute"), ref.requirement("bmad_interoperability"), ref.requirement("capability_evolution"), ref.requirement("stage_craft_references")]
}

# --- Behavior: Operations ---

ael.Operation(ref.component("installer"), "install_native") {
    title = "Install native skills"
    statement = "Copies KIT_SKILLS directories into a native agent skill directory and optionally writes RELEASE-INFO.txt when all skills succeed."
    errors = {
        link_refused = "Returns refused=True without writing when target or destination is a symlink, junction, or has a link ancestor."
        foreign_skipped = "Skips an existing skill directory without PACK_MARKER even under --force."
    }
    satisfies = [ref.requirement("multi_agent_install")]
    preserves = [ref.invariant("safe_filesystem_ops")]
}

ael.Operation(ref.component("installer"), "install_transform") {
    title = "Install transformed skills"
    statement = "Parses SKILL.md, appends references/, renders Gemini TOML or Cursor MDC output, and writes only to safe non-link destinations."
    errors = {
        link_refused = "Returns refused=True without writing when base or destination is a symlink, junction, or has a link ancestor."
        foreign_skipped = "Skips an existing transform file lacking pack markers even under --force."
        unknown_kind = "Raises ValueError for transform kinds other than gemini or cursor."
    }
    satisfies = [ref.requirement("multi_agent_install")]
    preserves = [ref.invariant("safe_filesystem_ops")]
}

ael.Operation(ref.component("installer"), "install_agents") {
    title = "Install stage subagents"
    statement = "Copies optional pm-*.md files to Claude Code or ZCode agent directories, preserving user-added frontmatter pins on --force overwrite."
    errors = {
        no_source_agents = "Returns refused=True if agents/ has no matching KIT_AGENTS files."
        link_refused = "Returns refused=True without writing when target or destination is a symlink, junction, or has a link ancestor."
        foreign_skipped = "Skips an existing agent file without PACK_MARKER even under --force."
    }
    satisfies = [ref.requirement("multi_agent_install")]
    preserves = [ref.invariant("safe_filesystem_ops")]
}

ael.Operation(ref.component("installer"), "uninstall_pack") {
    title = "Uninstall pack files"
    statement = "Removes only pack-owned skills, transforms, agents, and RELEASE-INFO.txt while skipping links and foreign files."
    errors = {
        link_refused = "Returns exit code 1 for refused link targets while continuing past unowned files."
    }
    satisfies = [ref.requirement("multi_agent_install")]
    preserves = [ref.invariant("safe_filesystem_ops")]
}

ael.Operation(ref.component("version_sync"), "sync_version") {
    title = "Stamp release version"
    statement = "Optionally rewrites Version: in RELEASE-INFO.txt and stamps that semver into TARGETS."
    errors = {
        invalid_semver = "Exits non-zero if the CLI version argument is not X.Y.Z."
        missing_version = "Exits non-zero if RELEASE-INFO.txt lacks a Version: line."
        pattern_mismatch = "Exits non-zero without modifying any file (including RELEASE-INFO.txt) if any regex replacement count differs from its expected hits."
    }
    satisfies = [ref.requirement("release_parity")]
    preserves = [ref.invariant("version_parity")]
}

ael.Operation(ref.component("release_gate"), "verify_release") {
    title = "Run release gate checks"
    statement = "Checks file inventory, git modes and ignores, secrets, local paths, headers, skill/agent frontmatter, SKILLS.md parity, and version consistency."
    errors = {
        gate_failed = "Prints every failure in fails and exits with status 1."
    }
    satisfies = [ref.requirement("release_parity")]
    preserves = [ref.invariant("version_parity")]
}

# --- Bindings ---

impl.Bind(ref.component("installer")) {
    owns = [impl.glob("install.py")]
}

impl.Bind(ref.component("release_gate")) {
    owns = [impl.glob("scripts/check_release.py")]
}

impl.Bind(ref.component("version_sync")) {
    owns = [impl.glob("scripts/sync_version.py")]
}

impl.Bind(ref.component("installer").operation("install_native")) {
    code = [impl.symbol("install_native")]
    verified_by = [impl.symbol("InstallerTests::test_install_native_refuses_link_target_and_skips_foreign_skill", file = "tests/test_install.py")]
    unverified = [impl.Gap {reason = "Mocks _is_link rather than creating real OS symlinks/junctions or link ancestors."}]
}

impl.Bind(ref.component("installer").operation("install_transform")) {
    code = [impl.symbol("install_transform"), impl.symbol("render_transform")]
    verified_by = [impl.symbol("InstallerTests::test_install_transform_renders_and_skips_foreign_file", file = "tests/test_install.py")]
}

impl.Bind(ref.component("installer").operation("install_agents")) {
    code = [impl.symbol("install_agents"), impl.symbol("_preserve_agent_pins")]
    verified_by = [impl.symbol("InstallerTests::test_install_agents_preserves_custom_frontmatter_pins", file = "tests/test_install.py")]
}

impl.Bind(ref.component("installer").operation("uninstall_pack")) {
    code = [impl.symbol("uninstall_for_agent"), impl.symbol("uninstall_agents")]
    verified_by = [impl.symbol("InstallerTests::test_uninstall_removes_only_pack_owned_files", file = "tests/test_install.py")]
}

impl.Bind(ref.component("version_sync").operation("sync_version")) {
    code = [impl.symbol("main", file = "scripts/sync_version.py")]
    verified_by = [
        impl.symbol("SyncVersionTests::test_sync_updates_all_targets", file = "tests/test_sync_version.py"),
        impl.symbol("SyncVersionTests::test_sync_aborts_without_partial_writes_on_pattern_mismatch", file = "tests/test_sync_version.py"),
        impl.symbol("SyncVersionTests::test_sync_rejects_invalid_semver", file = "tests/test_sync_version.py"),
    ]
}

impl.Bind(ref.component("release_gate").operation("verify_release")) {
    code = [impl.symbol("EXPECTED_SKILLS"), impl.symbol("EXPECTED_AGENTS"), impl.symbol("fails")]
}

impl.Bind(ref.invariant("safe_filesystem_ops")) {
    verified_by = [
        impl.symbol("InstallerTests::test_install_native_refuses_link_target_and_skips_foreign_skill", file = "tests/test_install.py"),
        impl.symbol("InstallerTests::test_install_transform_renders_and_skips_foreign_file", file = "tests/test_install.py"),
        impl.symbol("InstallerTests::test_install_agents_preserves_custom_frontmatter_pins", file = "tests/test_install.py"),
        impl.symbol("InstallerTests::test_uninstall_removes_only_pack_owned_files", file = "tests/test_install.py"),
    ]
    unverified = [impl.Gap {reason = "Mocks _is_link rather than creating real OS symlinks/junctions or link ancestors."}]
}

impl.Bind(ref.invariant("version_parity")) {
    verified_by = [
        impl.symbol("SyncVersionTests::test_sync_updates_all_targets", file = "tests/test_sync_version.py"),
        impl.symbol("SyncVersionTests::test_sync_aborts_without_partial_writes_on_pattern_mismatch", file = "tests/test_sync_version.py"),
        impl.symbol("SyncVersionTests::test_sync_rejects_invalid_semver", file = "tests/test_sync_version.py"),
    ]
}
