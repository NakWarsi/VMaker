#!/usr/bin/env python3
"""
Test Runner for TextToImageDog
Simple script to run tests with various options
"""

import sys
import os
import argparse
from test_text_to_image import run_quick_test, TestTextToImageGenerator, TestImageGeneration, TestImageAnalysis, TestImageGrid, TestErrorHandling
import unittest

def run_specific_test(test_name):
    """Run a specific test by name"""
    print(f"🎨 Running specific test: {test_name}")
    
    # Create test suite with specific test
    suite = unittest.TestSuite()
    
    # Map test names to test classes
    test_classes = {
        'generation': TestImageGeneration,
        'analysis': TestImageAnalysis,
        'grid': TestImageGrid,
        'errors': TestErrorHandling
    }
    
    if test_name in test_classes:
        suite.addTest(unittest.TestLoader().loadTestsFromTestCase(test_classes[test_name]))
    else:
        print(f"❌ Unknown test: {test_name}")
        print(f"Available tests: {', '.join(test_classes.keys())}")
        return False
    
    # Run the test
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return result.wasSuccessful()

def run_image_validation_test():
    """Run a simple image validation test"""
    print("🎨 Running Image Validation Test...")
    
    try:
        from text_to_image import TextToImageGenerator
        import tempfile
        import os
        from PIL import Image
        
        # Initialize generator
        generator = TextToImageGenerator()
        print("✅ Generator initialized")
        
        # Create temporary directory
        temp_dir = tempfile.mkdtemp()
        
        # Test cases
        test_cases = [
            {
                'type': 'basic',
                'text': 'A simple red square on white background',
                'filename': 'test_basic.png'
            },
            {
                'type': 'styled',
                'text': 'A beautiful landscape',
                'filename': 'test_styled.png',
                'style': 'artistic'
            },
            {
                'type': 'analysis',
                'text': 'A test image for analysis',
                'filename': 'test_analysis.png'
            }
        ]
        
        results = []
        
        for i, test_case in enumerate(test_cases):
            print(f"\n📝 Test {i+1}: {test_case['type']}")
            
            output_path = os.path.join(temp_dir, test_case['filename'])
            
            if test_case['type'] == 'basic':
                result = generator.generate_image(test_case['text'], output_path, width=256, height=256, num_inference_steps=10)
            elif test_case['type'] == 'styled':
                result = generator.generate_image_with_style(
                    test_case['text'], test_case['style'], output_path, 256, 256, 10, 7.5
                )
            elif test_case['type'] == 'analysis':
                # Create a simple test image for analysis
                test_image = Image.new('RGB', (100, 100), color='blue')
                test_image.save(output_path)
                result = output_path
            
            # Validate the result
            if result and os.path.exists(result):
                file_size = os.path.getsize(result)
                if file_size > 0:
                    print(f"✅ {test_case['type']}: Generated successfully ({file_size} bytes)")
                    
                    # Test analysis for generated images
                    if test_case['type'] != 'analysis':
                        try:
                            analysis = generator.analyze_image(result)
                            print(f"   📊 Analysis: {analysis['width']}x{analysis['height']}, brightness: {analysis['brightness']:.2f}")
                        except Exception as e:
                            print(f"   ❌ Analysis failed: {e}")
                    
                    results.append(True)
                else:
                    print(f"❌ {test_case['type']}: File is empty")
                    results.append(False)
            else:
                print(f"❌ {test_case['type']}: Failed to generate")
                results.append(False)
        
        # Clean up
        for file in os.listdir(temp_dir):
            try:
                os.remove(os.path.join(temp_dir, file))
            except:
                pass
        try:
            os.rmdir(temp_dir)
        except:
            pass
        
        success_count = sum(results)
        total_count = len(results)
        
        print(f"\n📊 Results: {success_count}/{total_count} tests passed")
        
        if success_count == total_count:
            print("🎉 All image validation tests passed!")
            return True
        else:
            print("❌ Some tests failed")
            return False
            
    except Exception as e:
        print(f"❌ Image validation test failed: {e}")
        return False

def main():
    """Main function to run tests based on command line arguments"""
    parser = argparse.ArgumentParser(description="Run TextToImageDog tests")
    parser.add_argument('--quick', action='store_true', help='Run quick test only')
    parser.add_argument('--image', action='store_true', help='Run image validation test')
    parser.add_argument('--test', type=str, help='Run specific test (generation, analysis, grid, errors)')
    parser.add_argument('--all', action='store_true', help='Run all tests')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    if args.verbose:
        print("🎨 TextToImageDog Test Runner")
        print("=" * 40)
    
    # Run quick test first (always recommended)
    if not args.test and not args.image:
        print("🎨 Running quick test...")
        if not run_quick_test():
            print("❌ Quick test failed. Please check your installation.")
            return 1
    
    # Run specific test
    if args.test:
        success = run_specific_test(args.test)
        return 0 if success else 1
    
    # Run image validation test
    if args.image:
        success = run_image_validation_test()
        return 0 if success else 1
    
    # Run quick test only
    if args.quick:
        success = run_quick_test()
        return 0 if success else 1
    
    # Run all tests (default)
    if args.all or not any([args.quick, args.image, args.test]):
        print("\n" + "="*50)
        print("Running full test suite...")
        print("="*50)
        
        # Create test suite
        suite = unittest.TestSuite()
        
        # Add all test classes
        test_classes = [
            TestImageGeneration,
            TestImageAnalysis,
            TestImageGrid,
            TestErrorHandling
        ]
        
        for test_class in test_classes:
            suite.addTest(unittest.TestLoader().loadTestsFromTestCase(test_class))
        
        # Run tests
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        if result.wasSuccessful():
            print("\n🎉 All tests passed!")
            return 0
        else:
            print(f"\n❌ {len(result.failures)} failures, {len(result.errors)} errors")
            return 1

if __name__ == "__main__":
    exit(main())
