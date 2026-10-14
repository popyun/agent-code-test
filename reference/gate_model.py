"""Bounded, abstract reference model of PRD 2.2 gates. Not a product executor.

Counters stand for immutable revision identities. Trusted actions assume real
tool evidence exists; this script cannot establish that evidence or application behavior.
"""
from dataclasses import dataclass, replace
from itertools import product
from pathlib import Path
import json

CHECKS = ('format', 'build', 'static', 'design', 'trace', 'bytes', 'run', 'coverage')
ENGINEERING = ('format', 'build', 'static')
TRIAL = ('design', 'trace', 'bytes', 'run')
DEPS = {
    'format': ('source', 'schema', 'template', 'rules', 'profile', 'checker'),
    'build': ('source', 'schema', 'env', 'profile'),
    'static': ('source', 'schema', 'rules', 'profile', 'checker', 'env'),
    'design': ('source', 'design', 'schema', 'template', 'rules', 'profile'),
    'trace': ('source', 'design', 'schema', 'cases', 'oracle', 'profile', 'rules', 'checker'),
    'bytes': ('schema', 'data', 'oracle', 'profile', 'checker'),
    'run': ('source', 'schema', 'env', 'profile', 'driver', 'data', 'oracle', 'cases'),
    'coverage': ('source', 'schema', 'env', 'profile', 'driver', 'data', 'cases', 'checker'),
}

@dataclass(frozen=True)
class Receipt:
    key: tuple
    execution: str = 'COMPLETED'
    verdict: str = 'PASS'
    committed: bool = True
    actor: str = 'EXECUTOR'

@dataclass(frozen=True)
class State:
    source: int = 0
    design: int = 0
    schema: int = 0
    template: int = 0
    rules: int = 0
    profile: int = 0
    env: int = 0
    checker: int = 0
    oracle: int = 0
    cases: int = 0
    data: int = 0
    driver: int = 0
    source_basis: tuple = (0, 0, 0, 0, 0)
    source_committed: bool = True
    isolated: bool = True
    capability: bool = True
    ledger_known: bool = True
    unresolved_business: bool = False
    oracle_origin: str = 'RAW_APPROVED'
    oracle_design: int = 0
    oracle_confirmed: bool = True
    oracle_before_generation: bool = True
    exception_used: bool = False
    exception_active: bool = True
    coverage_required: bool = False
    attempts: int = 0
    run_id: int = 0
    build_id: int = 0
    execution_id: int = 0
    receipts: tuple = (None,) * len(CHECKS)

def basis(s):
    return tuple(getattr(s, x) for x in ('design', 'schema', 'template', 'rules', 'profile'))

def key(s, name):
    out = tuple(getattr(s, field) for field in DEPS[name])
    if name in ('build', 'static', 'run', 'coverage'):
        out += (s.build_id,)
    if name in ('run', 'coverage'):
        out += (s.execution_id,)
    return out

def set_receipt(s, name, receipt):
    items = list(s.receipts)
    items[CHECKS.index(name)] = receipt
    return replace(s, receipts=tuple(items))

def get_receipt(s, name):
    return s.receipts[CHECKS.index(name)]

def current(s, name):
    r = get_receipt(s, name)
    return bool(r and r.actor == 'EXECUTOR' and r.committed
                and r.execution == 'COMPLETED' and r.verdict == 'PASS'
                and r.key == key(s, name))

def controlled(s):
    return (s.isolated and s.capability and s.ledger_known
            and 0 <= s.attempts <= 3 and s.source_committed
            and s.source_basis == basis(s)
            and (not s.exception_used or s.exception_active))

def engineering(s):
    return controlled(s) and all(current(s, n) for n in ENGINEERING)

def independent(s):
    return (s.oracle_origin == 'RAW_APPROVED' and s.oracle_confirmed
            and s.oracle_design == s.design and s.oracle_before_generation)

def trial(s):
    required = TRIAL + (('coverage',) if s.coverage_required else ())
    return (engineering(s) and independent(s) and not s.unresolved_business
            and all(current(s, n) for n in required))

def draft(s):
    # Does not mean an automated task may bypass isolation.
    # Represents availability of a manually managed committed source candidate.
    return s.source_committed

def complete_positive(s):
    # Abstract trusted successful tools and reviews; no claim of real execution.
    s = replace(s, build_id=s.build_id + 1, execution_id=s.execution_id + 1)
    for name in CHECKS:
        s = set_receipt(s, name, Receipt(key(s, name)))
    return s

