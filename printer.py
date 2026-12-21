import subprocess


def send_to_printer(zpl: str, printer: str) -> str:
    try:
        result = subprocess.run(
            ["lp", "-d", printer, "-o", "raw"],
            input=zpl.encode("ascii"),
            capture_output=True,
            check=True,
        )
    except subprocess.CalledProcessError as error:
        detail = error.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(detail or f"lp zakończyło się kodem {error.returncode}") from error

    return result.stdout.decode("utf-8", errors="replace").strip()
