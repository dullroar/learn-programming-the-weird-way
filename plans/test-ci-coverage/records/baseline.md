# Baseline: English book static checks

Tested commit `af4ef8f893a94dc796606b9ecf499e257dd58d1c`; cwd repository root on Linux WSL2 x86-64 kernel 6.6.87.2, Python 3.12.3, Pandoc 3.1.3. Existing Spanish checkout venv provides PyMuPDF 1.27.2.3, Pillow 13.0.0 and WeasyPrint 70.0, matching `lessons/book/requirements-pdf-lint.txt` and workflow pin; no install performed. PATH included that venv. PYTHONDONTWRITEBYTECODE=1. The isolated static checkout did not have a renderer configured. Its timings apply to the static path. A separate scratch renderer run uses the pinned environment recorded below.

## Three warm sequential timings

Seconds per command, warm runs 2, 3 and 4 in order; wall time includes Python/process startup. The initial round overlapped a briefly started trace and is excluded. Input tracked files remained unchanged; generated output and filesystem cache were warm. These local timings exclude dependency setup and are not comparable to hosted full rendering.

| Command (Python interpreter above) | Seconds | Result |
| --- | --- | --- |
| `python scripts/plan_preflight.py --all` | 0.029 / 0.030 / 0.027 | PASS |
| `python -m unittest discover -s tests -v` | 0.373 / 0.377 / 0.358 | PASS |
| `python lessons/book/build.py --check` | 12.711 / 12.748 / 12.707 | PASS |
| `python lessons/study-guides/build.py --check` | 4.612 / 4.552 / 4.489 | PASS |
| `python lessons/curriculum/build.py --check` | 0.332 / 0.346 / 0.338 | PASS |
| `python lessons/book/test_cs.py -v` | 0.908 / 0.940 / 0.917 | PASS |
| `python lessons/book/test_study_guides.py -v` | 1.076 / 1.102 / 1.079 | PASS |
| `python lessons/book/test_curriculum.py -v` | 0.222 / 0.225 / 0.228 | PASS |
| `python lessons/book/test_editorial.py -v` | 1.038 / 1.137 / 1.037 | PASS |
| `python lessons/book/test_repo_links.py -v` | 0.065 / 0.065 / 0.062 | PASS |
| `python lessons/book/test_repo_identity.py -v` | 0.438 / 0.431 / 0.417 | PASS |
| `python lessons/book/test_outline.py -v` | 0.059 / 0.060 / 0.056 | PASS |
| `python lessons/book/test_chapter_references.py -v` | 0.067 / 0.065 / 0.066 | PASS |
| `python lessons/book/test_diagrams.py -v` | 0.053 / 0.058 / 0.061 | PASS; 7 renderer skips |
| `python lessons/book/test_document_links.py -v` | 2.113 / 2.089 / 2.113 | PASS |
| `python lessons/book/test_pdf_lint.py -v` | 1.307 / 1.391 / 1.366 | FAIL: renderer missing |

PDF fixture failure: `Fixtures.test_weasyprint_pandoc_wrap_and_pinned_mermaid_glyphs` requires the installed Mermaid CLI, not found. Diagram `RealRender` skips are listed below. Other PDF tests passed. The outline HTML assertion ran after `book/build.py --check`; it skips when HTML is absent. Tests check PDF and EPUB output in fixture-sized local temporary files; no language examples or untrusted XAML were executed.

## Input/read trace

A separate run used CPython audit hooks for Python `open` events and `subprocess.Popen` on these same commands. Counts are attempted open events of paths rooted in the checkout, not bytes read; subprocess and native-library reads are not traced, and relative file-descriptor opens can be attributed incorrectly. Treat these as local representative counts, not full release candidate totals. Generated check outputs are ignored working files. Each --check starts two Pandoc subprocesses.

