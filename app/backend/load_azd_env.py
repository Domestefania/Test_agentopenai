import json
import logging
import os
import subprocess

from dotenv import load_dotenv

logger = logging.getLogger("scripts")


def load_azd_env():
    """
    Load environment variables from azd if available.
    If azd is not installed (local dev), skip silently.
    """
    try:
        result = subprocess.run(
            "azd env list -o json",
            shell=True,
            capture_output=True,
            text=True
        )
        if result.returncode != 0 or not result.stdout:
            # azd not available → local mode
            logger.info("azd not available, using local environment variables")
            return

        env_json = json.loads(result.stdout)
        env_file_path = None

        for entry in env_json:
            if entry.get("IsDefault"):
                env_file_path = entry.get("DotEnvPath")

        if not env_file_path:
            logger.info("No default azd env file found, using local environment variables")
            return

        loading_mode = os.getenv("LOADING_MODE_FOR_AZD_ENV_VARS") or "override"

        if loading_mode == "no-override":
            logger.info("Loading azd env from %s without override", env_file_path)
            load_dotenv(env_file_path, override=False)
        else:
            logger.info("Loading azd env from %s with override", env_file_path)
            load_dotenv(env_file_path, override=True)

    except Exception as e:
        logger.info("Skipping azd env loading (local dev): %s", e)
        return
