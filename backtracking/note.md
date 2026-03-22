# Recursion Backtracking

- Make decisions
- Recursion
- Base case
- Undo decisions

## The framework of backtracking

```python
result = []
def backtrack(path, choice_list):
    if end_condition_met:
        result.add(path)
        return

    for choice in choice_list:
        make_choice
        backtrack(path, choice_list)
        undo_choice
```

# Problems

## Subsets