| Path or input | Book --check | Study-guides --check | Curriculum --check |
| --- | ---: | ---: | ---: |
| `lessons/book/chapters.txt` | 1 | 1 | 1 |
| `lessons/study-guides/chapters.txt` | 1 | 2 | 0 |
| `lessons/book/metadata.yaml` | 2 | 1 | 1 |
| `lessons/study-guides/metadata.yaml` | 0 | 2 | 0 |
| `lessons/curriculum/metadata.yaml` | 0 | 0 | 2 |
| `README.md` | 1 | 0 | 0 |
| `lessons/exercises.md` | 4 | 107 | 30 |
| `lessons/languages/csharp-linq-xaml.md` | 20 | 1 | 0 |
| `lessons/languages/regex.md` | 14 | 1 | 0 |

Book --check constructs `cs.Model`, parses strict YAML-subset frontmatter, validates references then verifies generated drift; it reads `csharp-linq-xaml.md` 20 and `regex.md` 14 times, generally for repeated target/heading resolution. Study-guide --check reads `exercises.md` 107 times; curriculum --check 30. `test_curriculum.py` reads exercises 330 times across independent positive and mutation checks; these are intentionally distinct inputs. `test_cs.py` copies the lessons snapshot per test (18 reads of each checkout manifest reflect fixture copying, not repeated model parsing); `test_study_guides.py` copies its broader fixture repeatedly (30 reads of book manifest and 28 of root README). Do not share mutable models across mutation tests. `test_outline.py` reads the book manifest six times. `test_repo_identity.py` invokes `git ls-files` once and inspects tracked files; `test_document_links.py` invokes Pandoc 17 times in separate fixture publication runs. Fixture and release environments differ.

Promising narrow candidates for step 02: within one validation invocation reuse immutable source text and parsed heading sets for repeated link targets, and consider a pristine snapshot copied into isolated mutation workspaces. Revalidate changed input and preserve problem ordering and diagnostics. `test_outline` owns numbering, part order and produced HTML; `test_repo_links` owns canonical URL mapping and overrides; publication-link tests own Pandoc rewriting and generated formats. These overlaps in data are not equivalent assertions, so no assertion removal is supported by this evidence. The release render, output lint, all edition and platform checks retain separate owners.

## Exact local unittest IDs

IDs below are captured from verbose unittest output. Passing subtests are not individually printed by unittest; parameter domains and mutations are retained in the named source tests (`subTest` occurrences in `tests/test_plan_preflight.py` and `lessons/book/test_{curriculum,editorial,document_links,repo_identity,repo_links,pdf_lint}.py`). Skip details and fail are shown alongside their IDs.

### `lessons_book_test_chapter_references.py`

```text
test_chapter_references_fail_on_a_wrong_number (__main__.ChapterReferences.test_chapter_references_fail_on_a_wrong_number) ... ok
test_chapter_references_in_the_curriculum_use_ch_numbers (__main__.ChapterReferences.test_chapter_references_in_the_curriculum_use_ch_numbers) ... ok
test_chapter_references_match_the_printed_numbers (__main__.ChapterReferences.test_chapter_references_match_the_printed_numbers) ... ok
```

### `lessons_book_test_cs.py`

