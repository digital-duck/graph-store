# data-graph/ask-sql-check Specification

## Purpose

Defines how the `ask` recipe's check compares a model's SQL with the semantic model's relationships before and after running it, so that a join the model does not declare is never accepted silently.

## Requirements

### Requirement: Every join is compared with the model's relationships
The check SHALL warn, naming both columns, for each equality between columns of two modelled tables that joins them and is not a declared relationship, whether the join is written `JOIN ... ON`, `JOIN ... USING`, or as a comma join with the equality in `WHERE`. Warnings SHALL NOT make the check fail.

#### Scenario: Comma join with a declared relationship
- **GIVEN** a relationship `orders.customer_id -> customers.id`
- **WHEN** the SQL is `SELECT ... FROM orders o, customers c WHERE o.customer_id = c.id`
- **THEN** the check passes with no join warning

#### Scenario: Comma join with an undeclared equality
- **WHEN** the SQL is `FROM orders o, customers c WHERE o.region = c.region` and no relationship declares it
- **THEN** the check passes and warns that `orders.region = customers.region` is not a relationship of the model

#### Scenario: USING join
- **WHEN** the SQL is `FROM orders JOIN customers USING (region)` and no relationship declares it
- **THEN** the check warns that `orders.region = customers.region` is not a relationship of the model

#### Scenario: Declared join in ON is unchanged
- **WHEN** the SQL joins `orders` to `customers` with the declared `ON` equality
- **THEN** no join warning is reported

### Requirement: Table aliases are resolved in their own query scope
The check SHALL resolve a table alias or name to the table of the query scope (the statement, a subquery, or a CTE body) that declares it. The same alias bound to different tables in different scopes SHALL NOT change which table is reported in `uses` or in join warnings.

#### Scenario: One alias, two tables in two subqueries
- **WHEN** the SQL has a subquery `FROM orders t` and another subquery `FROM customers t`, each joined on its own declared relationship
- **THEN** `uses` lists both `orders` and `customers`, and no join warning is reported

#### Scenario: Undeclared join inside a subquery that reuses an outer alias
- **WHEN** the outer query aliases `customers` as `c` and a subquery aliases `orders` as `c` and joins it on an undeclared equality
- **THEN** the warning names `orders`, not `customers`
