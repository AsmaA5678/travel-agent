"""
Utility script to start all MCP servers for the Travel Planning Agent
"""
import subprocess
import time
import sys
import os

def start_server(script_name, port):
    """Start an MCP server in a new process."""
    print(f"Starting {script_name} on port {port}...")
    
    if sys.platform == "win32":
        # Windows
        process = subprocess.Popen(
            ["python", script_name],
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )
    else:
        # Unix-like systems
        process = subprocess.Popen(
            ["python", script_name],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
    
    return process

def main():
    print("=" * 60)
    print("Starting All MCP Servers for Travel Planning Agent")
    print("=" * 60)
    
    servers = [
        ("destination_mcp_server.py", 3000),
        ("budget_mcp_server.py", 3001),
        ("weather_mcp_server.py", 3002),
        ("currency_mcp_server.py", 3003),
        ("calculator_mcp_server.py", 3004)
    ]
    
    processes = []
    
    for script, port in servers:
        if not os.path.exists(script):
            print(f"⚠️  WARNING: {script} not found!")
            continue
        
        try:
            proc = start_server(script, port)
            processes.append(proc)
            time.sleep(1)  # Wait a bit between starting servers
        except Exception as e:
            print(f"❌ Error starting {script}: {e}")
    
    print("\n" + "=" * 60)
    print(f"✅ Started {len(processes)} MCP servers")
    print("=" * 60)
    print("\nServers running:")
    print("  🗺️  Destination Search - http://127.0.0.1:3000")
    print("  💰 Budget Calculator - http://127.0.0.1:3001")
    print("  🌤️  Weather Service - http://127.0.0.1:3002")
    print("  💱 Currency Converter - http://127.0.0.1:3003")
    print("  🔢 Calculator - http://127.0.0.1:3004")
    print("\n⚠️  Keep this window open to keep servers running!")
    print("📝 Press Ctrl+C to stop all servers")
    print("\nNext steps:")
    print("  1. Open a new terminal")
    print("  2. Activate venv: venv\\Scripts\\activate")
    print("  3. Run: streamlit run app.py")
    print("=" * 60)
    
    try:
        # Keep script running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Stopping all servers...")
        for proc in processes:
            proc.terminate()
        print("✅ All servers stopped")

if __name__ == "__main__":
    main()