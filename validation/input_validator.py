def validate_positive_parameters(**parameters: float) -> None:
    for name, value in parameters.items():
        if value is None or value <= 0:
            raise ValueError(f"{name} must be greater than zero.")