```text
test_every_new_entry_is_in_the_by_language_by_pattern_and_concept_indexes (__main__.TestRepositoryAsItIs.test_every_new_entry_is_in_the_by_language_by_pattern_and_concept_indexes) ... ok
test_generated_text_never_says_a_concept_is_unused (__main__.TestRepositoryAsItIs.test_generated_text_never_says_a_concept_is_unused) ... ok
test_no_problems_and_no_orphans (__main__.TestRepositoryAsItIs.test_no_problems_and_no_orphans) ... ok
test_output_is_deterministic (__main__.TestRepositoryAsItIs.test_output_is_deterministic) ... ok
test_teaches_line_matches_the_frontmatter_for_every_entry (__main__.TestRepositoryAsItIs.test_teaches_line_matches_the_frontmatter_for_every_entry) ... ok
test_the_two_cross_cutting_claims_are_true (__main__.TestRepositoryAsItIs.test_the_two_cross_cutting_claims_are_true) ... ok
test_a_bad_applies_to_value (__main__.TestTheLintersRefuse.test_a_bad_applies_to_value) ... ok
test_a_concept_cannot_be_a_tag_and_an_analogy_of_one_entry (__main__.TestTheLintersRefuse.test_a_concept_cannot_be_a_tag_and_an_analogy_of_one_entry) ... ok
test_a_cross_cutting_claim_needs_its_reason (__main__.TestTheLintersRefuse.test_a_cross_cutting_claim_needs_its_reason) ... ok
test_a_missing_teaches_match (__main__.TestTheLintersRefuse.test_a_missing_teaches_match) ... ok
test_an_exercise_link_that_does_not_exist (__main__.TestTheLintersRefuse.test_an_exercise_link_that_does_not_exist) ... ok
test_an_ungrounded_concept (__main__.TestTheLintersRefuse.test_an_ungrounded_concept) ... ok
test_an_unknown_concept_in_analogies (__main__.TestTheLintersRefuse.test_an_unknown_concept_in_analogies) ... ok
test_an_unknown_tag (__main__.TestTheLintersRefuse.test_an_unknown_tag) ... ok
test_every_entry_must_name_its_machine_and_its_state (__main__.TestTheLintersRefuse.test_every_entry_must_name_its_machine_and_its_state) ... ok
test_removing_the_last_demonstration_leaves_only_an_analogy_which_is_still_allowed_but_visible (__main__.TestTheLintersRefuse.test_removing_the_last_demonstration_leaves_only_an_analogy_which_is_still_allowed_but_visible) ... ok
test_stale_wording_cannot_come_back (__main__.TestTheLintersRefuse.test_stale_wording_cannot_come_back) ... ok
test_teaches_needs_a_that_clause (__main__.TestTheLintersRefuse.test_teaches_needs_a_that_clause) ... ok
```

### `lessons_book_test_curriculum.py`

```text
test_a_broken_link_is_reported (__main__.BrokenCurriculum.test_a_broken_link_is_reported) ... ok
test_a_contraction_and_a_dash_are_reported (__main__.BrokenCurriculum.test_a_contraction_and_a_dash_are_reported) ... ok
test_a_diagram_without_a_description_is_reported (__main__.BrokenCurriculum.test_a_diagram_without_a_description_is_reported) ... ok
test_a_host_outside_the_allowlist_is_reported (__main__.BrokenCurriculum.test_a_host_outside_the_allowlist_is_reported) ... ok
test_a_long_sentence_is_reported (__main__.BrokenCurriculum.test_a_long_sentence_is_reported) ... ok
test_a_missing_week_is_reported (__main__.BrokenCurriculum.test_a_missing_week_is_reported) ... ok
test_a_wrong_chapter_number_is_reported (__main__.BrokenCurriculum.test_a_wrong_chapter_number_is_reported) ... ok
test_an_arrow_to_the_box_is_reported (__main__.BrokenCurriculum.test_an_arrow_to_the_box_is_reported) ... ok
test_every_week_has_a_required_guide_in_bold (__main__.BrokenCurriculum.test_every_week_has_a_required_guide_in_bold) ... ok
test_the_loop_is_bounded (__main__.BrokenCurriculum.test_the_loop_is_bounded) ... ok
test_the_written_pdf_is_within_the_page_limit (__main__.Pages.test_the_written_pdf_is_within_the_page_limit) ... ok
test_has_no_problems (__main__.RealCurriculum.test_has_no_problems) ... ok
test_has_the_weird_phases_in_order (__main__.RealCurriculum.test_has_the_weird_phases_in_order) ... ok
test_points_at_the_study_guides_and_chapters_it_names (__main__.RealCurriculum.test_points_at_the_study_guides_and_chapters_it_names) ... ok
```

### `lessons_book_test_diagrams.py`

