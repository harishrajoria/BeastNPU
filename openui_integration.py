"""
BeastNPU OpenUI Integration Module
Provides integration between BeastNPU API and OpenUI Chat Interface
Automatically downloads and sets up OpenUI if not present locally
"""

import os
import json
import sys
import subprocess
from pathlib import Path

class OpenUIIntegration:
    """Manages BeastNPU + OpenUI integration"""
    
    OPENUI_REPO = "https://github.com/thesysdev/openui.git"
    
    def __init__(self):
        self.npu_root = Path(__file__).parent
        self.openui_root = self.npu_root.parent / "openui"
        self.api_url = "http://127.0.0.1:5000/v1"
        self.openui_port = 3000
        
    def is_openui_available(self):
        """Check if OpenUI is installed"""
        # Check for package.json (indicator of OpenUI installation)
        package_json = self.openui_root / "package.json"
        if package_json.exists():
            return True
        
        # Check for main app file
        app_file = self.openui_root / "app.py"
        if app_file.exists():
            return True
        
        return False
    
    def setup_openui(self):
        """Auto-download and setup OpenUI from GitHub"""
        print("\n" + "="*70)
        print("OPENUI AUTO-SETUP")
        print("="*70 + "\n")
        
        print(f"Repository: {self.OPENUI_REPO}")
        print(f"Download location: {self.openui_root}\n")
        
        # Create openui directory
        self.openui_root.mkdir(parents=True, exist_ok=True)
        
        try:
            print("[1/4] Cloning OpenUI repository...")
            result = subprocess.run(
                ["git", "clone", self.OPENUI_REPO, str(self.openui_root)],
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
            
            print("[2/4] Checking for dependencies...")
            
            # Check for Node.js dependencies
            package_json = self.openui_root / "package.json"
            if package_json.exists():
                print("Installing Node.js dependencies (npm install)...")
                result = subprocess.run(
                    ["npm", "install"],
                    cwd=str(self.openui_root),
                    capture_output=True,
                    text=True,
                    timeout=600
                )
                
                if result.returncode != 0:
                    print("WARNING: npm install may have issues")
                    if "not found" in result.stderr.lower():
                        print("Note: Node.js not found. Install from https://nodejs.org")
                    print("Continuing anyway...\n")
                else:
                    print("[OK] Node.js dependencies installed\n")
            
            # Check for Python dependencies
            requirements_txt = self.openui_root / "requirements.txt"
            if requirements_txt.exists():
                print("Installing Python dependencies...")
                result = subprocess.run(
                    ["pip", "install", "-r", str(requirements_txt)],
                    capture_output=True,
                    text=True,
                    timeout=300
                )
                
                if result.returncode != 0:
                    print("WARNING: Some Python dependencies may not have installed")
                    print("Continuing anyway...\n")
                else:
                    print("[OK] Python dependencies installed\n")
            
            print("[3/4] Creating OpenUI configuration...")
            self.create_openui_config_file()
            
            print("[4/4] Verifying installation...")
            if self.is_openui_available():
                print("[OK] OpenUI setup complete!\n")
                print("="*70 + "\n")
                return True
            else:
                print("ERROR: OpenUI files not found after setup")
                return False
                
        except subprocess.TimeoutExpired:
            print("ERROR: Setup timed out")
            return False
        except Exception as e:
            print(f"ERROR: Setup failed: {e}")
            return False
    
    def create_openui_config_file(self):
        """Create configuration file for OpenUI"""
        config = {
            "api": {
                "baseUrl": self.api_url,
                "timeout": 30000,
                "retries": 3
            },
            "models": [
                {
                    "id": "tinyllama-npu-int4",
                    "name": "TinyLlama (NPU)",
                    "provider": "beastnpu"
                },
                {
                    "id": "neural-chat-npu-int4",
                    "name": "Neural-Chat (NPU)",
                    "provider": "beastnpu"
                },
                {
                    "id": "phi-npu-int4",
                    "name": "Phi-2 (NPU)",
                    "provider": "beastnpu"
                }
            ],
            "defaultModel": "tinyllama-npu-int4",
            "ui": {
                "theme": "dark",
                "port": self.openui_port
            }
        }
        
        config_path = self.openui_root / "beastnpu_config.json"
        try:
            with open(config_path, 'w') as f:
                json.dump(config, f, indent=2)
            print(f"[OK] Configuration created at {config_path}")
        except Exception as e:
            print(f"WARNING: Could not create config file: {e}")
    
    def get_integration_config(self):
        """Get configuration for OpenUI integration"""
        config = {
            "beastnpu": {
                "api_url": self.api_url,
                "api_port": 5000,
                "models_dir": str(self.npu_root),
                "features": ["chat", "internet_mode", "model_switching"],
                "default_model": "tinyllama-npu-int4"
            },
            "openui": {
                "port": self.openui_port,
                "available": self.is_openui_available(),
                "path": str(self.openui_root) if self.is_openui_available() else None,
                "repo": self.OPENUI_REPO
            }
        }
        return config
    
    def print_status(self):
        """Print integration status"""
        config = self.get_integration_config()
        
        print("\n" + "="*70)
        print("BeastNPU + OpenUI Integration Status")
        print("="*70 + "\n")
        
        print(f"BeastNPU API: {config['beastnpu']['api_url']}")
        print(f"Models Directory: {config['beastnpu']['models_dir']}")
        print(f"Default Model: {config['beastnpu']['default_model']}")
        print(f"Features: {', '.join(config['beastnpu']['features'])}\n")
        
        openui_status = "[OK] Available" if config['openui']['available'] else "[NOT FOUND]"
        print(f"OpenUI Status: {openui_status}")
        print(f"OpenUI Port: {config['openui']['port']}")
        if config['openui']['available']:
            print(f"OpenUI Path: {config['openui']['path']}")
        else:
            print(f"Repository: {config['openui']['repo']}")
        
        print("\n" + "="*70 + "\n")

def main():
    """Main integration check"""
    integration = OpenUIIntegration()
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "status":
            integration.print_status()
        elif cmd == "setup":
            if integration.is_openui_available():
                print("OpenUI is already installed")
                sys.exit(0)
            else:
                success = integration.setup_openui()
                sys.exit(0 if success else 1)
        elif cmd == "check":
            if integration.is_openui_available():
                print("[OK] OpenUI is available")
                sys.exit(0)
            else:
                print("[NOT FOUND] OpenUI not installed")
                sys.exit(1)
    else:
        integration.print_status()

if __name__ == "__main__":
    main()
