#!/bin/bash
# Start continuous monitoring

echo "========================================"
echo "📊 STARTING CONTINUOUS MONITORING"
echo "========================================"
echo ""
echo "This will run monitoring every 5 seconds."
echo "Press Ctrl+C to stop."
echo ""
echo "Starting in 3 seconds..."
sleep 3

# Run watch command
watch -n 5 ./monitor_collection.sh