```text
test_fit_never_enlarges_and_respects_the_page (__main__.CacheKeys.test_fit_never_enlarges_and_respects_the_page) ... ok
test_the_key_follows_the_text_the_renderer_and_the_browser (__main__.CacheKeys.test_the_key_follows_the_text_the_renderer_and_the_browser) ... ok
test_a_good_section (__main__.Contract.test_a_good_section) ... ok
test_a_heading_inside_a_code_block_is_not_a_heading (__main__.Contract.test_a_heading_inside_a_code_block_is_not_a_heading) ... ok
test_a_non_mermaid_fence_is_refused (__main__.Contract.test_a_non_mermaid_fence_is_refused) ... ok
test_a_synonym_heading_is_refused (__main__.Contract.test_a_synonym_heading_is_refused) ... ok
test_alt_text_and_caption_are_required (__main__.Contract.test_alt_text_and_caption_are_required) ... ok
test_both_lead_ins_are_required (__main__.Contract.test_both_lead_ins_are_required) ... ok
test_html_in_a_diagram_is_refused (__main__.Contract.test_html_in_a_diagram_is_refused) ... ok
test_links_to_the_same_readme_are_refused_but_file_links_are_not (__main__.Contract.test_links_to_the_same_readme_are_refused_but_file_links_are_not) ... ok
test_missing_section (__main__.Contract.test_missing_section) ... ok
test_sub_headings_are_refused (__main__.Contract.test_sub_headings_are_refused) ... ok
test_the_real_entries_all_pass (__main__.Contract.test_the_real_entries_all_pass) ... ok
test_two_diagrams_are_refused (__main__.Contract.test_two_diagrams_are_refused) ... ok
test_a_fence_becomes_a_numbered_figure_with_alt_text_and_caption (__main__.Embedding.test_a_fence_becomes_a_numbered_figure_with_alt_text_and_caption) ... ok
test_a_syntax_error_is_reported_and_leaves_no_figure (__main__.RealRender.test_a_syntax_error_is_reported_and_leaves_no_figure) ... skipped 'Mermaid CLI or Chromium not installed: the render tests are skipped'
test_comparison_glyphs_survive_the_svg_and_flattening (__main__.RealRender.test_comparison_glyphs_survive_the_svg_and_flattening) ... skipped 'Mermaid CLI or Chromium not installed: the render tests are skipped'
test_every_node_shape_draws_the_same_twice_from_a_cold_cache (__main__.RealRender.test_every_node_shape_draws_the_same_twice_from_a_cold_cache) ... skipped 'Mermaid CLI or Chromium not installed: the render tests are skipped'
test_render_cache_and_invalidation_touch_only_the_changed_figure (__main__.RealRender.test_render_cache_and_invalidation_touch_only_the_changed_figure) ... skipped 'Mermaid CLI or Chromium not installed: the render tests are skipped'
test_the_config_seeds_the_hand_drawn_randomness (__main__.RealRender.test_the_config_seeds_the_hand_drawn_randomness) ... skipped 'Mermaid CLI or Chromium not installed: the render tests are skipped'
test_the_output_is_the_same_twice (__main__.RealRender.test_the_output_is_the_same_twice) ... skipped 'Mermaid CLI or Chromium not installed: the render tests are skipped'
test_the_svg_is_light_for_pdf_viewers (__main__.RealRender.test_the_svg_is_light_for_pdf_viewers) ... skipped 'Mermaid CLI or Chromium not installed: the render tests are skipped'
test_diagram_family (__main__.Scanner.test_diagram_family) ... ok
test_fences_and_headings (__main__.Scanner.test_fences_and_headings) ... ok
```

### `lessons_book_test_document_links.py`

```text
test_c2_shell_survives_pdf (__main__.PublicationLinks.test_c2_shell_survives_pdf) ... wrote /tmp/tmp6s5tg0kw/test.html
test_c2_shell_survives_real_book_chapter (__main__.PublicationLinks.test_c2_shell_survives_real_book_chapter) ... wrote /tmp/tmpic5i50qm/test.html
test_epub_front_matter_is_well_formed_and_appears_once (__main__.PublicationLinks.test_epub_front_matter_is_well_formed_and_appears_once) ... note: weasyprint not found (uv tool install weasyprint); skipping PDF
test_only_links_are_rewritten_in_guide_chapters (__main__.PublicationLinks.test_only_links_are_rewritten_in_guide_chapters) ... wrote /tmp/tmp8cowebj6/test.html
```

### `lessons_book_test_editorial.py`

