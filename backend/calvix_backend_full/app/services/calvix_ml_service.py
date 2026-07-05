import os
import sys
from typing import Dict, Any


PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "..")
)

ML_MODEL_ROOT = os.path.join(
    PROJECT_ROOT,
    "ml_models",
    "ml_model"
)

ML_SRC_PATH = os.path.join(
    ML_MODEL_ROOT,
    "src"
)

if ML_SRC_PATH not in sys.path:
    sys.path.append(ML_SRC_PATH)


def generate_calvix_ai_response(user_profile: Dict[str, Any]) -> Dict[str, Any]:
    original_working_directory = os.getcwd()

    try:
        # Important:
        # Your friend's ML code uses relative paths like ../models/recommendation_model.pkl
        # So we temporarily move execution to ml_models/ml_model/src
        os.chdir(ML_SRC_PATH)

        from calvix_engine import run_calvix_engine

        result = run_calvix_engine(user_profile)

        return {
            "success": True,
            "source": "calvix_ml_engine",
            "function_used": "run_calvix_engine",
            "data": result
        }

    except FileNotFoundError as e:
        return {
            "success": False,
            "source": "calvix_ml_engine",
            "error": "Required ML model or dataset file not found",
            "details": str(e),
            "checked_ml_src_path": ML_SRC_PATH,
            "checked_ml_model_root": ML_MODEL_ROOT
        }

    except ImportError as e:
        return {
            "success": False,
            "source": "calvix_ml_engine",
            "error": "Could not import ML engine. Check ml_models/ml_model/src files.",
            "details": str(e)
        }

    except Exception as e:
        return {
            "success": False,
            "source": "calvix_ml_engine",
            "error": "ML engine failed",
            "details": str(e)
        }

    finally:
        os.chdir(original_working_directory)