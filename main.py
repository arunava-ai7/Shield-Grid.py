# ==========================================================
# GRIDSHIELD INDUSTRIAL EV GRID PROTECTION SYSTEM
# ==========================================================

import random
import time
from enum import Enum
from dataclasses import dataclass


# ==========================================================
# SYSTEM MODES
# ==========================================================

class GridMode(Enum):

    STARTUP = "STARTUP"

    NORMAL = "NORMAL"

    FAST_CHARGING = "FAST_CHARGING"

    LOAD_BALANCING = "LOAD_BALANCING"

    PROTECTION = "PROTECTION"

    EMERGENCY = "EMERGENCY"

    V2G = "V2G"

    SHUTDOWN = "SHUTDOWN"

    CRITICAL_FAILURE = "CRITICAL_FAILURE"


# ==========================================================
# SAFETY LIMITS
# ==========================================================

class SafetyLimits:

    MIN_SAFE_VOLTAGE = 215

    MAX_SAFE_VOLTAGE = 242

    MAX_TRANSFORMER_CURRENT = 90

    MAX_TRANSFORMER_TEMPERATURE = 85

    MAX_BATTERY_TEMPERATURE = 45

    MIN_GRID_FREQUENCY = 49.5

    MAX_GRID_FREQUENCY = 50.5

    MAX_HARMONIC_DISTORTION = 5

    MIN_POWER_FACTOR = 0.85

    MAX_ENERGY_DEBT = 30


# ==========================================================
# SENSOR DATA MODEL
# ==========================================================

@dataclass
class SensorData:

    voltage: float

    transformer_current: float

    transformer_temperature: float

    battery_temperature: float

    grid_frequency: float

    power_factor: float

    harmonic_distortion: float

    short_circuit_detected: bool

    ground_fault_detected: bool

    relay_feedback_ok: bool


# ==========================================================
# AI PREDICTION ENGINE
# ==========================================================

class GridAIEngine:

    def calculate_overload_risk(

        self,
        current,
        transformer_temperature,
        voltage

    ):

        risk = (

            (current / 100) * 0.5 +

            (transformer_temperature / 100) * 0.3 +

            ((240 - voltage) / 100) * 0.2

        )

        return round(risk, 2)

    def calculate_transformer_health(

        self,
        current,
        temperature

    ):

        health = 100 - (

            current * 0.4 +

            temperature * 0.3

        )

        if health < 0:
            health = 0

        return round(health, 2)


# ==========================================================
# SENSOR MANAGER
# ==========================================================

class SensorManager:

    def collect_sensor_data(self):

        return SensorData(

            voltage=round(
                random.uniform(210, 243), 2
            ),

            transformer_current=round(
                random.uniform(45, 105), 2
            ),

            transformer_temperature=round(
                random.uniform(40, 92), 2
            ),

            battery_temperature=round(
                random.uniform(28, 48), 2
            ),

            grid_frequency=round(
                random.uniform(49.0, 51.0), 2
            ),

            power_factor=round(
                random.uniform(0.75, 1.0), 2
            ),

            harmonic_distortion=round(
                random.uniform(1, 8), 2
            ),

            short_circuit_detected=random.choice(
                [False, False, False, False, True]
            ),

            ground_fault_detected=random.choice(
                [False, False, False, False, True]
            ),

            relay_feedback_ok=random.choice(
                [True, True, True, True, False]
            )

        )


# ==========================================================
# BATTERY MANAGER
# ==========================================================

class BatteryManager:

    def __init__(self):

        self.battery_level = 40

        self.energy_debt = 0

    def update_battery(

        self,
        charging_current

    ):

        increment = charging_current * 0.04

        self.battery_level += increment

        if self.battery_level > 100:

            self.battery_level = 100

    def emergency_charge(self):

        if (
            self.energy_debt >=
            SafetyLimits.MAX_ENERGY_DEBT
        ):

            print("\nEmergency charge denied")

            return

        self.energy_debt += 10

        self.battery_level += 10

        print("\nEmergency charging enabled")

    def execute_v2g(self):

        if self.energy_debt <= 0:

            return

        self.energy_debt -= 5

        if self.energy_debt < 0:

            self.energy_debt = 0

        print("\nV2G repayment active")


# ==========================================================
# SAFETY ENGINE
# ==========================================================

class SafetyEngine:

    def evaluate_system(

        self,
        data,
        ai_engine

    ):

        if data.short_circuit_detected:

            return (
                GridMode.CRITICAL_FAILURE,
                "SHORT CIRCUIT DETECTED"
            )

        if data.ground_fault_detected:

            return (
                GridMode.CRITICAL_FAILURE,
                "GROUND FAULT DETECTED"
            )

        if not data.relay_feedback_ok:

            return (
                GridMode.CRITICAL_FAILURE,
                "RELAY FAILURE"
            )

        if (
            data.transformer_current >
            SafetyLimits.MAX_TRANSFORMER_CURRENT
        ):

            return (
                GridMode.PROTECTION,
                "TRANSFORMER OVERLOAD"
            )

        if (
            data.transformer_temperature >
            SafetyLimits.MAX_TRANSFORMER_TEMPERATURE
        ):

            return (
                GridMode.PROTECTION,
                "TRANSFORMER OVERHEATING"
            )

        if (
            data.battery_temperature >
            SafetyLimits.MAX_BATTERY_TEMPERATURE
        ):

            return (
                GridMode.CRITICAL_FAILURE,
                "BATTERY THERMAL RUNAWAY"
            )

        if (
            data.voltage <
            SafetyLimits.MIN_SAFE_VOLTAGE
        ):

            return (
                GridMode.LOAD_BALANCING,
                "LOW GRID VOLTAGE"
            )

        if (
            data.grid_frequency <
            SafetyLimits.MIN_GRID_FREQUENCY
            or
            data.grid_frequency >
            SafetyLimits.MAX_GRID_FREQUENCY
        ):

            return (
                GridMode.PROTECTION,
                "GRID FREQUENCY INSTABILITY"
            )

        if (
            data.harmonic_distortion >
            SafetyLimits.MAX_HARMONIC_DISTORTION
        ):

            return (
                GridMode.PROTECTION,
                "HARMONIC DISTORTION DETECTED"
            )

        overload_risk = (

            ai_engine.calculate_overload_risk(

                data.transformer_current,
                data.transformer_temperature,
                data.voltage

            )

        )

        if overload_risk > 0.82:

            return (
                GridMode.PROTECTION,
                "AI PREDICTED OVERLOAD"
            )

        if (
            data.voltage > 228
            and
            data.transformer_current < 65
        ):

            return (
                GridMode.FAST_CHARGING,
                "GRID STABLE"
            )

        return (
            GridMode.NORMAL,
            "NORMAL OPERATION"
        )