```text
test_a_table_row_moves_together_across_pdf_pages (__main__.Editorial.test_a_table_row_moves_together_across_pdf_pages) ... ok
test_apl_explanations_match_the_four_array_assignments (__main__.Editorial.test_apl_explanations_match_the_four_array_assignments) ... ok
test_changed_source_invalidates_a_guide_review (__main__.Editorial.test_changed_source_invalidates_a_guide_review) ... ok
test_count_and_assurance_tally_follow_the_model (__main__.Editorial.test_count_and_assurance_tally_follow_the_model) ... ok
test_indirect_dependencies_can_add_guides (__main__.Editorial.test_indirect_dependencies_can_add_guides) ... ok
test_recursive_acronym_occurs_once_near_each_opening (__main__.Editorial.test_recursive_acronym_occurs_once_near_each_opening) ... ok
```

### `lessons_book_test_outline.py`

```text
test_concept_chapter_n_prints_as_n (__main__.Outline.test_concept_chapter_n_prints_as_n) ... ok
test_each_part_opens_with_its_map_or_chapter (__main__.Outline.test_each_part_opens_with_its_map_or_chapter) ... ok
test_html_contents_match (__main__.Outline.test_html_contents_match) ... ok
test_maps_and_introduction_have_no_number (__main__.Outline.test_maps_and_introduction_have_no_number) ... ok
test_numbers_have_no_gap_and_follow_the_decision (__main__.Outline.test_numbers_have_no_gap_and_follow_the_decision) ... ok
test_parts_are_in_order (__main__.Outline.test_parts_are_in_order) ... ok
```

### `lessons_book_test_pdf_lint.py`

```text
test_only_the_new_pdf_is_linted_and_release_propagates_status (__main__.BuildHookTests.test_only_the_new_pdf_is_linted_and_release_propagates_status) ... ok
test_blank_publication_page_and_encryption (__main__.Fixtures.test_blank_publication_page_and_encryption) ... ok
test_body_text_in_footer_region_and_displaced_title (__main__.Fixtures.test_body_text_in_footer_region_and_displaced_title) ... ok
test_clipped_vector_extents_are_not_reported_as_visible_overflow (__main__.Fixtures.test_clipped_vector_extents_are_not_reported_as_visible_overflow) ... ok
test_dimension_rotation_and_crop (__main__.Fixtures.test_dimension_rotation_and_crop) ... ok
test_incomplete_pdf_and_multi_input (__main__.Fixtures.test_incomplete_pdf_and_multi_input) ... ok
test_kerning_and_table_rules_are_not_overlaps (__main__.Fixtures.test_kerning_and_table_rules_are_not_overlaps) ... ok
test_page_scan_abort_is_incomplete (__main__.Fixtures.test_page_scan_abort_is_incomplete) ... ok
test_pdf_parser_recovery_does_not_count_as_a_scanned_page (__main__.Fixtures.test_pdf_parser_recovery_does_not_count_as_a_scanned_page) ... MuPDF error: syntax error: cannot find XObject resource 'Missing'
test_raster_placement_and_threshold (__main__.Fixtures.test_raster_placement_and_threshold) ... ok
test_real_front_matter_and_footer (__main__.Fixtures.test_real_front_matter_and_footer) ... ok
test_release_raster_flags_substantial_white_only_page (__main__.Fixtures.test_release_raster_flags_substantial_white_only_page) ... ok
test_rotation_transform_and_preview (__main__.Fixtures.test_rotation_transform_and_preview) ... ok
test_selectable_glyph_corruption (__main__.Fixtures.test_selectable_glyph_corruption) ... ok
test_stable_report_and_read_only_outputs (__main__.Fixtures.test_stable_report_and_read_only_outputs) ... ok
test_table_continuation_grid_requires_open_edge (__main__.Fixtures.test_table_continuation_grid_requires_open_edge) ... ok
test_text_margin_and_edge_mutations (__main__.Fixtures.test_text_margin_and_edge_mutations) ... ok
test_warning_overlap_and_preview (__main__.Fixtures.test_warning_overlap_and_preview) ... ok
test_weasyprint_pandoc_wrap_and_pinned_mermaid_glyphs (__main__.Fixtures.test_weasyprint_pandoc_wrap_and_pinned_mermaid_glyphs) ... FAIL
test_margin_shorthand_and_units (__main__.GeometryTests.test_margin_shorthand_and_units) ... ok
test_thresholds (__main__.GeometryTests.test_thresholds) ... ok
test_unknown_css_fails_closed (__main__.GeometryTests.test_unknown_css_fails_closed) ... ok
```

