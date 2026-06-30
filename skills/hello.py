from gitagent import skill


@skill(name="greet", description="Greet the user by name")
def greet(name: str) -> str:
    """Return a personalized greeting."""
    return f"Hello, {name}! I'm your GitAgent."
