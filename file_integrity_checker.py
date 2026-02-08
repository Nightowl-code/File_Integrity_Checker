#!/usr/bin/env python3
"""
File Integrity Checker
Compares hash values of files to detect modifications
"""

import hashlib
import os
import sys


def calculate_file_hash(file_path, algorithm='sha256'):
    """
    Calculate the hash of a file using the specified algorithm.
    
    Args:
        file_path (str): Path to the file
        algorithm (str): Hash algorithm to use (default: sha256)
    
    Returns:
        str: Hexadecimal hash string or None if error
    """
    try:
        # Create hash object
        hash_obj = hashlib.new(algorithm)
        
        # Read file in chunks to handle large files efficiently
        with open(file_path, 'rb') as f:
            # Read in 64kb chunks
            for chunk in iter(lambda: f.read(65536), b''):
                hash_obj.update(chunk)
        
        return hash_obj.hexdigest()
    
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return None
    except PermissionError:
        print(f"Error: Permission denied to read '{file_path}'.")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None


def get_file_path(prompt):
    """
    Get and validate file path from user.
    
    Args:
        prompt (str): Prompt message to display
    
    Returns:
        str: Valid file path or None
    """
    while True:
        file_path = input(prompt).strip()
        
        if not file_path:
            print("Error: No file path provided.")
            retry = input("Try again? (y/n): ").strip().lower()
            if retry != 'y':
                return None
            continue
        
        if os.path.isfile(file_path):
            return file_path
        else:
            print(f"Error: '{file_path}' is not a valid file.")
            retry = input("Try again? (y/n): ").strip().lower()
            if retry != 'y':
                return None


def main():
    """Main function to run the file integrity checker."""
    
    print("=" * 60)
    print("FILE INTEGRITY CHECKER")
    print("=" * 60)
    print()
    
    # Array to store hashes
    file_hashes = []
    
    # Get first file
    print("STEP 1: Original File")
    print("-" * 60)
    file1_path = get_file_path("Enter the path to File 1 (original): ")
    
    if not file1_path:
        print("Exiting program.")
        sys.exit(1)
    
    # Calculate hash for first file
    print(f"\nCalculating hash for: {file1_path}")
    hash1 = calculate_file_hash(file1_path)
    
    if hash1 is None:
        print("Failed to calculate hash for File 1. Exiting.")
        sys.exit(1)
    
    # Store hash in array
    file_hashes.append({
        'path': file1_path,
        'hash': hash1
    })
    
    print(f"Hash (SHA-256): {hash1}")
    print()
    
    # Get second file
    print("STEP 2: File to Compare")
    print("-" * 60)
    file2_path = get_file_path("Enter the path to File 2 (to verify): ")
    
    if not file2_path:
        print("Exiting program.")
        sys.exit(1)
    
    # Calculate hash for second file
    print(f"\nCalculating hash for: {file2_path}")
    hash2 = calculate_file_hash(file2_path)
    
    if hash2 is None:
        print("Failed to calculate hash for File 2. Exiting.")
        sys.exit(1)
    
    # Store hash in array
    file_hashes.append({
        'path': file2_path,
        'hash': hash2
    })
    
    print(f"Hash (SHA-256): {hash2}")
    print()
    
    # Compare hashes
    print("=" * 60)
    print("INTEGRITY CHECK RESULT")
    print("=" * 60)
    print()
    print(f"File 1: {file1_path}")
    print(f"File 2: {file2_path}")
    print()
    
    if hash1 == hash2:
        print("✓ STATUS: INTACT")
        print("The files are identical. File integrity verified.")
        print("File 2 has NOT been compromised.")
    else:
        print("✗ STATUS: COMPROMISED")
        print("The files are different. Hash mismatch detected.")
        print("WARNING: File 2 may have been modified, corrupted, or compromised!")
    
    print()
    print("Hash Details:")
    print(f"  File 1 Hash: {file_hashes[0]['hash']}")
    print(f"  File 2 Hash: {file_hashes[1]['hash']}")
    print()
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Exiting.")
        sys.exit(0)
