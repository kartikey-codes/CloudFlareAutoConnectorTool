import argparse
import logging
import subprocess

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def create_scheduled_task(task_name, script_path, start_time, dry_run=False):
    # Construct PowerShell commands to create the scheduled task
    ps_commands = [
        f"$taskTrigger = New-ScheduledTaskTrigger -Daily -At '{start_time}'",
        "$taskSettings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries:$true -DontStopIfGoingOnBatteries:$true -StartWhenAvailable:$true -DontStopOnIdleEnd:$false -RunOnlyIfNetworkAvailable:$false",
        f"$taskAction = New-ScheduledTaskAction -Execute '{script_path}'",
        f"Register-ScheduledTask -TaskName '{task_name}' -Action $taskAction -Trigger $taskTrigger -Settings $taskSettings"
    ]

    # Execute PowerShell commands
    ps_script = "\n".join(ps_commands)

    if dry_run:
        logger.info("Dry run: would execute the following PowerShell script:\n%s", ps_script)
        return

    logger.info("Creating scheduled task '%s' for '%s' at '%s'...", task_name, script_path, start_time)
    subprocess.run(["powershell", "-Command", ps_script], check=True)
    logger.info("Scheduled task '%s' created successfully.", task_name)


def parse_args():
    parser = argparse.ArgumentParser(description="Create a scheduled task to run AutoCloudfareConnect.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be done without actually creating the scheduled task.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    task_name = "AutoConnectCloudflare"
    script_path = r"C:\Program Files (x86)\AutoCloudfareConnect\connect_cloudflare.exe"
    start_time = "00:14"

    create_scheduled_task(task_name, script_path, start_time, dry_run=args.dry_run)
