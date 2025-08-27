# LC Oscillator Simulation GUI

This project provides a graphical user interface (GUI) for simulating an LC oscillator circuit. The simulation allows users to visualize the current over time in an RLC circuit based on user-defined parameters.

## Project Structure

```
lc_oscillator_gui
├── src
│   ├── main.py          # Entry point of the application
│   ├── gui.py           # GUI setup and functionality
│   ├── oscillator.py     # Oscillator calculations
│   └── utils.py         # Utility functions for data handling
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```

## Installation

To set up the project, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd lc_oscillator_gui
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the application, execute the following command in the terminal:

```shell
python src/main.py
```

This will launch the GUI where you can input the parameters for the LC oscillator simulation, such as inductance, resistance, capacitance, initial voltage, and initial current. After entering the parameters, you can start the simulation to visualize the current over time.

## Make it Executable

If you want to package the project into an executable file `main.exe`, you can use `pyinstaller` to do the job:

1. Install the `pyinstaller` module

```shell
pip install pyinstaller 
```

2. Navigate to the directory to the project and package the project

```shell
cd lc_oscillator_gui/
pyinstaller --onefile --windowed src/main.py
```

3. Then you will find the `main.exe` executable file in the newly created directory `./dist/`

## Features

- User-friendly interface for inputting circuit parameters.
- Real-time visualization of the current in the RLC circuit.
- Support for underdamped, critically damped, and overdamped scenarios.

## Dependencies

The project requires the following Python packages:

- numpy
- matplotlib
- Tkinter 

Make sure to install these packages using the `requirements.txt` file provided in the project.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.