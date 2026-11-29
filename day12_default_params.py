def format_log(message: str, level: str = "INFO", prefix: str = "[APP]") -> str:
    return print(f"{prefix} {level} {message}")
format_log("Program Started")
format_log("Low disk space", level="WARNING")
format_log(prefix="[AUTH]", message="Login failed", level="ERROR")