# ==========================================================
# GRIDSHIELD OPERATING SYSTEM
# ==========================================================

class GridShieldOS:

    def __init__(self):

        self.mode = GridMode.STARTUP

        self.current_output = 0

        self.system_locked = False

        self.runtime_cycle = 0

        self.sensor_manager = SensorManager()

        self.battery_manager = BatteryManager()

        self.safety_engine = SafetyEngine()

        self.ai_engine = GridAIEngine()

        self.initialize_system()

    # ======================================================
    # INITIALIZATION
    # ======================================================

    def initialize_system(self):

        print("\nInitializing GridShield")

        systems = [

            "Voltage Sensors",
            "Current Sensors",
            "Thermal Sensors",
            "Relay Systems",
            "Battery Interface",
            "AI Engine",
            "Protection Layer",
            "Transformer Monitor"

        ]

        for system in systems:

            print(f"Checking {system}")

            time.sleep(0.2)

        print("\nAll systems operational")

        self.mode = GridMode.NORMAL

    # ======================================================
    # MODE CONTROLLER
    # ======================================================

    def update_mode(

        self,
        mode,
        reason

    ):

        self.mode = mode

        print("\n================================================")

        print(f"MODE: {mode.value}")

        print(f"REASON: {reason}")

        print("================================================")

        if mode == GridMode.NORMAL:

            self.current_output = 16

        elif mode == GridMode.FAST_CHARGING:

            self.current_output = 28

        elif mode == GridMode.LOAD_BALANCING:

            self.current_output = 6

        elif mode == GridMode.PROTECTION:

            self.current_output = 3

        elif mode == GridMode.CRITICAL_FAILURE:

            self.current_output = 0

            self.system_locked = True

            print("\nSYSTEM LOCKDOWN ACTIVATED")

            print("Charging relay disconnected")

            print("Battery isolation enabled")

            print("Transformer protection active")

    # ======================================================
    # DISPLAY SYSTEM
    # ======================================================

    def display_dashboard(

        self,
        data

    ):

        transformer_health = (

            self.ai_engine.calculate_transformer_health(

                data.transformer_current,
                data.transformer_temperature

            )

        )

        print("\nGRIDSHIELD LIVE DASHBOARD")

        print("--------------------------------------------")

        print(f"Voltage                 : {data.voltage} V")

        print(
            f"Transformer Current     : "
            f"{data.transformer_current} A"
        )

        print(
            f"Transformer Temperature : "
            f"{data.transformer_temperature} C"
        )

        print(
            f"Battery Temperature     : "
            f"{data.battery_temperature} C"
        )

        print(
            f"Grid Frequency          : "
            f"{data.grid_frequency} Hz"
        )

        print(
            f"Power Factor            : "
            f"{data.power_factor}"
        )

        print(
            f"Harmonic Distortion     : "
            f"{data.harmonic_distortion} %"
        )

        print(
            f"Charging Current        : "
            f"{self.current_output} A"
        )

        print(
            f"Battery Level           : "
            f"{round(self.battery_manager.battery_level, 1)} %"
        )

        print(
            f"Energy Debt             : "
            f"{self.battery_manager.energy_debt} %"
        )

        print(
            f"Transformer Health      : "
            f"{transformer_health} %"
        )

        print(
            f"System Mode             : "
            f"{self.mode.value}"
        )

    # ======================================================
    # MAIN EXECUTION LOOP
    # ======================================================

    def run(self):

        while not self.system_locked:

            self.runtime_cycle += 1

            print(
                f"\n=============== "
                f"CYCLE {self.runtime_cycle} "
                f"==============="
            )

            data = (

                self.sensor_manager.collect_sensor_data()

            )

            mode, reason = (

                self.safety_engine.evaluate_system(

                    data,
                    self.ai_engine

                )

            )

            self.update_mode(

                mode,
                reason

            )

            self.battery_manager.update_battery(

                self.current_output

            )

            if self.runtime_cycle == 4:

                self.battery_manager.emergency_charge()

            if self.runtime_cycle >= 7:

                self.battery_manager.execute_v2g()

            self.display_dashboard(data)

            time.sleep(1)

            if self.runtime_cycle >= 15:

                print("\nSimulation completed")

                break


# ==========================================================
# SYSTEM STARTUP
# ==========================================================

print("\n=================================================")
print("GRIDSHIELD AI EV GRID PROTECTION PLATFORM")
print("=================================================")

gridshield = GridShieldOS()

gridshield.run()

print("\nGridShield execution finished")
