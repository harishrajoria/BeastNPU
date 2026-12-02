#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║                    🔥 BeastNPU Model Manager                ║
║          Download, manage, and switch LLM models            ║
║                                                              ║
║  Supported models:                                           ║
║    • TinyLlama 1.1B (default, 0.6 GB)                       ║
║    • Phi-2 2.7B (balanced, 1.6 GB)                          ║
║    • Mistral 7B (best quality, 4.2 GB)                      ║
║    • Neural-Chat 7B (Intel optimized, 4 GB)                 ║
║    • OpenChat 3.5 (alternative, 4 GB)                       ║
║                                                              ║
║  License: MIT                                               ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

Usage:
  python model_manager.py list              # List available models
  python model_manager.py info              # Show current model info
  python model_manager.py download <name>   # Download a model
  python model_manager.py convert <path>    # Convert model to NPU INT4
  python model_manager.py set <path>        # Set as default model
  python model_manager.py server <path>     # Start server with model
"""

import os
import sys
import json
import shutil
import argparse
from pathlib import Path
from datetime import datetime

# Models available for download
AVAILABLE_MODELS = {
    "tinyllama-1.1b": {
        "name": "TinyLlama 1.1B Chat",
        "size": "0.6 GB (INT4)",
        "description": "Small, fast model - good for testing",
        "huggingface": "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        "speed": "Fast (2-5s)",
        "quality": "Good",
        "recommended": True
    },
    "phi-2": {
        "name": "Microsoft Phi-2 (2.7B)",
        "size": "1.6 GB (INT4)",
        "description": "Efficient reasoning model",
        "huggingface": "microsoft/phi-2",
        "speed": "Medium (3-7s)",
        "quality": "Very Good",
        "recommended": False
    },
    "neural-chat": {
        "name": "Intel Neural-Chat (7B)",
        "size": "4 GB (INT4)",
        "description": "Optimized for Intel hardware",
        "huggingface": "Intel/neural-chat-7b-v3-1",
        "speed": "Medium (5-10s)",
        "quality": "Excellent",
        "recommended": False
    },
    "mistral-7b": {
        "name": "Mistral 7B",
        "size": "4.2 GB (INT4)",
        "description": "High-quality open model",
        "huggingface": "mistralai/Mistral-7B-v0.1",
        "speed": "Medium (5-10s)",
        "quality": "Excellent",
        "recommended": False
    },
    "openchat-3.5": {
        "name": "OpenChat 3.5 (7B)",
        "size": "4 GB (INT4)",
        "description": "Fast and efficient",
        "huggingface": "openchat/openchat-3.5",
        "speed": "Medium (5-10s)",
        "quality": "Very Good",
        "recommended": False
    }
}

class ModelManager:
    def __init__(self):
        self.npu_dir = Path(__file__).parent
        self.models_dir = self.npu_dir
        self.config_file = self.npu_dir / "model_config.json"
        self.current_config = self.load_config()
    
    def load_config(self):
        """Load current model configuration"""
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return {
            'current_model': 'tinyllama-npu-int4',
            'models': {}
        }
    
    def save_config(self):
        """Save model configuration"""
        with open(self.config_file, 'w') as f:
            json.dump(self.current_config, f, indent=2)
    
    def list_models(self):
        """List available models for download"""
        print("\n" + "="*70)
        print("AVAILABLE NPU MODELS FOR DOWNLOAD")
        print("="*70 + "\n")
        
        for key, model in AVAILABLE_MODELS.items():
            rec = " [RECOMMENDED]" if model.get('recommended') else ""
            print(f"MODEL: {model['name']}{rec}")
            print(f"   ID: {key}")
            print(f"   Size: {model['size']}")
            print(f"   Speed: {model['speed']} | Quality: {model['quality']}")
            print(f"   Description: {model['description']}")
            print(f"   HuggingFace: {model['huggingface']}")
            print()
        
        print("="*70)
        print("INSTALLED MODELS:")
        print("="*70 + "\n")
        
        for dir_path in self.models_dir.glob("*"):
            if dir_path.is_dir() and "npu-int4" in dir_path.name:
                size = sum(f.stat().st_size for f in dir_path.rglob('*') if f.is_file()) / 1024**3
                is_current = dir_path.name == self.current_config['current_model']
                current_marker = " [CURRENT]" if is_current else ""
                print(f"  {dir_path.name}{current_marker}")
                print(f"     Size: {size:.1f} GB")
                print()
    
    def show_info(self):
        """Show current model info"""
        current = self.current_config['current_model']
        model_path = self.models_dir / current
        
        print("\n" + "="*70)
        print("CURRENT MODEL CONFIGURATION")
        print("="*70 + "\n")
        
        print(f"Model: {current}")
        
        if model_path.exists():
            size = sum(f.stat().st_size for f in model_path.rglob('*') if f.is_file()) / 1024**3
            print(f"Status: [OK] Installed ({size:.1f} GB)")
        else:
            print(f"Status: [WARNING] Not installed - download it first")
        
        cache_path = self.models_dir / "ov_cache"
        if cache_path.exists():
            cache_size = sum(f.stat().st_size for f in cache_path.rglob('*') if f.is_file()) / 1024**3
            print(f"Compiled Cache: {cache_size:.1f} GB (auto-generated on first use)")
        
        print(f"\nAPI Server: http://127.0.0.1:5000")
        print(f"To use this model, start: python npu_api_server.py")
        print("\n" + "="*70 + "\n")
    
    def download_model(self, model_name):
        """Download a model from HuggingFace"""
        if model_name not in AVAILABLE_MODELS:
            print(f"[ERROR] Model '{model_name}' not found")
            print(f"Available: {', '.join(AVAILABLE_MODELS.keys())}")
            return False
        
        model_info = AVAILABLE_MODELS[model_name]
        hf_id = model_info['huggingface']
        
        print(f"\n[INFO] Downloading {model_info['name']}...")
        print(f"   HuggingFace ID: {hf_id}")
        print(f"   Size: {model_info['size']}")
        print(f"   This may take several minutes...\n")
        
        try:
            from optimum.intel import OVModelForCausalLM
            from transformers import AutoTokenizer
            
            print(f"[INFO] Downloading model files...")
            model = OVModelForCausalLM.from_pretrained(hf_id, export=True)
            tokenizer = AutoTokenizer.from_pretrained(hf_id)
            
            # Save model
            output_dir = self.models_dir / f"{model_name}-npu-int4"
            print(f"\n[INFO] Saving to {output_dir}...")
            model.save_pretrained(output_dir)
            tokenizer.save_pretrained(output_dir)
            
            print(f"[SUCCESS] Downloaded {model_info['name']}")
            print(f"   Location: {output_dir}")
            print(f"\n[NEXT] python model_manager.py convert {output_dir}")
            
            return True
        
        except ImportError as e:
            print(f"[ERROR] Missing dependencies: {e}")
            print(f"\nInstall with:")
            print(f"  pip install optimum-intel transformers")
            return False
        except Exception as e:
            print(f"[ERROR] Download failed: {e}")
            return False
    
    def convert_model(self, model_path):
        """Convert model to INT4 for NPU"""
        model_path = Path(model_path)
        
        if not model_path.exists():
            print(f"[ERROR] Model path not found: {model_path}")
            return False
        
        print(f"\n[INFO] Converting model to NPU INT4 format...")
        print(f"   Input: {model_path}")
        print(f"   This may take 5-15 minutes...\n")
        
        try:
            from optimum.intel import OVModelForCausalLM
            
            output_path = model_path.parent / f"{model_path.name.replace('-npu-int4', '')}-npu-int4"
            
            print(f"[INFO] Quantizing to INT4...")
            model = OVModelForCausalLM.from_pretrained(
                str(model_path),
                export=True,
                quantization_config={
                    'bits': 4,
                    'group_size': 128,
                    'ratio': 1.0
                }
            )
            
            print(f"[INFO] Saving quantized model...")
            model.save_pretrained(str(output_path))
            
            size = sum(f.stat().st_size for f in output_path.rglob('*') if f.is_file()) / 1024**3
            print(f"\n[SUCCESS] Model converted successfully!")
            print(f"   Output: {output_path}")
            print(f"   Size: {size:.1f} GB (INT4)")
            print(f"\n[NEXT] python model_manager.py set {output_path}")
            
            return True
        
        except ImportError:
            print(f"[ERROR] Missing optimum-intel")
            print(f"Install with: pip install optimum-intel")
            return False
        except Exception as e:
            print(f"[ERROR] Conversion failed: {e}")
            return False
    
    def set_model(self, model_path):
        """Set a model as the default"""
        model_path = Path(model_path)
        
        if not model_path.exists():
            print(f"[ERROR] Model path not found: {model_path}")
            return False
        
        model_name = model_path.name
        self.current_config['current_model'] = model_name
        self.save_config()
        
        size = sum(f.stat().st_size for f in model_path.rglob('*') if f.is_file()) / 1024**3
        
        print(f"\n[SUCCESS] Model set successfully!")
        print(f"   Current model: {model_name}")
        print(f"   Size: {size:.1f} GB")
        print(f"\n[NEXT] Start API server:")
        print(f"   python npu_api_server.py")
        print(f"\n[CONNECT] Connect to Odysseus:")
        print(f"   Base URL: http://127.0.0.1:5000/v1")
        print(f"   Model: {model_name}\n")
        
        return True
    
    def start_server(self, model_path):
        """Start API server with specific model"""
        if not self.set_model(model_path):
            return False
        
        print(f"[INFO] Starting API server with {Path(model_path).name}...\n")
        
        try:
            import subprocess
            subprocess.run([sys.executable, str(self.npu_dir / "npu_api_server.py")])
        except KeyboardInterrupt:
            print("\n\n[INFO] Server stopped")
        except Exception as e:
            print(f"[ERROR] Error starting server: {e}")
        
        return True

def main():
    parser = argparse.ArgumentParser(
        description="NPU Model Manager - Download and manage LLM models",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python model_manager.py list                    # List available models
  python model_manager.py info                    # Show current model info
  python model_manager.py download tinyllama-1.1b # Download TinyLlama
  python model_manager.py convert ./tinyllama-npu-int4  # Convert to INT4
  python model_manager.py set ./tinyllama-npu-int4      # Set as default
  python model_manager.py server ./tinyllama-npu-int4   # Start server with model
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # List command
    subparsers.add_parser('list', help='List available models for download')
    
    # Info command
    subparsers.add_parser('info', help='Show current model info')
    
    # Download command
    download_parser = subparsers.add_parser('download', help='Download a model')
    download_parser.add_argument('model', help='Model ID (e.g., tinyllama-1.1b)')
    
    # Convert command
    convert_parser = subparsers.add_parser('convert', help='Convert model to NPU INT4')
    convert_parser.add_argument('path', help='Path to model directory')
    
    # Set command
    set_parser = subparsers.add_parser('set', help='Set model as default')
    set_parser.add_argument('path', help='Path to model directory')
    
    # Server command
    server_parser = subparsers.add_parser('server', help='Start server with model')
    server_parser.add_argument('path', help='Path to model directory')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    manager = ModelManager()
    
    if args.command == 'list':
        manager.list_models()
    
    elif args.command == 'info':
        manager.show_info()
    
    elif args.command == 'download':
        manager.download_model(args.model)
    
    elif args.command == 'convert':
        manager.convert_model(args.path)
    
    elif args.command == 'set':
        manager.set_model(args.path)
    
    elif args.command == 'server':
        manager.start_server(args.path)

if __name__ == '__main__':
    main()
