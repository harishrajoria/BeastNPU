"""
BeastNPU Odysseus Integration Module
Provides integration between BeastNPU API and Odysseus Chat UI
Automatically downloads and sets up Odysseus if not present locally
"""

import os
import json
import sys
import subprocess
from pathlib import Path

class OdysseusIntegration:
    """Manages BeastNPU + Odysseus integration"""
    
    ODYSSEUS_REPO = "https://github.com/odysseus-dev/odysseus.git"
    
    def __init__(self):
        self.npu_root = Path(__file__).parent
        self.odysseus_root = self.npu_root.parent / "odysseus"
        self.api_url = "http://127.0.0.1:5000/v1"
        self.odysseus_port = 7000
        
    def is_odysseus_available(self):
        """Check if Odysseus is installed"""
        launch_script = self.odysseus_root / "launch-windows.ps1"
        if launch_script.exists():
            return True
        
        # Check alternate location
        alt_script = self.odysseus_root / "odysseus" / "launch-windows.ps1"
        return alt_script.exists()
    
    def setup_odysseus(self):
        """Auto-download and setup Odysseus from GitHub"""
        print("\n" + "="*70)
        print("ODYSSEUS AUTO-SETUP")
        print("="*70 + "\n")
        
        print(f"Repository: {self.ODYSSEUS_REPO}")
        print(f"Download location: {self.odysseus_root}\n")
        
        # Create odysseus directory
        self.odysseus_root.mkdir(parents=True, exist_ok=True)
        
        try:
            print("[1/3] Cloning Odysseus repository...")
            result = subprocess.run(
                ["git", "clone", self.ODYSSEUS_REPO, str(self.odysseus_root)],
                capture_output=True,
                text=True,
                timeout=120
            )
            
            if result.returncode != 0:
                print(f"WARNING: Clone failed with code {result.returncode}")
                if "not found" in result.stderr.lower() or "not found" in result.stdout.lower():
                    print("ERROR: Git not installed. Please install from https://git-scm.com")
                    return False
                print(f"Error output: {result.stderr}")
                return False
            
            print("[OK] Repository cloned successfully\n")
            
            print("[2/3] Checking for requirements...")
            req_file = self.odysseus_root / "requirements.txt"
            if req_file.exists():
                print("Installing Python dependencies...")
                result = subprocess.run(
                    ["pip", "install", "-r", str(req_file)],
                    capture_output=True,
                    text=True,
                    timeout=300
                )
                
                if result.returncode != 0:
                    print("WARNING: Some dependencies may not have installed")
                    print("Continuing anyway...\n")
                else:
                    print("[OK] Dependencies installed\n")
            
            print("[3/3] Verifying installation...")
            if self.is_odysseus_available():
                print("[OK] Odysseus setup complete!\n")
                print("="*70 + "\n")
                return True
            else:
                print("ERROR: Odysseus launch script not found after setup")
                return False
                
        except subprocess.TimeoutExpired:
            print("ERROR: Setup timed out")
            return False
        except Exception as e:
            print(f"ERROR: Setup failed: {e}")
            return False
    
    def get_integration_config(self):
        """Get configuration for Odysseus integration"""
        config = {
            "beastnpu": {
                "api_url": self.api_url,
                "api_port": 5000,
                "models_dir": str(self.npu_root),
                "features": ["chat", "internet_mode", "model_switching"],
                "default_model": "tinyllama-npu-int4"
            },
            "odysseus": {
                "port": self.odysseus_port,
                "bind_host": "127.0.0.1",
                "available": self.is_odysseus_available(),
                "path": str(self.odysseus_root) if self.is_odysseus_available() else None,
                "repo": self.ODYSSEUS_REPO
            }
        }
        return config
    
    def create_odysseus_config(self):
        """Create Odysseus configuration for BeastNPU"""
        config = {
            "api_backends": {
                "beastnpu": {
                    "name": "BeastNPU",
                    "url": self.api_url,
                    "type": "openai_compatible",
                    "models": [
                        "tinyllama-npu-int4",
                        "neural-chat-npu-int4",
                        "phi-npu-int4"
                    ],
                    "default_model": "tinyllama-npu-int4",
                    "features": {
                        "streaming": True,
                        "vision": False,
                        "internet_mode": True,
                        "web_search": True
                    }
                }
            },
            "default_backend": "beastnpu"
        }
        return config
    
    def print_status(self):
        """Print integration status"""
        config = self.get_integration_config()
        
        print("\n" + "="*70)
        print("BeastNPU + Odysseus Integration Status")
        print("="*70 + "\n")
        
        print(f"BeastNPU API: {config['beastnpu']['api_url']}")
        print(f"Models Directory: {config['beastnpu']['models_dir']}")
        print(f"Default Model: {config['beastnpu']['default_model']}")
        print(f"Features: {', '.join(config['beastnpu']['features'])}\n")
        
        odysseus_status = "[OK] Available" if config['odysseus']['available'] else "[NOT FOUND]"
        print(f"Odysseus Status: {odysseus_status}")
        print(f"Odysseus Port: {config['odysseus']['port']}")
        if config['odysseus']['available']:
            print(f"Odysseus Path: {config['odysseus']['path']}")
        else:
            print(f"Repository: {config['odysseus']['repo']}")
        
        print("\n" + "="*70 + "\n")

def main():
    """Main integration check"""
    integration = OdysseusIntegration()
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "status":
            integration.print_status()
        elif cmd == "setup":
            if integration.is_odysseus_available():
                print("Odysseus is already installed")
                sys.exit(0)
            else:
                success = integration.setup_odysseus()
                sys.exit(0 if success else 1)
        elif cmd == "config":
            config = integration.create_odysseus_config()
            print(json.dumps(config, indent=2))
        elif cmd == "check":
            if integration.is_odysseus_available():
                print("[OK] Odysseus is available")
                sys.exit(0)
            else:
                print("[NOT FOUND] Odysseus not installed")
                sys.exit(1)
    else:
        integration.print_status()

if __name__ == "__main__":
    main()

