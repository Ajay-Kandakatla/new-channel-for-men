#!/usr/bin/env bash
# =========================================================
# Cron Setup for @mensrise.in Instagram Upload Scheduler
# =========================================================
#
# This script installs (or removes) cron jobs that run the
# upload scheduler 3 times daily at optimal posting times.
#
# Usage:
#   bash setup_cron.sh              # Install cron jobs
#   bash setup_cron.sh --uninstall  # Remove cron jobs
#
# Schedule (IST):
#   10:00 AM — Morning post
#    2:00 PM — Afternoon post
#    6:00 PM — Evening post
#
# Each run uploads 1 post (--count 1).
# =========================================================

set -euo pipefail

PROJECT_DIR="/Users/ajaykanda/mens-channel"
ENGINE_DIR="${PROJECT_DIR}/08-content-engine"
PYTHON_PATH="$(which python3)"
CRON_TAG="# mensrise-upload-scheduler"

LOG_FILE="${ENGINE_DIR}/upload.log"

# The three cron lines
CRON_JOBS=$(cat <<EOF
# Post 1 at 10:00 AM IST ${CRON_TAG}
0 10 * * * cd ${PROJECT_DIR} && ${PYTHON_PATH} ${ENGINE_DIR}/upload_scheduler.py --count 1 >> ${LOG_FILE} 2>&1 ${CRON_TAG}

# Post 2 at 2:00 PM IST ${CRON_TAG}
0 14 * * * cd ${PROJECT_DIR} && ${PYTHON_PATH} ${ENGINE_DIR}/upload_scheduler.py --count 1 >> ${LOG_FILE} 2>&1 ${CRON_TAG}

# Post 3 at 6:00 PM IST ${CRON_TAG}
0 18 * * * cd ${PROJECT_DIR} && ${PYTHON_PATH} ${ENGINE_DIR}/upload_scheduler.py --count 1 >> ${LOG_FILE} 2>&1 ${CRON_TAG}
EOF
)

install_cron() {
    echo "Installing @mensrise.in upload cron jobs..."
    echo ""

    # Remove any existing mensrise cron entries first
    (crontab -l 2>/dev/null || true) | grep -v "${CRON_TAG}" > /tmp/mensrise_cron_clean 2>/dev/null || true

    # Append the new jobs
    {
        cat /tmp/mensrise_cron_clean
        echo ""
        echo "${CRON_JOBS}"
    } | crontab -

    rm -f /tmp/mensrise_cron_clean

    echo "Cron jobs installed successfully!"
    echo ""
    echo "Schedule:"
    echo "  10:00 AM IST — Post 1"
    echo "   2:00 PM IST — Post 2"
    echo "   6:00 PM IST — Post 3"
    echo ""
    echo "Log file: ${LOG_FILE}"
    echo "Python:   ${PYTHON_PATH}"
    echo ""
    echo "Current crontab:"
    crontab -l 2>/dev/null | grep "${CRON_TAG}" || echo "  (none found — check crontab -l)"
    echo ""
    echo "To verify timezone, run: date"
    echo "To uninstall, run: bash ${ENGINE_DIR}/setup_cron.sh --uninstall"
}

uninstall_cron() {
    echo "Removing @mensrise.in upload cron jobs..."

    (crontab -l 2>/dev/null || true) | grep -v "${CRON_TAG}" > /tmp/mensrise_cron_clean 2>/dev/null || true
    crontab /tmp/mensrise_cron_clean
    rm -f /tmp/mensrise_cron_clean

    echo "Cron jobs removed."
    echo ""
    echo "Remaining crontab:"
    crontab -l 2>/dev/null || echo "  (empty)"
}

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
case "${1:-}" in
    --uninstall|-u|uninstall|remove)
        uninstall_cron
        ;;
    --help|-h)
        echo "Usage: bash setup_cron.sh [--uninstall]"
        echo ""
        echo "  (no args)     Install cron jobs for 3x daily uploads"
        echo "  --uninstall   Remove all mensrise upload cron jobs"
        ;;
    *)
        install_cron
        ;;
esac