### `lessons_book_test_repo_identity.py`

```text
test_no_tracked_source_depends_on_the_old_name (__main__.Identity.test_no_tracked_source_depends_on_the_old_name) ... ok
test_published_epubs_do_not_link_to_the_old_name (__main__.Identity.test_published_epubs_do_not_link_to_the_old_name) ... ok
test_published_pdfs_do_not_link_to_the_old_name (__main__.Identity.test_published_pdfs_do_not_link_to_the_old_name) ... ok
test_the_allow_list_still_allows_only_what_it_says (__main__.Identity.test_the_allow_list_still_allows_only_what_it_says) ... ok
```

### `lessons_book_test_repo_links.py`

```text
test_a_file_in_the_repository_becomes_a_blob_url (__main__.LinkTarget.test_a_file_in_the_repository_becomes_a_blob_url) ... ok
test_a_folder_becomes_a_tree_url_and_ignores_the_anchor_rule (__main__.LinkTarget.test_a_folder_becomes_a_tree_url_and_ignores_the_anchor_rule) ... ok
test_an_override_reaches_every_published_link (__main__.LinkTarget.test_an_override_reaches_every_published_link) ... ok
test_anchors_and_encoded_spaces_survive (__main__.LinkTarget.test_anchors_and_encoded_spaces_survive) ... ok
test_links_that_are_not_repository_paths_are_left_alone (__main__.LinkTarget.test_links_that_are_not_repository_paths_are_left_alone) ... ok
test_the_old_repository_name_never_appears (__main__.LinkTarget.test_the_old_repository_name_never_appears) ... ok
test_a_bad_override_is_refused (__main__.Resolver.test_a_bad_override_is_refused) ... ok
test_a_fork_overrides_the_base_and_the_branch (__main__.Resolver.test_a_fork_overrides_the_base_and_the_branch) ... ok
test_an_empty_override_means_the_default (__main__.Resolver.test_an_empty_override_means_the_default) ... ok
test_canonical_default_needs_no_environment_and_no_git (__main__.Resolver.test_canonical_default_needs_no_environment_and_no_git) ... ok
test_paths_and_anchors_are_encoded (__main__.Resolver.test_paths_and_anchors_are_encoded) ... ok
test_the_label_has_no_scheme_and_placeholders_are_filled (__main__.Resolver.test_the_label_has_no_scheme_and_placeholders_are_filled) ... ok
```

### `lessons_book_test_study_guides.py`

