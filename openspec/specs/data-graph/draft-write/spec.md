# data-graph/draft-write Specification

## Purpose

Defines where and under what conditions the `ossie_draft` recipe may write the semantic model it drafted, so that a model-written file cannot replace a user's configuration or an existing file by accident.

## Requirements

### Requirement: The output path is absolute and under home or the temporary folder
The recipe SHALL refuse, before any model call, an output path that is not absolute or that does not resolve to a place under the user's home or the temporary folder. The refusal SHALL exit `refused` with error code `E_WRITE_REFUSED` and write nothing.

#### Scenario: A relative path
- **WHEN** `output_path` is `relative.yaml`
- **THEN** the run exits `refused` with `E_WRITE_REFUSED` after zero model calls

#### Scenario: A path outside home and the temporary folder
- **WHEN** `output_path` is `/etc/shop.yaml`
- **THEN** the run exits `refused` with `E_WRITE_REFUSED` after zero model calls

### Requirement: Only YAML files are written
The recipe SHALL write only to a path whose name ends in `.yaml` or `.yml`, in any letter case, and SHALL refuse any other path before any model call.

#### Scenario: A file that is not YAML
- **WHEN** `output_path` is `<home>/notes.txt`
- **THEN** the run exits `refused` with `E_WRITE_REFUSED` after zero model calls, and the message names the required suffix

#### Scenario: A YAML file in the temporary folder
- **WHEN** `output_path` is `<tmp>/shop.semantic_model.yml`
- **THEN** the run is not refused for its name

### Requirement: Hidden locations are never written
The recipe SHALL refuse a path when any component of its resolved path below the user's home, or below the temporary folder, starts with a dot, whether it is a directory or the file. A symlink SHALL be judged by where it leads.

#### Scenario: A dotfile in home
- **WHEN** `output_path` is `<home>/.bashrc` or `<home>/.ssh/authorized_keys.yaml`, with `overwrite` yes
- **THEN** the run exits `refused` with `E_WRITE_REFUSED` after zero model calls, and the file is unchanged

#### Scenario: A hidden folder further down
- **WHEN** `output_path` is `<home>/projects/.cache/model.yaml`
- **THEN** the run exits `refused` with `E_WRITE_REFUSED`

#### Scenario: A symlink into a hidden place
- **GIVEN** `<tmp>/link.yaml` is a symlink to `<home>/.config/app.yaml`
- **WHEN** `output_path` is `<tmp>/link.yaml`
- **THEN** the run exits `refused` with `E_WRITE_REFUSED`

### Requirement: An existing file is replaced only with overwrite, checked when writing
The recipe SHALL NOT replace an existing file unless `overwrite` is yes. The rule SHALL hold at the moment of writing as well as before the model calls, so a file that appears in between is kept.

#### Scenario: The file exists before the run
- **GIVEN** the output file exists and `overwrite` is not yes
- **WHEN** the recipe runs
- **THEN** it exits `refused` after zero model calls and the file keeps its content

#### Scenario: The file appears during the run
- **GIVEN** the output file does not exist when the run starts, and exists when the checked model is ready to be written, and `overwrite` is not yes
- **WHEN** the write step runs
- **THEN** it fails without writing, and the file keeps its content

#### Scenario: Overwrite asked for
- **GIVEN** the output file exists and `overwrite` is yes
- **WHEN** the recipe runs and the model checks pass
- **THEN** the file is replaced with the drafted model