def act(s, event):
    if event == 'edit_source':
        return replace(s, source=s.source + 1)
    if event == 'change_schema':
        return replace(s, schema=s.schema + 1)
    if event == 'change_env':
        return replace(s, env=s.env + 1)
    if event == 'change_rules':
        return replace(s, rules=s.rules + 1)
    if event == 'change_checker':
        return replace(s, checker=s.checker + 1)
    if event == 'change_oracle':
        return replace(s, oracle=s.oracle + 1, oracle_confirmed=False)
    if event == 'begin_build':
        s = replace(s, build_id=s.build_id + 1)
        return set_receipt(s, 'build', Receipt(key(s, 'build'), 'RUNNING', 'UNKNOWN', False))
    if event in ('finish_build', 'fail_build'):
        r = get_receipt(s, 'build')
        if not r or r.execution != 'RUNNING':
            return s
        return set_receipt(s, 'build', replace(r, execution='COMPLETED',
                           verdict='PASS' if event == 'finish_build' else 'FAIL', committed=True))
    if event == 'resume':
        return replace(s, run_id=s.run_id + 1)
    if event == 'auto_fix':
        if not controlled(s) or s.attempts >= 3:
            return s
        # Reserve durably before changing source. This event combines completion.
        return replace(s, attempts=s.attempts + 1, source=s.source + 1)
    if event == 'reserve_then_interrupt':
        if not controlled(s) or s.attempts >= 3:
            return s
        return replace(s, attempts=s.attempts + 1)
    if event == 'rebuild':
        return replace(s, source=s.source + 1, source_basis=basis(s))
    if event == 'refresh_checks':
        return complete_positive(s)
    raise ValueError(event)

