# Python Pioneer Game Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Welcome and ask for player name/]
    B --> C[Set score to zero]
    C --> D[/Show a question and choices/]
    D --> E[/Read answer/]
    E --> F{Correct?}
    F -- Yes --> G[Add one point and show Correct]
    F -- No --> H[Show correct answer]
    G --> I{More questions?}
    H --> I
    I -- Yes --> D
    I -- No --> J[Show score and feedback]
    J --> K[/Ask whether to play again/]
    K -- Yes --> C
    K -- No --> L[/Thank player/]
    L --> M([End])
```
