#!/usr/bin/env python3
"""
Debug script to check the current state of text_to_video.py and identify any remaining problematic comparisons
"""

import os
import re

def check_file_for_problematic_comparisons():
    """Check the text_to_video.py file for any remaining problematic numpy comparisons"""
    
    print("🔍 Checking text_to_video.py for problematic numpy comparisons...")
    
    file_path = "text_to_video.py"
    
    if not os.path.exists(file_path):
        print(f"❌ File {file_path} not found!")
        return
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for problematic patterns
    problematic_patterns = [
        r'\.max\(\)\s*<=',  # frames.max() <= 1.0
        r'\.max\(\)\s*>=',  # frames.max() >= 1.0
        r'\.max\(\)\s*<',   # frames.max() < 1.0
        r'\.max\(\)\s*>',   # frames.max() > 1.0
        r'\.min\(\)\s*<=',  # frames.min() <= 1.0
        r'\.min\(\)\s*>=',  # frames.min() >= 1.0
        r'\.min\(\)\s*<',   # frames.min() < 1.0
        r'\.min\(\)\s*>',   # frames.min() > 1.0
    ]
    
    found_issues = []
    
    for pattern in problematic_patterns:
        matches = re.finditer(pattern, content)
        for match in matches:
            line_num = content[:match.start()].count('\n') + 1
            line_start = content.rfind('\n', 0, match.start()) + 1
            line_end = content.find('\n', match.start())
            if line_end == -1:
                line_end = len(content)
            line_content = content[line_start:line_end].strip()
            
            found_issues.append({
                'pattern': pattern,
                'line': line_num,
                'content': line_content,
                'match': match.group()
            })
    
    if found_issues:
        print(f"❌ Found {len(found_issues)} potentially problematic comparisons:")
        for issue in found_issues:
            print(f"   Line {issue['line']}: {issue['content']}")
            print(f"   Pattern: {issue['pattern']}")
            print(f"   Match: {issue['match']}")
            print()
    else:
        print("✅ No problematic numpy comparisons found!")
    
    # Check for the specific fix we applied
    fix_patterns = [
        r'frames\s*=\s*\(frames\s*\*\s*255\)\.astype\(np\.uint8\)',  # Our fix
        r'video_frames\s*=\s*\(video_frames\s*\*\s*255\)\.astype\(np\.uint8\)',  # Our fix
    ]
    
    print("\n🔍 Checking for our fix patterns...")
    fix_found = False
    
    for pattern in fix_patterns:
        matches = re.finditer(pattern, content)
        for match in matches:
            line_num = content[:match.start()].count('\n') + 1
            line_start = content.rfind('\n', 0, match.start()) + 1
            line_end = content.find('\n', match.start())
            if line_end == -1:
                line_end = len(content)
            line_content = content[line_start:line_end].strip()
            
            print(f"✅ Found our fix on line {line_num}: {line_content}")
            fix_found = True
    
    if not fix_found:
        print("❌ Our fix patterns not found!")
    
    # Check for conditional comparisons that might cause issues
    conditional_patterns = [
        r'if.*\.max\(\)',  # if frames.max()
        r'if.*\.min\(\)',  # if frames.min()
    ]
    
    print("\n🔍 Checking for conditional comparisons...")
    conditional_found = False
    
    for pattern in conditional_patterns:
        matches = re.finditer(pattern, content)
        for match in matches:
            line_num = content[:match.start()].count('\n') + 1
            line_start = content.rfind('\n', 0, match.start()) + 1
            line_end = content.find('\n', match.start())
            if line_end == -1:
                line_end = len(content)
            line_content = content[line_start:line_end].strip()
            
            print(f"⚠️  Found conditional comparison on line {line_num}: {line_content}")
            conditional_found = True
    
    if not conditional_found:
        print("✅ No conditional comparisons found!")

def check_gradio_interface():
    """Check the gradio_interface.py file for any problematic code"""
    
    print("\n🔍 Checking gradio_interface.py...")
    
    file_path = "gradio_interface.py"
    
    if not os.path.exists(file_path):
        print(f"❌ File {file_path} not found!")
        return
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for any numpy array comparisons
    numpy_patterns = [
        r'\.max\(\)\s*<=',
        r'\.max\(\)\s*>=',
        r'\.min\(\)\s*<=',
        r'\.min\(\)\s*>=',
    ]
    
    found_issues = []
    
    for pattern in numpy_patterns:
        matches = re.finditer(pattern, content)
        for match in matches:
            line_num = content[:match.start()].count('\n') + 1
            line_start = content.rfind('\n', 0, match.start()) + 1
            line_end = content.find('\n', match.start())
            if line_end == -1:
                line_end = len(content)
            line_content = content[line_start:line_end].strip()
            
            found_issues.append({
                'pattern': pattern,
                'line': line_num,
                'content': line_content,
                'match': match.group()
            })
    
    if found_issues:
        print(f"❌ Found {len(found_issues)} potentially problematic comparisons in gradio_interface.py:")
        for issue in found_issues:
            print(f"   Line {issue['line']}: {issue['content']}")
    else:
        print("✅ No problematic comparisons found in gradio_interface.py!")

if __name__ == "__main__":
    check_file_for_problematic_comparisons()
    check_gradio_interface()