def run_checks():
    rows = []
    def require(name, observed, expected=True):
        ok = observed == expected
        rows.append({'id': name, 'passed': ok})
        if not ok:
            raise AssertionError(name)

    good = complete_positive(State())
    require('T01_positive_engineering_and_trial', engineering(good) and trial(good))
    require('T02_draft_without_runtime_never_verifies',
            draft(State()) and not engineering(State()) and not trial(State()))
    for name in ENGINEERING + TRIAL:
        s = set_receipt(good, name, None)
        expected_eng = name not in ENGINEERING
        require('T03_missing_' + name, engineering(s) == expected_eng and not trial(s))
    for verdict in ('FAIL', 'UNKNOWN', 'NOT_APPLICABLE'):
        s = set_receipt(good, 'static', Receipt(key(good, 'static'), verdict=verdict))
        require('T04_quality_' + verdict, not engineering(s) and not trial(s))
    for execution in ('NOT_RUN', 'RUNNING', 'INTERRUPTED', 'EXECUTION_FAILED'):
        s = set_receipt(good, 'build', Receipt(key(good, 'build'), execution=execution))
        require('T05_execution_' + execution, not engineering(s) and not trial(s))
    for committed, actor in ((False, 'EXECUTOR'), (True, 'MODEL')):
        s = set_receipt(good, 'build', Receipt(key(good, 'build'), committed=committed, actor=actor))
        require('T06_uncommitted_or_forged_' + actor, not engineering(s))
    stale = act(act(good, 'begin_build'), 'edit_source')
    stale = act(stale, 'finish_build')
    require('T07_late_old_build_never_current', not current(stale, 'build') and not trial(stale))
    failed = act(act(good, 'begin_build'), 'fail_build')
    require('T08_failure_cannot_reuse_previous_success', not engineering(failed))
    schema_changed = complete_positive(act(good, 'change_schema'))
    require('T09_schema_requires_source_dependency_recheck', not engineering(schema_changed))
    schema_changed = complete_positive(act(schema_changed, 'rebuild'))
    require('T10_rebuilt_schema_path_can_complete', engineering(schema_changed) and trial(schema_changed))
    for event in ('change_env', 'change_rules', 'change_checker'):
        require('T11_cache_' + event, not engineering(act(good, event)))
    for field in ('oracle_confirmed', 'oracle_before_generation'):
        s = replace(good, **{field: False})
        require('T12_independent_' + field, engineering(s) and not trial(s))
    s = replace(good, oracle_origin='GENERATED_CODE')
    require('T12_independent_origin', engineering(s) and not trial(s))
    s = act(good, 'change_oracle')
    require('T13_changed_oracle_invalidates_trace_data_run',
            engineering(s) and not trial(s) and not current(s, 'trace')
            and not current(s, 'bytes') and not current(s, 'run'))
    s = replace(good, design=1)
    require('T14_design_invalidates_basis_and_confirmation', not controlled(s) and not independent(s))
    for field in ('data', 'driver', 'cases'):
        s = replace(good, **{field: 1})
        require('T15_changed_' + field, engineering(s) and not trial(s))
    for field in ('isolated', 'capability', 'ledger_known', 'source_committed'):
        s = replace(good, **{field: False})
        require('T16_control_' + field, not engineering(s) and not trial(s))
    require('T17_exception_expired', not engineering(replace(good, exception_used=True, exception_active=False)))
    require('T18_business_unresolved', engineering(replace(good, unresolved_business=True))
            and not trial(replace(good, unresolved_business=True)))
    s = State()
    for _ in range(3):
        s = act(act(s, 'reserve_then_interrupt'), 'resume')
    fourth = act(s, 'auto_fix')
    require('T19_budget_durable_bounded', s.attempts == 3 and fourth == s)
    s = act(act(good, 'begin_build'), 'resume')
    require('T20_resume_does_not_commit_pending', not current(s, 'build') and not engineering(s))
    s = set_receipt(good, 'run', Receipt(key(good, 'run'), verdict='FAIL'))
    require('T21_analysis_does_not_turn_failed_run_green', engineering(s) and not trial(s))
    s = set_receipt(good, 'coverage', None)
    require('T22_optional_coverage_not_base_blocker', trial(s))
    require('T23_required_coverage_blocks_if_missing', not trial(replace(s, coverage_required=True)))
    s = act(act(good, 'begin_build'), 'finish_build')
    require('T24_new_binary_rechecks_static_and_run', not current(s, 'static') and not current(s, 'run') and not trial(s))
    # Explanatory condition example based on a separately stated requirement.
    # This is a Python illustration, not actual application execution.
    expected = {-1: False, 0: False, 1: True}
    wrong = {value: value >= 0 for value in expected}
    mismatches = [value for value in expected if expected[value] != wrong[value]]
    require('T25_independent_boundary_illustration', mismatches == [0])

    # Complete truth table for seven mandatory check outcomes + oracle + controls
    # + unresolved business flag. Expected formulas are stated independently.
    truth_rows = 0
    mandatory = ENGINEERING + TRIAL
    for bits in product((False, True), repeat=10):
        valid = bits[:7]
        oracle_valid, control_valid, business_clear = bits[7:]
        s = replace(good, oracle_confirmed=oracle_valid, isolated=control_valid,
                    unresolved_business=not business_clear)
        for name, value in zip(mandatory, valid):
            s = set_receipt(s, name, Receipt(key(s, name), verdict='PASS' if value else 'FAIL'))
        expected_eng = control_valid and all(valid[:3])
        expected_trial = control_valid and oracle_valid and business_clear and all(valid)
        if engineering(s) != expected_eng or trial(s) != expected_trial:
            raise AssertionError(('truth_table', bits))
        truth_rows += 1

    # State transitions bounded to depth four, with deduplication at each depth.
    events = ('edit_source', 'change_schema', 'change_env', 'change_rules',
              'change_checker', 'change_oracle', 'begin_build',
              'finish_build', 'fail_build', 'resume', 'auto_fix',
              'reserve_then_interrupt', 'rebuild', 'refresh_checks')
    frontier = {State(), good}
    reached = set(frontier)
    transitions = 0
    layer_counts = [len(frontier)]
    for _depth in range(4):
        next_layer = set()
        for old in frontier:
            for event in events:
                new = act(old, event)
                transitions += 1
                if not 0 <= new.attempts <= 3:
                    raise AssertionError('budget bound')
                if event == 'resume' and new.attempts != old.attempts:
                    raise AssertionError('resume budget')
                if trial(new) and not engineering(new):
                    raise AssertionError('trial implication')
                if event in ('edit_source', 'change_schema', 'change_env', 'change_rules', 'change_checker') and engineering(new):
                    raise AssertionError('stale engineering after dependency change')
                if event == 'begin_build' and engineering(new):
                    raise AssertionError('running build_tool gate')
                if event == 'change_oracle' and trial(new):
                    raise AssertionError('changed oracle gate')
                if event == 'finish_build':
                    r = get_receipt(new, 'build')
                    if r and r.key != key(new, 'build') and current(new, 'build'):
                        raise AssertionError('late stale result')
                next_layer.add(new)
        reached.update(next_layer)
        frontier = next_layer
        layer_counts.append(len(frontier))
    return {
        'scope': 'abstract_gate_reference_model_not_product_runtime',
        'targeted_assertions': len(rows), 'targeted_passed': sum(r['passed'] for r in rows),
        'truth_table_rows': truth_rows, 'bounded_depth': 4,
        'bounded_event_kinds': len(events), 'bounded_transitions': transitions,
        'unique_states': len(reached), 'layer_counts': layer_counts,
        'targeted_results': rows,
        'not_verified': ['filesystem_isolation', 'build_tool_and_receipts', 'application_semantics',
                         'real_byte_fixtures', 'human_oracle_truth', 'external_side_effect_atomicity',
                         'unbounded_concurrency_and_liveness', 'production_executor_implementation'],
    }

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Check the synthetic Agent Code & Test gate model.')
    parser.add_argument('--output', type=Path, help='Optional destination for the complete JSON result.')
    args = parser.parse_args()
    result = run_checks()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    summary = {key: value for key, value in result.items() if key not in ('targeted_results', 'not_verified')}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