```text
test_a_diagram_copied_from_a_generated_file_is_caught (__main__.Mutations.test_a_diagram_copied_from_a_generated_file_is_caught) ... ok
test_a_diagram_without_accessibility_text_is_caught (__main__.Mutations.test_a_diagram_without_accessibility_text_is_caught) ... ok
test_a_diagram_without_provenance_is_caught (__main__.Mutations.test_a_diagram_without_provenance_is_caught) ... ok
test_a_drifted_diagram_is_caught (__main__.Mutations.test_a_drifted_diagram_is_caught) ... ok
test_a_guide_missing_from_the_manifest_or_the_index_is_caught (__main__.Mutations.test_a_guide_missing_from_the_manifest_or_the_index_is_caught) ... ok
test_a_guide_that_is_not_planned_is_caught (__main__.Mutations.test_a_guide_that_is_not_planned_is_caught) ... ok
test_a_language_guide_needs_a_diagram (__main__.Mutations.test_a_language_guide_needs_a_diagram) ... ok
test_a_line_link_whose_text_and_anchor_disagree_is_caught (__main__.Mutations.test_a_line_link_whose_text_and_anchor_disagree_is_caught) ... ok
test_a_link_to_a_missing_file_or_heading_is_caught (__main__.Mutations.test_a_link_to_a_missing_file_or_heading_is_caught) ... ok
test_a_missing_expected_flow_is_caught (__main__.Mutations.test_a_missing_expected_flow_is_caught) ... ok
test_a_missing_guide_file_is_caught (__main__.Mutations.test_a_missing_guide_file_is_caught) ... ok
test_a_missing_or_reordered_section_is_caught (__main__.Mutations.test_a_missing_or_reordered_section_is_caught) ... ok
test_a_new_diagram_needs_an_allowed_kind (__main__.Mutations.test_a_new_diagram_needs_an_allowed_kind) ... ok
test_a_source_line_anchor_out_of_range_is_caught (__main__.Mutations.test_a_source_line_anchor_out_of_range_is_caught) ... ok
test_an_empty_required_section_is_caught (__main__.Mutations.test_an_empty_required_section_is_caught) ... ok
test_an_external_host_must_be_on_the_allowlist (__main__.Mutations.test_an_external_host_must_be_on_the_allowlist) ... ok
test_exactly_40_must_be_stated (__main__.Mutations.test_exactly_40_must_be_stated) ... ok
test_generated_markers_are_refused_in_a_guide (__main__.Mutations.test_generated_markers_are_refused_in_a_guide) ... ok
test_placeholder_text_is_caught (__main__.Mutations.test_placeholder_text_is_caught) ... ok
test_shared_challenge_paragraph_must_use_standard_wording (__main__.Mutations.test_shared_challenge_paragraph_must_use_standard_wording) ... ok
test_the_book_page_must_link_to_its_guide (__main__.Mutations.test_the_book_page_must_link_to_its_guide) ... ok
test_the_companion_edition_must_match_the_book (__main__.Mutations.test_the_companion_edition_must_match_the_book) ... ok
test_the_copy_starts_clean (__main__.Mutations.test_the_copy_starts_clean) ... ok
test_the_five_questions_and_the_four_self_check_questions_are_required (__main__.Mutations.test_the_five_questions_and_the_four_self_check_questions_are_required) ... ok
test_the_guides_must_stay_out_of_the_book_manifest (__main__.Mutations.test_the_guides_must_stay_out_of_the_book_manifest) ... ok
test_the_index_pages_need_a_study_guides_section (__main__.Mutations.test_the_index_pages_need_a_study_guides_section) ... ok
test_the_safety_model_is_required (__main__.Mutations.test_the_safety_model_is_required) ... ok
test_the_title_must_say_study_guide (__main__.Mutations.test_the_title_must_say_study_guide) ... ok
test_every_expected_program_flow_diagram_is_reused_verbatim (__main__.RealRepository.test_every_expected_program_flow_diagram_is_reused_verbatim) ... ok
test_every_guide_is_in_the_manifest_and_the_index (__main__.RealRepository.test_every_guide_is_in_the_manifest_and_the_index) ... ok
test_every_rule_passes_on_the_real_guides (__main__.RealRepository.test_every_rule_passes_on_the_real_guides) ... ok
test_the_book_does_not_contain_the_guides (__main__.RealRepository.test_the_book_does_not_contain_the_guides) ... ok
test_the_book_points_at_each_guide (__main__.RealRepository.test_the_book_points_at_each_guide) ... ok
test_the_companion_edition_matches_the_book (__main__.RealRepository.test_the_companion_edition_matches_the_book) ... ok
test_the_generated_chapters_were_not_edited_by_hand (__main__.RealRepository.test_the_generated_chapters_were_not_edited_by_hand) ... ok
test_thirteen_language_guides_and_eight_concept_guides (__main__.RealRepository.test_thirteen_language_guides_and_eight_concept_guides) ... ok
test_canonical_source_by_block_number_and_heading (__main__.Scanner.test_canonical_source_by_block_number_and_heading) ... ok
test_canonical_source_refuses_generated_files (__main__.Scanner.test_canonical_source_refuses_generated_files) ... ok
test_diagram_markers_are_found_across_blank_lines (__main__.Scanner.test_diagram_markers_are_found_across_blank_lines) ... ok
test_sections_ignore_headings_inside_fences (__main__.Scanner.test_sections_ignore_headings_inside_fences) ... ok
```

### `tests`

