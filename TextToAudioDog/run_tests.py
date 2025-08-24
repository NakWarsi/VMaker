#!/usr/bin/env python3
"""
Test Runner for TextToAudioDog
Simple script to run tests with various options
"""

import sys
import os
import argparse
from test_text_to_audio import run_quick_test, TestTextToAudioGenerator, TestSpeechGeneration, TestMusicGeneration, TestAudioAnalysis, TestIntegration, TestErrorHandling
import unittest

def run_specific_test(test_name):
    """Run a specific test by name"""
    print(f"🎵 Running specific test: {test_name}")
    
    # Create test suite with specific test
    suite = unittest.TestSuite()
    
    # Map test names to test classes
    test_classes = {
        'speech': TestSpeechGeneration,
        'music': TestMusicGeneration,
        'analysis': TestAudioAnalysis,
        'integration': TestIntegration,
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

def run_audio_validation_test():
    """Run a simple audio validation test"""
    print("🎵 Running Audio Validation Test...")
    
    try:
        from text_to_audio import TextToAudioGenerator
        import tempfile
        import os
        
        # Initialize generator
        generator = TextToAudioGenerator()
        print("✅ Generator initialized")
        
        # Create temporary directory
        temp_dir = tempfile.mkdtemp()
        
        # Test cases
        test_cases = [
            {
                'type': 'speech',
                'text': 'Hello, this is a test of speech generation.',
                'filename': 'test_speech.wav'
            },
            {
                'type': 'music',
                'text': 'happy upbeat music',
                'filename': 'test_music.wav',
                'duration': 5
            },
            {
                'type': 'speech_emotion',
                'text': 'This is a test with emotion.',
                'filename': 'test_emotion.wav',
                'emotion': 'happy'
            }
        ]
        
        results = []
        
        for i, test_case in enumerate(test_cases):
            print(f"\n📝 Test {i+1}: {test_case['type']}")
            
            output_path = os.path.join(temp_dir, test_case['filename'])
            
            if test_case['type'] == 'speech':
                result = generator.generate_speech(test_case['text'], output_path)
            elif test_case['type'] == 'music':
                result = generator.generate_music_from_text(
                    test_case['text'], output_path, test_case['duration']
                )
            elif test_case['type'] == 'speech_emotion':
                result = generator.generate_audio_with_emotion(
                    test_case['text'], test_case['emotion'], output_path
                )
            
            # Validate the result
            if result and os.path.exists(result):
                file_size = os.path.getsize(result)
                if file_size > 0:
                    print(f"✅ {test_case['type']}: Generated successfully ({file_size} bytes)")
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
            print("🎉 All audio validation tests passed!")
            return True
        else:
            print("❌ Some tests failed")
            return False
            
    except Exception as e:
        print(f"❌ Audio validation test failed: {e}")
        return False

def main():
    """Main function to run tests based on command line arguments"""
    parser = argparse.ArgumentParser(description="Run TextToAudioDog tests")
    parser.add_argument('--quick', action='store_true', help='Run quick test only')
    parser.add_argument('--audio', action='store_true', help='Run audio validation test')
    parser.add_argument('--test', type=str, help='Run specific test (speech, music, analysis, integration, errors)')
    parser.add_argument('--all', action='store_true', help='Run all tests')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    if args.verbose:
        print("🎵 TextToAudioDog Test Runner")
        print("=" * 40)
    
    # Run quick test first (always recommended)
    if not args.test and not args.audio:
        print("🎵 Running quick test...")
        if not run_quick_test():
            print("❌ Quick test failed. Please check your installation.")
            return 1
    
    # Run specific test
    if args.test:
        success = run_specific_test(args.test)
        return 0 if success else 1
    
    # Run audio validation test
    if args.audio:
        success = run_audio_validation_test()
        return 0 if success else 1
    
    # Run quick test only
    if args.quick:
        success = run_quick_test()
        return 0 if success else 1
    
    # Run all tests (default)
    if args.all or not any([args.quick, args.audio, args.test]):
        print("\n" + "="*50)
        print("Running full test suite...")
        print("="*50)
        
        # Create test suite
        suite = unittest.TestSuite()
        
        # Add all test classes
        test_classes = [
            TestSpeechGeneration,
            TestMusicGeneration,
            TestAudioAnalysis,
            TestIntegration,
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
