from sqlalchemy.dialects import registry

try:
    # Attempt to load the dialect manually to check visibility
    registry.load("cloudflare.d1")
    print("✅ SUCCESS: SQLAlchemy found the 'cloudflare+d1' driver!")
except Exception as e:
    print(f"❌ FAILURE: {e}")
    print("\nAttempting to verify installed packages...")
    try:
        import sqlalchemy_cloudflare_d1
        print(f"   - The package 'sqlalchemy_cloudflare_d1' is importable. Path: {sqlalchemy_cloudflare_d1.__file__}")
    except ImportError:
        print("   - The package 'sqlalchemy_cloudflare_d1' is NOT importable. It is likely not installed.")