```text
test_ancestor_of_only_one_member_cannot_witness_a_conflict (test_plan_preflight.GraphTests.test_ancestor_of_only_one_member_cannot_witness_a_conflict) ... ok
test_block_inline_and_quoted_values_parse_the_same (test_plan_preflight.GraphTests.test_block_inline_and_quoted_values_parse_the_same) ... ok
test_dependency_cycle_gets_a_diagnostic (test_plan_preflight.GraphTests.test_dependency_cycle_gets_a_diagnostic) ... ok
test_done_or_unknown_dependencies_do_not_connect_live_steps (test_plan_preflight.GraphTests.test_done_or_unknown_dependencies_do_not_connect_live_steps) ... ok
test_segment_overlap (test_plan_preflight.GraphTests.test_segment_overlap) ... ok
test_transitively_ordered_pairs_are_ignored (test_plan_preflight.GraphTests.test_transitively_ordered_pairs_are_ignored) ... ok
test_all_checks_only_active_folders_with_steps (test_plan_preflight.PreflightCliTests.test_all_checks_only_active_folders_with_steps) ... ok
test_bad_input_exits_two (test_plan_preflight.PreflightCliTests.test_bad_input_exits_two) ... ok
test_clean_and_done_fixtures_pass (test_plan_preflight.PreflightCliTests.test_clean_and_done_fixtures_pass) ... ok
test_lane_fails_with_gate_of_independent_step (test_plan_preflight.PreflightCliTests.test_lane_fails_with_gate_of_independent_step) ... ok
test_note_is_counted_but_visible_only_on_request (test_plan_preflight.PreflightCliTests.test_note_is_counted_but_visible_only_on_request) ... ok
test_overlap_fails_with_gate_of_one_member (test_plan_preflight.PreflightCliTests.test_overlap_fails_with_gate_of_one_member) ... ok
```

## Remaining baseline work

Hosted branch rules, actual pinned rendering and release-build traces/timings, setup and upload stages, and manual sandbox inventory require their separately captured evidence. A successful local full PDF fixture run is still outstanding until the pinned renderer is supplied. The locally disabled renderer changes the execution path: --check did not measure rendering.

## Hosted baseline and local renderer setup

The exact [master push gate](https://github.com/dullroar/learn-programming-the-weird-way/actions/runs/49006336720) checked out this baseline and completed the `pdf-release` job. The job started about three seconds after run creation and took 469 seconds. Checkout took about two seconds, Node setup five seconds, dependency setup 67 seconds, source checks 259 seconds, editorial regressions 36 seconds, the warmed Mermaid gate one second, PDF fixtures four seconds and the three release builds with PDF lint 91 seconds. The failure-only report upload was skipped on success. The successful check includes the book, study guides, and curriculum. The separate `sandbox gate` workflow is manual dispatch. [The earlier successful sandbox run](https://github.com/dullroar/learn-programming-the-weird-way/actions/runs/47436938838) tested another revision. Ruleset `27270102` lists code-owner review and no named status contexts. The plan requires the existing PDF gate on the exact PR candidate.

For the separate native rendered comparison, the scratch environment uses Node 24.15.0, Mermaid CLI 12.2.0 from the existing matching lockfile environment, Chrome for Testing headless shell 147.0.7727.15 and the pinned Python PDF dependencies. The browser archive was extracted into scratch. Publication output goes to the detached scratch clone or its separate artifact directory. This setup supports the real renderer and release lint without dispatching a runtime sandbox or publishing an edition.

## Rendered local baseline

The scratch build completed all three source checks with the pinned renderer. Book source checking took 72.88 seconds with 80 diagrams redrawn. Study-guide checking took 11.91 seconds with 33 cache hits and three diagrams drawn. Curriculum checking took 2.13 seconds with one diagram drawn. The subsequent full Mermaid gate passed 80 diagrams across three families and verified a cache-only second pass. It took 0.23 seconds. The complete diagram regression suite passed 24 tests in 16.60 seconds wall time and the PDF fixture suite passed 22 in 3.48 seconds wall time, with zero skips in these renderer-equipped runs.

All three scratch release builds finished with their HTML, EPUB, PDF and lint checks. Book, guide and curriculum release wall times were 30.78, 17.78 and 4.01 seconds. These are local observations with the renderer cache populated by the preceding source checks. The artifacts went to separate scratch directories. They supply a native publishing baseline alongside the exact hosted success and the separately timed static checks.
