import os
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def create_directory_structure():
    """
    Create the directory structure for the project
    """
    try:
        # Define directories to create
        directories = [
            'services',
            'middleware',
            'utils',
            'database',
            'tests',
            'logs'
        ]
        
        # Create directories if they don't exist
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)
                logger.info(f"Created directory: {directory}")
            else:
                logger.info(f"Directory already exists: {directory}")
        
        # Create __init__.py files in each directory for proper Python packaging
        for directory in directories:
            init_file = os.path.join(directory, '__init__.py')
            if not os.path.exists(init_file):
                with open(init_file, 'w') as f:
                    f.write('# This file is required for Python package imports\n')
                logger.info(f"Created __init__.py in {directory}")
        
        # Create .gitignore file
        if not os.path.exists('.gitignore'):
            with open('.gitignore', 'w') as f:
                f.write("# Python\n__pycache__/\n*.py[cod]\n*$py.class\n*.so\n.Python\nenv/\nbuild/\ndevelop-eggs/\ndist/\ndownloads/\neggs/\n.eggs/\nlib/\nlib64/\nparts/\nsdist/\nvar/\n*.egg-info/\n.installed.cfg\n*.egg\n\n# Virtual Environment\nvenv/\nENV/\n\n# Environment variables\n.env\n\n# Logs\n*.log\nlogs/\n\n# IDE files\n.idea/\n.vscode/\n*.swp\n*.swo\n\n# Docker\n.dockerignore\n\n# Testing\n.coverage\nhtmlcov/\n.pytest_cache/\n")
            logger.info("Created .gitignore file")
        
        logger.info("Project directory structure created successfully.")
        return True
        
    except Exception as e:
        logger.error(f"Error creating directory structure: {str(e)}")
        return False

if __name__ == "__main__":
    create_directory_structure()