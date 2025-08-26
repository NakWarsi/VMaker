#!/usr/bin/env python3
"""
Test runner for TextToVideoDog
"""

import unittest
import sys
import argparse
from test_text_to_video import TestTextToVideoGenerator

def run_quick_tests():
    """Run quick tests only"""
    print("🧪 Running Quick Tests...")
    
    # Create test suite with only basic tests
    suite = unittest.TestSuite()
    
    # Add basic tests
    basic_tests = [
        'test_initialization',
        'test_generate_video_basic',
        'test_generate_video_with_style',
        'test_style_modifiers',
    ]
    
    for test_name in basic_tests:
        suite.addTest(TestTextToVideoGenerator(test_name))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()

def run_generation_tests():
    """Run video generation tests"""
    print("🎬 Running Video Generation Tests...")
    
    suite = unittest.TestSuite()
    generation_tests = [
        'test_generate_video_basic',
        'test_generate_video_with_style',
        'test_generate_video_with_style_realistic',
        'test_generate_video_variations',
        'test_style_modifiers',
        'test_seed_reproducibility',
    ]
    
    for test_name in generation_tests:
        suite.addTest(TestTextToVideoGenerator(test_name))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()

def run_analysis_tests():
    """Run video analysis tests"""
    print("📊 Running Video Analysis Tests...")
    
    suite = unittest.TestSuite()
    analysis_tests = [
        'test_analyze_video',
        'test_save_video_frames',
        'test_load_video_frames',
    ]
    
    for test_name in analysis_tests:
        suite.addTest(TestTextToVideoGenerator(test_name))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()

def run_variations_tests():
    """Run video variations tests"""
    print("🔄 Running Video Variations Tests...")
    
    suite = unittest.TestSuite()
    variations_tests = [
        'test_generate_video_variations',
        'test_create_video_grid',
        'test_add_audio_to_video',
    ]
    
    for test_name in variations_tests:
        suite.addTest(TestTextToVideoGenerator(test_name))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()

def run_grid_tests():
    """Run video grid tests"""
    print("📱 Running Video Grid Tests...")
    
    suite = unittest.TestSuite()
    grid_tests = [
        'test_create_video_grid',
        'test_add_audio_to_video',
    ]
    
    for test_name in grid_tests:
        suite.addTest(TestTextToVideoGenerator(test_name))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()

def run_error_tests():
    """Run error handling tests"""
    print("⚠️  Running Error Handling Tests...")
    
    suite = unittest.TestSuite()
    error_tests = [
        'test_error_handling_empty_prompt',
        'test_error_handling_invalid_style',
        'test_parameter_validation',
    ]
    
    for test_name in error_tests:
        suite.addTest(TestTextToVideoGenerator(test_name))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()

def run_all_tests():
    """Run all tests"""
    print("🧪 Running All Tests...")
    
    # Load all tests from the test module
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestTextToVideoGenerator)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()

def main():
    """Main test runner function"""
    parser = argparse.ArgumentParser(description="Run TextToVideoDog tests")
    parser.add_argument("--quick", action="store_true", help="Run quick tests only")
    parser.add_argument("--generation", action="store_true", help="Run video generation tests")
    parser.add_argument("--analysis", action="store_true", help="Run video analysis tests")
    parser.add_argument("--variations", action="store_true", help="Run video variations tests")
    parser.add_argument("--grid", action="store_true", help="Run video grid tests")
    parser.add_argument("--errors", action="store_true", help="Run error handling tests")
    parser.add_argument("--all", action="store_true", help="Run all tests")
    
    args = parser.parse_args()
    
    print("🎬 TextToVideoDog Test Runner")
    print("=" * 40)
    
    success = True
    
    if args.quick:
        success = run_quick_tests()
    elif args.generation:
        success = run_generation_tests()
    elif args.analysis:
        success = run_analysis_tests()
    elif args.variations:
        success = run_variations_tests()
    elif args.grid:
        success = run_grid_tests()
    elif args.errors:
        success = run_error_tests()
    elif args.all:
        success = run_all_tests()
    else:
        # Default: run quick tests
        print("No specific test category specified, running quick tests...")
        success = run_quick_tests()
    
    print("\n" + "=" * 40)
    if success:
        print("✅ All tests passed!")
        return 0
    else:
        print("❌ Some tests failed!")
        return 1

if __name__ == "__main__":
    exit(main())
