# Connect 4 Multiplayer Game

This project is a multiplayer Connect 4 game implemented in Python using the Tkinter library for the graphical user interface. The game follows the Model-View-Controller (MVC) architecture, ensuring a clear separation of concerns.

## Project Structure

```
connect4-multiplayer
├── src
│   ├── game_logic.py        # Contains the core game logic and rules
│   ├── main_app.py          # Manages the GUI and user interactions
│   └── models
│       └── __init__.py      # Initializes the models package
├── tests
│   └── test_game.py         # Contains unit tests for game logic
├── requirements.txt          # Lists project dependencies
└── README.md                 # Project documentation
```

## Features

- **Game Logic**: The `Connect4Model` class handles the game board, validates moves, checks for winners in all directions (horizontal, vertical, diagonal), and manages player turns.
- **Graphical User Interface**: The `Connect4GUI` class provides an interactive interface using Tkinter, allowing players to click on columns to drop their coins.
- **Unit Testing**: The project includes unit tests to ensure the game logic functions correctly, covering win conditions and turn switching.

## Requirements

To run this project, you need to have Python installed along with the following dependencies:

- tkinter

You can install the required libraries using the following command:

```
pip install -r requirements.txt
```

## Running the Game

To start the game, run the `main_app.py` file:

```
python src/main_app.py
```

## Contributing

Feel free to contribute to this project by submitting issues or pull requests. Your feedback and suggestions are welcome!

## License

This project is open-source and available under the MIT License.