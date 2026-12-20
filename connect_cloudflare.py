import argparse
import logging
import subprocess

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def connect_to_warp(dry_run=False):
    command = ['warp-cli.exe', 'connect']
    if dry_run:
        logger.info("Dry run: would execute %s", " ".join(command))
        return
    logger.info("Connecting to Cloudflare WARP...")
    subprocess.run(command)
    logger.info("WARP connect command finished.")


def parse_args():
    parser = argparse.ArgumentParser(description="Connect to Cloudflare WARP.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be done without actually connecting.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    connect_to_warp(dry_run=args.dry_run)
