import sys
sys.path.append("backend")
try:
    import app
    print("=== ALL 7 BLUEPRINTS AND MODULES IMPORTED SUCCESSFULLY! ===")
    a = app.create_app()
    print("=== FLASK APP CREATED SUCCESSFULLY! ===")
except Exception as e:
    import traceback
    print("=== ERROR IMPORTING OR CREATING APP ===")
    traceback.print_exc()
    sys.exit(1)
